"""Fig. 1d (page 3): rat growth factor array, integrated density / positive control, 12 factors x 3 groups.

The panel is a raster image embedded at 300 dpi. Each factor has three columns: native placenta
(black circles), DP (red squares), BCP (blue triangles), each with a black mean line and SEM bar.

Calibration: the four major y-axis ticks (printed 0, 2, 4, 6) found as dark runs left of the axis line.
Points: black circles are found after a morphological opening that removes the thin mean lines, error
bars and asterisks; a column is countable only when every component there has the area of one circle
(so no marker overlaps another or is partly hidden). Red and blue markers overlap in every column, so
DP and BCP give no points. Means: the 3-px black mean line (14-20 px long) through the column centre.
Errors: the 8-px cap at the top of the 3-px stem, read only when the stem and cap are clear of markers.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, point

DPI = 300
FACTORS = ["ActivinA", "BDNF", "bNGF", "bFGF", "GDNF", "GMCSF", "HGF", "IGF1", "PDGFAA", "PDGFBB", "IGFBP5", "VEGFA"]
TICK_VALUES = [0.0, 2.0, 4.0, 6.0]           # printed y tick labels, bottom to top
OFFSET = {"native": -16.8, "DP": 0.0, "BCP": 16.8}  # column centre relative to the factor's x tick (px)
LEGEND_BOX = (190, 40, 470, 130)             # x0, y0, x1, y1 (px): legend symbols and text
TOP_TEXT_Y = 72                              # '*p<0.05 vs. Native Placenta' lies above this row
# items whose comparisons the record lists: (item suffix, group)
ITEMS = [("DP_native", "DP"), ("DP_native", "native"), ("BCP_native", "BCP"), ("BCP_native", "native")]


def _runs(v):
    """[(start, end)] of True runs in a 1-D boolean array (end inclusive)."""
    out, s = [], None
    for i, b in enumerate(v):
        if b and s is None:
            s = i
        elif not b and s is not None:
            out.append((s, i - 1))
            s = None
    if s is not None:
        out.append((s, len(v) - 1))
    return out


def _width(mask, y, c):
    """Length of the run of mask pixels in row y that contains column c (0 if c is not set)."""
    if not mask[y, c]:
        return 0
    a = c
    while a - 1 >= 0 and mask[y, a - 1]:
        a -= 1
    b = c
    while b + 1 < mask.shape[1] and mask[y, b + 1]:
        b += 1
    return b - a + 1


def read(fig):
    img, scale = fig.render(DPI)
    a = img.astype(int)
    colourful = (a.max(2) - a.min(2)) > 80
    black = (a.max(2) < 110) & ~colourful

    # axes
    cols = black.sum(0)
    axis_x = min(x for x in range(len(cols)) if cols[x] >= 0.9 * cols.max())  # left edge of the y-axis line
    rows = black.sum(1)
    axis_y = [y for y in range(len(rows)) if rows[y] >= 0.8 * rows.max()]
    axis_top = min(axis_y)
    ticks = [((s + e) / 2, None) for s, e in _runs(black[:, axis_x - 8:axis_x].sum(1) >= 6)]
    ticks = [t for t in ticks if t[0] < max(axis_y) + 2]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} major y ticks, found {len(ticks)}")
    ticks.sort(key=lambda t: -t[0])
    cal = calibrate([(y, v) for (y, _), v in zip(ticks, TICK_VALUES)])
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    xband = black[max(axis_y) + 3:max(axis_y) + 10, :].sum(0) >= 5
    xticks = [(s + e) / 2 for s, e in _runs(xband) if s > axis_x + 5]
    if len(xticks) != len(FACTORS):
        raise ValueError(f"expected {len(FACTORS)} x ticks, found {len(xticks)}")

    # black markers: open away lines (3 px) and asterisks, keep 10-px circles
    bm = black.copy()
    bm[axis_top - 2:, :] = False
    bm[:, :axis_x + 4] = False
    bm[:TOP_TEXT_Y, :] = False
    x0, y0, x1, y1 = LEGEND_BOX
    bm[y0:y1, x0:x1] = False
    opened = cv2.morphologyEx(bm.astype(np.uint8), cv2.MORPH_OPEN,
                              cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    n, _, st, ce = cv2.connectedComponentsWithStats(opened, connectivity=8)
    comps = [{"x": ce[i][0], "y": ce[i][1], "area": int(st[i, 4]), "w": int(st[i, 2]), "h": int(st[i, 3])}
             for i in range(1, n)]
    ref = float(np.median([c["area"] for c in comps]))

    def at(px, py):
        return fig.to_page(px + 0.5, py + 0.5, scale)

    def bar(c):
        """Mean line and SEM cap through column c (pixel index), or {}."""
        cands = []
        for s, e in _runs(np.array([14 <= _width(black, y, c) <= 20 for y in range(axis_top - 2)])):
            if 2 <= e - s + 1 <= 4 and _width(black, s - 1, c) < 10 and _width(black, e + 1, c) < 10:
                cands.append((s, e))
        if len(cands) != 1:
            return {}
        s, e = cands[0]
        my = (s + e) / 2
        out = {"mean": [cal.value(my), *cal.interval(my, unc)]}
        y = s - 1
        while y > 0 and 2 <= _width(black, y, c) <= 5 and not colourful[y, c - 3:c + 4].any():
            y -= 1
        cap = []
        while y > 0 and 6 <= _width(black, y, c) <= 11 and not colourful[y, c - 6:c + 7].any():
            cap.append(y)
            y -= 1
        if 2 <= len(cap) <= 4 and not black[y, c - 6:c + 7].any() and not colourful[y, c - 6:c + 7].any():
            cy = (min(cap) + max(cap)) / 2
            out["error"] = [cal.value(cy), *cal.interval(cy, unc)]
        return out

    found = {}
    for f, tx in zip(FACTORS, xticks):
        for g, off in OFFSET.items():
            col = tx + off
            c = int(round(col))
            entry = {"points": [], "countable": False, "bar": bar(c)}
            if g == "native":
                here = [k for k in comps if abs(k["x"] - col) <= 8.5]
                if here and all(0.75 * ref <= k["area"] <= 1.3 * ref for k in here):
                    entry["countable"] = True
                    for k in sorted(here, key=lambda k: k["y"]):
                        extra = max(0, max(k["w"], k["h"]) - 11) / 2  # a line remnant can widen the blob
                        entry["points"].append(point(cal, k["y"], unc + extra, at(k["x"], k["y"])))
            found[(f, g)] = entry

    groups = {}
    for f in FACTORS:
        for suffix, g in ITEMS:
            e = found[(f, g)]
            groups[f"{f}_{suffix}/{g}"] = {"points": list(e["points"]), "countable": e["countable"],
                                           "bar": dict(e["bar"])}
    return {"groups": groups}
