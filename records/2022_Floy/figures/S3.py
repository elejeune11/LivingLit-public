"""2022_Floy Fig. S3A and S3E (supplement-1 p. 4, one raster image of about 221 dpi).

A: percent cycling cells in the cTnT+ population; bars (mean) with SD error bars and one dot per well replicate,
coloured by differentiation (red, green, blue). Every dot stands alone; a few lie partly under the grey bar top,
error-bar line or caps, and their centres are taken from their visible edge (see centre()).
E: average sarcomere angle (SarcTrack2); bars (mean) with SD error bars and one black dot per image, piled in rows
of touching dots, so no group is countable: bars only. Many caps lie behind dots; a cap is found as a grey run of a
cap's length through the bar centre (see cap()).
Panels B (gating example), C, D and F are not read (no listed item group needs them).
The crop covers panels A, C and E; pixel positions are in the 300-dpi render of the crop.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, point
from _util import axis, runs, bar_top, upper_cap, bar

# frames (x0, y0, x1, y1) in px; x0 is the right column of the y-axis line, so that the tick marks fall in the
# window _util.ticks scans; y-tick labels printed: first value, step, count
FRAME = {"A": (129, 31, 654, 581), "E": (140, 1374, 780, 1924)}
TICKS = {"A": (0, 5, 7), "E": (0, 0.2, 11)}
# x of each bar's centre (midway between its outline's edges)
X = {"A": {"LAC": 253, "LAEC": 512}, "E": {"LAC": 219, "LAEC": 379, "LC": 540, "LEC": 700}}

LABELS = {
    "S3A_LAEC_LAC/LAEC": ("A", "LAEC"), "S3A_LAEC_LAC/LAC": ("A", "LAC"),
    "S3E_LAEC_LAC/LAEC": ("E", "LAEC"), "S3E_LAEC_LAC/LAC": ("E", "LAC"),
    "S3E_LAEC_LC/LAEC": ("E", "LAEC"), "S3E_LAEC_LC/LC": ("E", "LC"),
    "S3E_LAEC_LEC/LAEC": ("E", "LAEC"), "S3E_LAEC_LEC/LEC": ("E", "LEC"),
    "S3E_LEC_LC/LEC": ("E", "LEC"), "S3E_LEC_LC/LC": ("E", "LC"),
}


def native_dpi(fig):
    """Resolution of the page's one image (px per inch of page), from its pixel width and placed width."""
    (info,) = fig.page.get_image_info()
    return info["width"] / ((info["bbox"][2] - info["bbox"][0]) / 72)


def centre(b, sat, line, d):
    """Centre (px) of a coloured dot of diameter d from its visible blob. Along each axis, if the blob is shorter
    than the dot and only one side is covered by a grey line (an occluder: line pixels in the 3 px beyond that edge
    that run on past the dot on both sides, unlike the dot's own 1-px anti-aliased rim), the centre is (d - 1) / 2
    from the free edge; otherwise the centroid. Returns the centre and whether it was reconstructed."""
    x, y, w, h = b["box"]
    c = [b["x"], b["y"]]
    moved = False
    for ax, (lo, ext) in enumerate(((x, w), (y, h))):
        if ext >= d - 1:
            continue
        if ax == 0:  # a vertical occluder: line pixels beside the edge, above and below the box
            side = lambda c0, c1: (line[y - 3, c0:c1].any() and line[y + h + 2, c0:c1].any())
            before, after = side(lo - 3, lo), side(lo + ext, lo + ext + 3)
        else:  # a horizontal occluder: line pixels above/below the edge, left and right of the box
            side = lambda r0, r1: (line[r0:r1, x - 3].any() and line[r0:r1, x + w + 2].any())
            before, after = side(lo - 3, lo), side(lo + ext, lo + ext + 3)
        if before and not after:
            c[ax], moved = lo + ext - 1 - (d - 1) / 2, True
        elif after and not before:
            c[ax], moved = lo + (d - 1) / 2, True
    return c, moved


