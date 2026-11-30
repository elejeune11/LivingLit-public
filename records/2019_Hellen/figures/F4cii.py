"""Fig. 4cii (main.pdf p. 11): OCR/ECAR scatter, 2 Weeks (black discs) and 4 Weeks (grey squares), mean ± SEM.

The page is one embedded raster image (~600 dpi native), so the panel is rendered at 600 dpi.
- Axis: the y ticks are the short dark runs just left of the y axis; their printed labels are 0, 2, ..., 10
  from bottom to top. The script finds the six ticks and pairs them with those values in order.
- Groups: the two columns are separated in x, so the ink mask is split at the midpoint between the y axis
  and the crop's right edge (2 Weeks left, 4 Weeks right).
- Lines: horizontal runs >= 60 px wide are the mean and SEM lines; vertical runs >= 60 px are the SEM stems.
- Markers: an opening with a 15 px square keeps only shapes thicker than every line (markers are ~28 px,
  lines <= 13 px); each surviving blob is one marker (checked: no blob is wider than 1.3 marker widths, so no
  two markers merge). Its centre comes from its visible top and bottom edges after the line rows and stem
  columns are masked out; when a line hides one edge, the centre is the other edge -/+ half the marker
  height measured on the group's markers that touch no line.
- Bar: mean = the widest horizontal line of the group; error = the upper of the two shorter caps.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 600
WHITE_BELOW = 180          # mean grey level below which a pixel is ink
LINE_RUN = 60              # px: horizontal / vertical runs this long are lines, not markers
MARKER_OPEN = 15           # px: square opening that removes every line but keeps markers
TICK_VALUES = [10, 8, 6, 4, 2, 0]   # printed y tick labels, top to bottom


def _runs(bool_1d):
    idx = np.where(bool_1d)[0]
    if not len(idx):
        return []
    out, start = [], idx[0]
    for a, b in zip(idx[:-1], idx[1:]):
        if b != a + 1:
            out.append((start, a))
            start = b
    out.append((start, idx[-1]))
    return out


def read(fig):
    img, scale = fig.render(DPI)
    grey = img.astype(int).mean(axis=2)
    ink = grey < WHITE_BELOW
    h, w = ink.shape

    # y axis: the longest dark column; ticks are runs in a column a few px left of it
    cols = (grey < 100).sum(axis=0)
    axis_x = int(np.argmax(cols))
    tick_col = axis_x - 14
    ticks = [((a + b) / 2, None) for a, b in _runs(grey[:, tick_col] < 100)]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    marks = [(y, v) for (y, _), v in zip(sorted(ticks), TICK_VALUES)]
    cal = calibrate(marks)
    px_unc = 0.6 * DPI / 300           # 0.6 px at 300 dpi
    zero_y = [y for y, v in marks if v == 0][0]

    # plot area: right of the axis, above the x axis line
    area = ink.copy()
    area[:, : axis_x + 10] = False
    area[int(zero_y) - 8:, :] = False

    hl = cv2.morphologyEx(area.astype(np.uint8), cv2.MORPH_OPEN, np.ones((1, LINE_RUN), np.uint8)).astype(bool)
    vl = cv2.morphologyEx(area.astype(np.uint8), cv2.MORPH_OPEN, np.ones((LINE_RUN, 1), np.uint8)).astype(bool)
    hl_d = cv2.dilate(hl.astype(np.uint8), np.ones((5, 1), np.uint8)).astype(bool)
    vl_d = cv2.dilate(vl.astype(np.uint8), np.ones((1, 5), np.uint8)).astype(bool)
    bare = area & ~hl_d & ~vl_d
    seeds = blobs(cv2.morphologyEx(area.astype(np.uint8), cv2.MORPH_OPEN,
                                   np.ones((MARKER_OPEN, MARKER_OPEN), np.uint8)), 50)
    lines = blobs(hl, 200)

    mid = (axis_x + w) / 2
    out = {}
    for label, inside in (("2 Weeks", lambda x: x < mid), ("4 Weeks", lambda x: x >= mid)):
        gseeds = [s for s in seeds if inside(s["x"])]
        found = []
        for s in gseeds:
            x0, y0, bw, bh = s["box"]
            xa, xb = x0 - 2, x0 + bw + 2
            ya, yb = max(y0 - 3, 0), min(y0 + bh + 3, h)
            sub = bare[ya:yb, xa:xb]
            # rows of the marker with lines masked out (a line across the middle splits it in two runs;
            # runs under 4 rows are anti-aliased fringe of a line); only runs inside the seed's own box
            runs = [r for r in _runs(sub.any(axis=1)) if r[1] - r[0] >= 3 and r[1] >= 3 and r[0] <= bh + 3]
            top = min(r[0] for r in runs) + ya
            bot = max(r[1] for r in runs) + ya
            hidden_top = hl_d[top - 1, xa:xb].any()
            hidden_bot = hl_d[min(bot + 1, h - 1), xa:xb].any()
            found.append({"seed": s, "top": top, "bot": bot, "ht": hidden_top, "hb": hidden_bot,
                          "x": s["x"], "width": bw})
        free = [f["bot"] - f["top"] for f in found if not f["ht"] and not f["hb"]]
        if not free:
            raise ValueError(f"{label}: no marker free of lines to size the markers")
        size = float(np.median(free))
        size_unc = (max(free) - min(free)) / 2 + 1.0   # spread of marker size, plus stem chord bias
        for f in found:
            if f["width"] > 1.3 * (size + 1):
                raise ValueError(f"{label}: blob at {f['x']:.0f} is wider than one marker")
        pts = []
        for f in sorted(found, key=lambda f: f["seed"]["y"]):
            if not f["ht"] and not f["hb"]:
                cy, unc = (f["top"] + f["bot"]) / 2, px_unc
            elif f["ht"] and not f["hb"]:
                cy, unc = f["bot"] - size / 2, px_unc + size_unc
            elif f["hb"] and not f["ht"]:
                cy, unc = f["top"] + size / 2, px_unc + size_unc
            else:
                raise ValueError(f"{label}: marker at {f['x']:.0f} has both edges hidden")
            unc += abs(cal.residual / cal.slope)
            at = fig.to_page(f["x"], cy, scale)
            pts.append(point(cal, cy, unc, at))

        glines = sorted([l for l in lines if inside(l["x"])], key=lambda l: -l["box"][2])
        if len(glines) != 3:
            raise ValueError(f"{label}: expected 3 horizontal lines (mean, two caps), found {len(glines)}")
        mean_l, caps = glines[0], sorted(glines[1:], key=lambda l: l["y"])
        lu = px_unc + abs(cal.residual / cal.slope)
        mv = point(cal, mean_l["y"], lu, (0, 0))
        ev = point(cal, caps[0]["y"], lu, (0, 0))
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": [mv["value"], mv["lo"], mv["hi"]],
                              "error": [ev["value"], ev["lo"], ev["hi"]]}}
    return {"groups": out}
