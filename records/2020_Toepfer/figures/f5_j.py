"""Fig. 5J, page 11 of cir-141-828.pdf: phosphoenolpyruvate (PEP), individual samples plus mean ± SEM.

All of Fig. 5 is one embedded raster image (1174 px across 422 pt, about 200 dpi native), read here from a
300 dpi render. WT samples are black circles, MYH7 403/+ samples red squares; the mean and SEM lines, axes
and ticks are black. Markers are about 11 px across at 300 dpi; lines are 2 to 4 px thick.

Only panel J of 5F-5K is read: in 5F, 5G, 5H, 5I and 5K the WT circles touch one another in clusters, so no
raster count of the reference group is possible (see figures.yaml no_points F5FK). In 5J no two markers touch.

WT (black): a morphological opening with an 8 px disc removes every line (axes, mean, SEM, ticks) and keeps
each circle whole. Three circles sit on the x axis (value 0); the opening removes the axis line through them.
One circle sits on the SEM stem against the mean line; it keeps a strip of that line, so its centre is
rebuilt from its lower edge and the median marker height (1 px wider interval).

MYH7 403/+ (red): read from a red colour mask. A square crossed by a black SEM cap loses the rows under the
cap; its centre is rebuilt from the edge away from the cap and the median square side (1 px wider interval).

Axes: y tick marks are short dark rows left of the y axis (printed values 400, 300, 200, 100, 0 from the
top); the category tick marks under the x axis give each group's centre. The mean line and SEM caps are
horizontal black runs centred on the group's centre; the longest is the mean, the highest of the others the
upper end of the SEM bar.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
UNC_PX = 0.75  # half a native image pixel (~200 dpi) is 0.75 px at 300 dpi; above the 0.6 px default
OPEN_PX = 8  # disc diameter: wider than any line, narrower than a marker
REBUILT_EXTRA_PX = 1.0
TICKS = [400, 300, 200, 100, 0]  # printed y tick values, top to bottom
GROUPS = ["wt", "h403"]  # left to right
LINE_OUT = 6


def _runs(idx):
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(o) for o in out]


def _longest_run(v):
    best = cur = 0
    for b in v:
        cur = cur + 1 if b else 0
        best = max(best, cur)
    return best


def _axes(dark):
    """(first, last) column of the y axis and (first, last) row of the x axis."""
    lc = [_longest_run(dark[:, c]) for c in range(dark.shape[1])]
    lr = [_longest_run(dark[r, :]) for r in range(dark.shape[0])]
    L = max(lc)
    cols = [c for c, v in enumerate(lc) if v > 0.9 * L]
    L = max(lr)
    rows = [r for r, v in enumerate(lr) if v > 0.9 * L]
    if max(cols) - min(cols) > 6 or max(rows) - min(rows) > 6:
        raise ValueError(f"axes not found cleanly: cols {cols}, rows {rows}")
    return (min(cols), max(cols)), (min(rows), max(rows))


def _hlines(dark, cx, ybot, min_len=30, tol=6):
    """Horizontal dark runs centred on column cx above row ybot: [(row, length)]."""
    rows = []
    c = int(round(cx))
    for r in range(0, int(ybot)):
        v = dark[r]
        if not v[c]:
            continue
        a = b = c
        while a > 0 and v[a - 1]:
            a -= 1
        while b < len(v) - 1 and v[b + 1]:
            b += 1
        if b - a + 1 >= min_len and abs((a + b) / 2 - cx) <= tol:
            rows.append((r, b - a + 1))
    return [((s + e) / 2, max(L for r, L in rows if s <= r <= e)) for s, e in _runs([r for r, _ in rows])]


def _line_row(dark, r, bx0, bx1):
    right = dark[r, bx1 + 1:bx1 + 1 + LINE_OUT]
    left = dark[r, max(bx0 - LINE_OUT, 0):bx0]
    return (len(right) == LINE_OUT and right.all()) or (len(left) == LINE_OUT and left.all())


def _black_centre(dark, b, diam):
    """Vertical centre of a black circle blob and whether it was rebuilt (a strip of a line left on it)."""
    bx0, by0, w, h = b["box"]
    bx1, by1 = bx0 + w - 1, by0 + h - 1
    if h <= diam + 1:
        return b["y"], False
    ext = int(round(h - diam))
    top = any(_line_row(dark, r, bx0, bx1) for r in range(by0, by0 + ext))
    bot = any(_line_row(dark, r, bx0, bx1) for r in range(by1 - ext + 1, by1 + 1))
    if bot and not top:
        return by0 + (diam - 1) / 2, True
    if top and not bot:
        return by1 - (diam - 1) / 2, True
    raise ValueError(f"circle at ({b['x']:.0f},{b['y']:.0f}) of height {h}: line on "
                     f"{'both sides' if top else 'neither side'}")


def _red_centre(black, b, side):
    """Vertical centre of a red square blob; a square cut by a black line is rebuilt from its free edge."""
    bx0, by0, w, h = b["box"]
    bx1, by1 = bx0 + w - 1, by0 + h - 1
    if h >= side - 1:
        return b["y"], False
    above = black[max(by0 - 2, 0):by0, bx0:bx1 + 1].any(axis=1).any()
    below = black[by1 + 1:by1 + 3, bx0:bx1 + 1].any(axis=1).any()
    if above and not below:
        return by1 - (side - 1) / 2, True
    if below and not above:
        return by0 + (side - 1) / 2, True
    raise ValueError(f"red square at ({b['x']:.0f},{b['y']:.0f}) of height {h}: cut on "
                     f"{'both sides' if above else 'neither side'}")


def read(fig):
    import cv2
    img, scale = fig.render(DPI)
    black = img.max(axis=2) < 110
    red = (img[:, :, 0] > 180) & (img[:, :, 1] < 90) & (img[:, :, 2] < 90)
    axcols, axrows = _axes(black)

    band = black[:axrows[1] + 1, axcols[0] - 7:axcols[0] - 1]
    yt = [(s + e) / 2 for s, e in _runs(np.where(band.all(axis=1))[0])]
    if len(yt) != len(TICKS):
        raise ValueError(f"found {len(yt)} y ticks, expected {len(TICKS)}")
    cal = calibrate([(fig.to_page(0, t, scale)[1], v) for t, v in zip(yt, TICKS)])
    unc_pt = UNC_PX / scale + cal.residual / abs(cal.slope)
    extra = REBUILT_EXTRA_PX / scale

    band = black[axrows[1] + 2:axrows[1] + 7, axcols[1] + 3:]
    xt = [(s + e) / 2 + axcols[1] + 3 for s, e in _runs(np.where(band.all(axis=0))[0])]
    if len(xt) != 2:
        raise ValueError(f"found category ticks {xt}, expected 2")

    # black circles: everything right of the y axis, down to just below the x axis
    plot = np.zeros_like(black)
    plot[:axrows[1] + 8, axcols[1] + 2:] = black[:axrows[1] + 8, axcols[1] + 2:]
    disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (OPEN_PX, OPEN_PX))
    opened = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_OPEN, disc) > 0
    bl = blobs(opened, min_area=40)
    diam = float(np.median([b["box"][3] for b in bl]))
    area = float(np.median([b["area"] for b in bl]))
    for b in bl:
        if b["area"] > 1.7 * area or b["box"][2] > 1.7 * diam:
            raise ValueError(f"black blob at ({b['x']:.0f},{b['y']:.0f}) is not one marker")
        b["cy"], b["rebuilt"] = _black_centre(plot, b, diam)

    rl = blobs(red, min_area=20)
    side = float(np.median([b["box"][2] for b in rl]))
    for b in rl:
        if b["area"] > 1.7 * side * side or b["box"][2] > side + 1:
            raise ValueError(f"red blob at ({b['x']:.0f},{b['y']:.0f}) is not one marker")
        b["cy"], b["rebuilt"] = _red_centre(black, b, side)

    groups = {}
    for i, (g, cx) in enumerate(zip(GROUPS, xt)):
        other = xt[1 - i]
        mine = [b for b in (bl if g == "wt" else rl) if abs(b["x"] - cx) < abs(b["x"] - other)]
        stray = [b for b in (rl if g == "wt" else bl) if abs(b["x"] - cx) < abs(b["x"] - other)]
        if stray:
            raise ValueError(f"group {g}: marker of the other group's colour at {[(b['x'], b['y']) for b in stray]}")
        pts = []
        for b in sorted(mine, key=lambda b: (b["cy"], b["x"])):
            px, py = fig.to_page(b["x"], b["cy"], scale)
            pts.append(point(cal, py, unc_pt + (extra if b["rebuilt"] else 0.0), (px, py)))
        entry = {"points": pts, "countable": True}
        lines = _hlines(black, cx, axrows[0] - 2)
        if lines:
            mean_row = max(lines, key=lambda l: l[1])[0]
            my = fig.to_page(0, mean_row, scale)[1]
            p = point(cal, my, unc_pt, (fig.to_page(cx, 0, scale)[0], my))
            entry["bar"] = {"mean": [p["value"], p["lo"], p["hi"]]}
            caps = [r for r, L in lines if r < mean_row]
            if caps:
                ey = fig.to_page(0, min(caps), scale)[1]
                e = point(cal, ey, unc_pt, (0, ey))
                entry["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
        groups[g] = entry
    return {"groups": groups}
