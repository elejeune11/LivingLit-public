"""Fig. 10a–d (main article, page 13): dot plots for MSN02-4 hCMs at 1.25 Hz pacing.

a developed force, b +dF/dt, c −dF/dt at day 6; d developed force at days 8 and 10. Axes "(normalized)",
values normalised to mean control hECT (legend).

Raster figure (one embedded image at 300 dpi). Red filled circles = hCM-only control, blue filled triangles =
hCSC-supplemented (legend). In a–c Control is the left category and Supplemented the right (printed axis
labels); in d the order is Day 8 control, Day 8 supplemented, Day 10 control, Day 10 supplemented (printed
"Day 8" / "Day 10" labels under each pair, colours by legend). Tick labels are part of the image, so tick VALUES
are the printed labels (a–c 0..15 step 5; d 0..8 step 2) and tick POSITIONS are the dark tick marks left of each
y axis; the lowest tick coincides with the x axis.

Categories are located from the mean lines (they have no x-axis ticks in d): rows whose dark pixels near one
x position number at least MIN_LINE_PX and are centred on it. Per category the widest rows are the mean line and
the line rows at the top end of the vertical SD line (followed up from the mean through dark or marker pixels,
so the significance asterisks above the bar are skipped) are the upper SD cap. Where the cap touches the mean line (the controls' small
SDs) the visible cap rows are only part of a 4-px line, so the error interval is widened by LINE_PX / 2.
Markers: colour masks opened with a 3x3 kernel (removes anti-aliased fringes along black lines); each marker's
position is the centre of its bounding box; a marker belongs to the nearest category of its colour. Blobs
above the top tick (the legend) are excluded. A colour blob much larger than one marker would mean touching
markers: that group would be returned as a bar only (none occurs here).
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
RED = (250, 0, 5)
BLUE = (45, 68, 216)
MIN_LINE_PX = 25  # dark pixels in a row for a bar line (asterisks and the vertical SD line have fewer)
LINE_PX = 4  # thickness of the black bar lines at 300 dpi
GAP_PX = 25  # a marker (about 19 px) drawn over a bar line splits its dark run by less than this
XS, YS = 304.6, 522.0  # page points separating the panel columns and rows
# panel name -> (sub-rectangle in page points, tick values bottom to top, slots left to right)
DAY6 = [("ctrl_d6", RED), ("csc_d6", BLUE)]
PANELS = {
    "DF_d6": ((None, None, XS, YS), [0, 5, 10, 15], DAY6),
    "pdFdt_d6": ((XS, None, None, YS), [0, 5, 10, 15], DAY6),
    "ndFdt_d6": ((None, YS, XS, None), [0, 5, 10, 15], DAY6),
    "DF": ((XS, YS, None, None), [0, 2, 4, 6, 8],
           [("ctrl_d8", RED), ("csc_d8", BLUE), ("ctrl_d10", RED), ("csc_d10", BLUE)]),
}


def _runs(v):
    out, st = [], None
    for i, b in enumerate(list(v) + [False]):
        if b and st is None:
            st = i
        if not b and st is not None:
            out.append((st, i - 1))
            st = None
    return out


def _longest(v):
    return max([b - a + 1 for a, b in _runs(v)] or [0])


def _opened(mask):
    import cv2
    return cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)


def _blocks(rows):
    out = []
    for r in rows:
        if out and r[0] - out[-1][-1][0] <= 1:
            out[-1].append(r)
        else:
            out.append([r])
    return out


def _panel(fig, img, scale, rect, values, slots):
    c = fig.crop
    rect = [c[i] if v is None else v for i, v in enumerate(rect)]
    X0, Y0 = int((rect[0] - c[0]) * scale), int((rect[1] - c[1]) * scale)
    X1, Y1 = int((rect[2] - c[0]) * scale), int((rect[3] - c[1]) * scale)
    sub = img[Y0:Y1, X0:X1]
    dark = dark_mask(sub)
    vlen = [_longest(dark[:, x]) for x in range(dark.shape[1])]
    axis_cols = [x for x, L in enumerate(vlen) if L >= max(vlen) - 2]
    ax_left, ax_right = min(axis_cols), max(axis_cols)
    hlen = [_longest(dark[y, :]) for y in range(dark.shape[0])]
    axis_rows = [y for y, L in enumerate(hlen) if L >= max(hlen) - 2]
    ax_top, ax_bottom = min(axis_rows), max(axis_rows)
    ticks = sorted(((a + b) / 2 for a, b in _runs(dark[:, ax_left - 6])), reverse=True)
    if len(ticks) != len(values):
        raise ValueError(f"expected {len(values)} y ticks, found {len(ticks)}")
    if abs(ticks[0] - (ax_top + ax_bottom) / 2) > 1.5:
        raise ValueError("lowest tick is not at the x axis")
    cal = calibrate([(Y0 + t, v) for t, v in zip(ticks, values)])
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    top_tick = ticks[-1]
    # mean lines: rows' long dark runs right of the y axis, above the x axis
    runs = []
    for y in range(int(top_tick) - 5, ax_top - 3):
        segs = []  # dark runs of one row, joined across gaps of up to GAP_PX (a marker drawn over a line)
        for a, b in _runs(dark[y, ax_right + 3:]):
            if segs and a - segs[-1][1] <= GAP_PX:
                segs[-1][1] = b
            else:
                segs.append([a, b])
        for a, b in segs:
            if b - a + 1 >= 60:
                runs.append((ax_right + 3 + (a + b) / 2, y, b - a + 1))
    cents = []
    for x, _, _ in sorted(runs):
        if cents and x - cents[-1][-1] <= 6:
            cents[-1].append(x)
        else:
            cents.append([x])
    cats = [float(np.median(g)) for g in cents]
    if len(cats) != len(slots):
        raise ValueError(f"expected {len(slots)} categories, found {len(cats)}: {cats}")
    half = min(80, min(b - a for a, b in zip(cats, cats[1:])) / 2)
    masks = {RED: _opened(colour_mask(sub, RED, 90)), BLUE: _opened(colour_mask(sub, BLUE, 90))}
    found = {col: [b for b in blobs(m, 20) if b["y"] > top_tick - 5 and b["y"] < ax_top - 2 and b["x"] > ax_right]
             for col, m in masks.items()}
    out = {}
    for (g, colour), cx in zip(slots, cats):
        lo_x, hi_x = int(cx - half), int(cx + half)
        rows = []
        for y in range(int(top_tick) - 5, ax_top - 3):
            xs = np.nonzero(dark[y, lo_x:hi_x])[0]
            if len(xs) >= MIN_LINE_PX and abs(lo_x + (xs.min() + xs.max()) / 2 - cx) < 4:
                rows.append((y, xs.max() - xs.min()))
        if not rows:
            raise ValueError(f"no bar lines for {g}")
        widest = max(w for _, w in rows)
        mean_rows = [y for y, w in rows if w >= widest - 3]
        my = (min(mean_rows) + max(mean_rows)) / 2
        # top end of the vertical SD line: walk up from the mean through dark or marker-coloured pixels
        cols = slice(int(round(cx)) - 1, int(round(cx)) + 2)
        passable = dark[:, cols].any(axis=1) | colour_mask(sub[:, cols], colour, 90).any(axis=1)
        ty = min(mean_rows)
        while ty > 0 and passable[ty - 1]:
            ty -= 1
        first = next(b for b in _blocks(rows) if b[-1][0] >= ty)  # skips asterisks above the bar
        cap = [y for y, _ in first if y < min(mean_rows)]
        merged = any(y in mean_rows for y, _ in first)
        cy = (min(cap) + max(cap)) / 2 if cap else my
        eunc = unc + (LINE_PX / 2 if merged else 0)
        m = point(cal, Y0 + my, unc, fig.to_page(X0 + cx, Y0 + my, scale))
        e = point(cal, Y0 + cy, eunc, fig.to_page(X0 + cx, Y0 + cy, scale))
        bar = {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}
        same = [cats[i] for i, s in enumerate(slots) if s[1] == colour]
        mks = [b for b in found[colour] if min(same, key=lambda q: abs(q - b["x"])) == cx]
        areas = sorted(b["area"] for b in mks)
        alone = bool(mks) and all(b["area"] < 1.5 * areas[len(areas) // 2] for b in mks)
        if not alone:
            out[g] = {"points": [], "countable": False, "bar": bar}
            continue
        pts = []
        for b in sorted(mks, key=lambda b: (b["x"], b["y"])):
            bx, by, bw, bh = b["box"]
            py = Y0 + by + (bh - 1) / 2
            pts.append(point(cal, py, unc, fig.to_page(X0 + bx + (bw - 1) / 2, py, scale)))
        out[g] = {"points": pts, "countable": True, "bar": bar}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    groups = {}
    for name, (rect, values, slots) in PANELS.items():
        for g, v in _panel(fig, img, scale, rect, values, slots).items():
            groups[f"{name.split('_')[0]}_{g}"] = v
    return {"groups": groups}
