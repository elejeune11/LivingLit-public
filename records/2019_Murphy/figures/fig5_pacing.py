"""Fig. 5a–c (main article, page 8): dot plots of DF, +dF/dt and −dF/dt at 0.5 Hz (top row) and 1 Hz (bottom row).

Raster figure (one embedded image at 300 dpi). Red filled circles = hCM-only control, blue filled triangles =
hCSC-supplemented (legend); Control is the left category, Supplemented the right (printed axis labels).
Tick labels are part of the image, so tick VALUES are the printed labels (top row: a 0..4 step 1, b/c 0..8 step 2;
bottom row: a 0..8 step 2, b/c 0..16 step 4) and tick POSITIONS are the dark tick marks left of each y axis;
the lowest tick coincides with the x axis. Each marker's position is the centre of its bounding box (circles and
triangles are drawn centred in a square symbol box). Bars: the widest horizontal line on a category is the
mean, the upper of the two shorter caps is the upper end of the SD bar. Markers are drawn over the bar lines;
a 3x3 opening removes the coloured fringes left along the black lines. A colour blob much larger than one
marker means touching markers: that group is not countable and only its bar is returned.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 300
RED = (250, 0, 5)
BLUE = (45, 68, 216)
# panel name -> (sub-rectangle in page points, tick values bottom to top)
PANELS = {
    "DF_05": ((100.0, 109.0, 246.0, 203.0), [0, 1, 2, 3, 4]),
    "pdFdt_05": ((246.0, 109.0, 392.5, 203.0), [0, 2, 4, 6, 8]),
    "ndFdt_05": ((392.5, 109.0, 531.5, 203.0), [0, 2, 4, 6, 8]),
    "DF_10": ((100.0, 215.0, 246.0, 311.0), [0, 2, 4, 6, 8]),
    "pdFdt_10": ((246.0, 215.0, 392.5, 311.0), [0, 4, 8, 12, 16]),
    "ndFdt_10": ((392.5, 215.0, 531.5, 311.0), [0, 4, 8, 12, 16]),
}
GROUPS = [("ctrl", RED), ("csc", BLUE)]  # left to right on the x axis


def _runs(v):
    out, st = [], None
    for i, b in enumerate(list(v) + [False]):
        if b and st is None:
            st = i
        if not b and st is not None:
            out.append((st, i - 1))
            st = None
    return out


def _opened(mask):
    import cv2
    return cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)


def _panel(fig, img, scale, rect, values):
    # panel window in pixels of the crop render
    X0, Y0 = int((rect[0] - fig.crop[0]) * scale), int((rect[1] - fig.crop[1]) * scale)
    X1, Y1 = int((rect[2] - fig.crop[0]) * scale), int((rect[3] - fig.crop[1]) * scale)
    sub = img[Y0:Y1, X0:X1]
    dark = sub.astype(int).max(axis=2) < 100  # black, not red or blue
    # y axis: the columns holding the longest dark vertical run; x axis likewise for rows
    vlen = [max([b - a + 1 for a, b in _runs(dark[:, x])] or [0]) for x in range(dark.shape[1])]
    longest = max(vlen)
    axis_cols = [x for x, L in enumerate(vlen) if L >= longest - 2]
    ax_left, ax_right = min(axis_cols), max(axis_cols)
    hlen = [max([b - a + 1 for a, b in _runs(dark[y, :])] or [0]) for y in range(dark.shape[0])]
    longest_h = max(hlen)
    axis_rows = [y for y, L in enumerate(hlen) if L >= longest_h - 2]
    ax_top, ax_bottom = min(axis_rows), max(axis_rows)
    # y ticks: dark runs in the column just left of the y axis
    ticks = [(a + b) / 2 for a, b in _runs(dark[:, ax_left - 6])]
    if len(ticks) != len(values):
        raise ValueError(f"expected {len(values)} y ticks, found {len(ticks)}")
    ticks = sorted(ticks, reverse=True)  # bottom first
    if abs(ticks[0] - (ax_top + ax_bottom) / 2) > 1.5:
        raise ValueError("lowest tick is not at the x axis")
    cal = calibrate([(Y0 + t, v) for t, v in zip(ticks, values)])  # positions in crop pixels
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)  # pixels of the 300-dpi render
    # category ticks: dark runs in the row just below the x axis, right of the y axis
    row = dark[ax_bottom + 6, ax_right + 1:]
    cats = [ax_right + 1 + (a + b) / 2 for a, b in _runs(row)]
    if len(cats) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} category ticks, found {len(cats)}")
    out = {}
    for (g, colour), cx in zip(GROUPS, cats):
        lo_x, hi_x = int(cx - 125), int(cx + 125)
        # bar lines: rows whose dark extent near the category is wide
        lines = []
        for y in range(0, ax_top - 3):
            xs = np.nonzero(dark[y, lo_x:hi_x])[0]
            if len(xs) > 30 and xs.max() - xs.min() > 40:
                lines.append((y, xs.max() - xs.min()))
        groups_y = []
        for y, w in lines:
            if groups_y and y - groups_y[-1][-1][0] <= 1:
                groups_y[-1].append((y, w))
            else:
                groups_y.append([(y, w)])
        bars = [(sum(y for y, _ in grp) / len(grp), max(w for _, w in grp)) for grp in groups_y]
        if len(bars) != 3:
            raise ValueError(f"expected 3 bar lines for {g}, found {len(bars)}")
        mean = max(bars, key=lambda b: b[1])
        top = min((b for b in bars if b is not mean), key=lambda b: b[0])
        m = point(cal, Y0 + mean[0], unc, fig.to_page(X0 + cx, Y0 + mean[0], scale))
        e = point(cal, Y0 + top[0], unc, fig.to_page(X0 + cx, Y0 + top[0], scale))
        bar = {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}
        # markers of this group's colour nearest this category
        mask = _opened(colour_mask(sub, colour, 90))
        mask[ax_top - 2:] = False
        mks = [b for b in blobs(mask, 20) if min(cats, key=lambda c: abs(c - b["x"])) == cx]
        areas = sorted(b["area"] for b in mks)
        single = areas[len(areas) // 2]
        alone = all(b["area"] < 1.5 * single for b in mks)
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
    for name, (rect, values) in PANELS.items():
        for g, v in _panel(fig, img, scale, rect, values).items():
            groups[f"{name}_{g}"] = v
    return {"groups": groups}