def cap(grey, xc, top, mean_y, width=(30, 48)):
    """Centre row of the topmost grey (70-199) horizontal run of a cap's length crossing xc, above the bar top;
    a 3-px horizontal closing first bridges a dot pixel that covers the error-bar line at xc. None if none."""
    m = ((grey >= 70) & (grey < 200)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((1, 3), np.uint8)) > 0
    rows = [y for y in range(top, int(mean_y) - 3)
            if any(s <= xc < e and width[0] <= e - s <= width[1] for s, e in runs(m[y]))]
    if not rows:
        return None
    first = [rows[0]]
    for y in rows[1:]:
        if y - first[-1] > 1:
            break
        first.append(y)
    return float(np.mean(first))


def read(fig):
    img, scale = fig.render(300)
    rgb = img.astype(int)
    grey = rgb.mean(2)
    sat = (rgb.max(2) - rgb.min(2)) > 60  # the coloured dots of A
    line = (grey < 200) & ~sat  # grey bar outlines, error bars and caps (and black dots in E)
    # interval: 0.6 px at the image's own resolution (coarser than 300 dpi) instead of 0.6 px at 300 dpi
    extra = 0.6 * 72 / native_dpi(fig) - 0.6 / scale

    cals = {}
    for p in FRAME:
        cal, unc = axis(fig, scale, grey, FRAME[p], *TICKS[p])
        cals[p] = (cal, unc + extra)

    out = {}
    # A: coloured dots, assigned to the nearer bar
    x0, y0, x1, y1 = FRAME["A"]
    found = [dict(b, x=b["x"] + x0 + 1, y=b["y"] + y0 + 1, box=[b["box"][0] + x0 + 1, b["box"][1] + y0 + 1,
                                                              b["box"][2], b["box"][3]])
             for b in blobs(sat[y0 + 1:y1 - 1, x0 + 1:x1 - 1], min_area=6)]
    full = [b for b in found if b["area"] >= 40]
    d = float(np.mean([(b["box"][2] + b["box"][3]) / 2 for b in full]))  # a whole dot's diameter
    cal, unc = cals["A"]
    for cond, xc in X["A"].items():
        mine = [b for b in found if abs(b["x"] - xc) == min(abs(b["x"] - v) for v in X["A"].values())]
        # whole dots are 7-9 px across, area 40-55; two touching dots would be about 15 px long, area 80 or more
        if any(b["box"][2] > d + 2 or b["box"][3] > d + 2 or b["area"] > 70 for b in mine):
            raise ValueError(f"A {cond}: a blob larger than one dot (touching dots)")
        pts = []
        for b in sorted(mine, key=lambda b: b["y"]):
            (px, py), moved = centre(b, sat, line, d)
            u = unc + (1.0 / scale if moved else 0.0)  # one more 300-dpi pixel for a centre taken from one edge
            xp, yp = fig.to_page(px, py, scale)
            pts.append(point(cal, yp, u, (xp, yp)))
        mean_y = bar_top(line, xc, 50, y1 - 4, y0 + 2)  # 50 px right of centre: outside the caps and the dots
        cap_y = upper_cap(line, xc, (55, 75), y0 + 2, int(mean_y) + 1)
        out[("A", cond)] = {"points": pts, "countable": True, "bar": bar(fig, scale, cal, unc, mean_y, cap_y)}

    # E: bars only
    x0, y0, x1, y1 = FRAME["E"]
    cal, unc = cals["E"]
    for cond, xc in X["E"].items():
        right = bar_top(line, xc, 40, y1 - 4, y0 + 2)
        left = bar_top(line, xc, -40, y1 - 4, y0 + 2)
        if abs(right - left) > 1:
            raise ValueError(f"E {cond}: bar top differs left and right ({left}, {right})")
        mean_y = (left + right) / 2
        cap_y = cap(grey, xc, y0 + 80, mean_y)  # below the significance brackets
        out[("E", cond)] = {"points": [], "countable": False, "bar": bar(fig, scale, cal, unc, mean_y, cap_y)}

    return {"groups": {label: out[key] for label, key in LABELS.items()}}
