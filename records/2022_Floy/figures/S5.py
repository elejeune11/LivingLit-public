"""2022_Floy Fig. S5B (supplement-1 p. 7, one raster image of about 220 dpi).

B: CM area (um^2) from thresholded cTnT+ images; bars (mean of 3 differentiations) with SD error bars and one black
dot per differentiation (the average of that differentiation). Only LAC and LAEC are read (the only listed item
groups: S5B_LAEC_LAC). Panels C-E (perimeter, aspect ratio, circularity) carry only omnibus items with no pair marked
and are not read; panel A is a schematic.
LAC: one dot stands alone above the bar top; the other two lie side by side at one height between the bar top and the
lower cap, forming one blob one dot high and two dots wide. Following this paper's other panels (Fig. 1C, 2A, 2B) it is
counted as two dots at that height, each a quarter of the blob's width from its centre; since the two centres cannot
be separated vertically, each carries one more 300-dpi pixel of interval. LAEC: three dots, each alone.
Pixel positions are in the 300-dpi render of the crop.
"""
from livinglit.figures.source import point
from _util import axis, blobs_in, markers, bar_top, upper_cap, bar

# frame (x0, y0, x1, y1) in px; x0 is the right column of the y-axis line, so that the light tick marks fall in the
# window _util.ticks scans; y-tick labels printed 0, 1000, ..., 8000
FRAME = (125, 77, 780, 696)
TICKS = (0, 1000, 9)
# x of each bar's error-bar line (midway between its caps' ends: LAC 189-234, LAEC 364-409)
X = {"LAC": 212, "LAEC": 386}

LABELS = {"S5B_LAEC_LAC/LAEC": "LAEC", "S5B_LAEC_LAC/LAC": "LAC"}


def native_dpi(fig):
    """Resolution of the page's one image (px per inch of page), from its pixel width and placed width."""
    (info,) = fig.page.get_image_info()
    return info["width"] / ((info["bbox"][2] - info["bbox"][0]) / 72)


def read(fig):
    img, scale = fig.render(300)
    grey = img.astype(int).mean(2)
    # dots are near-black filled discs (about 9 x 9 px, area about 50 below grey 60); bar outlines, error bars and
    # caps are grey lines (grey 60-200) that an opening with a 5-px kernel removes
    marker, line = grey < 60, grey < 200
    # interval: 0.6 px at the image's own resolution (coarser than 300 dpi) instead of 0.6 px at 300 dpi
    extra = 0.6 * 72 / native_dpi(fig) - 0.6 / scale
    cal, unc = axis(fig, scale, grey, FRAME, *TICKS)
    unc += extra
    x0, y0, x1, y1 = FRAME

    out = {}
    for cond, xc in X.items():
        found = blobs_in(marker, (xc - 30, y0 + 3, xc + 31, y1 - 3), 5)
        # one dot: at most 10 x 10 px, area <= 60. Two dots side by side at one height: one dot high (<= 10 px),
        # two dots wide (15-21 px), area 75-160 (the side-by-side pair in LAC is a solid 17 x 9 px blob, area 137,
        # its notches filled by the anti-aliased rims and the grey lines above and below it)
        single = (10, 10, 60)
        cs = markers(found, single=single, pair=(15, 21, 75, 160))
        if cs is None:
            raise ValueError(f"{cond}: dots overlap beyond a side-by-side pair")
        pairs = {(round(b["y"], 3)) for b in found if b["w"] > single[0]}
        pts = []
        for px, py in sorted(cs, key=lambda c: c[1]):
            u = unc + (1.0 / scale if round(py, 3) in pairs else 0.0)
            xp, yp = fig.to_page(px, py, scale)
            pts.append(point(cal, yp, u, (xp, yp)))
        # the bar's top edge 35 px right of the error-bar line (outside the 45-px caps and the dots); the upper cap
        mean_y = bar_top(line, xc, 35, y1 - 4, y0 + 2)
        cap_y = upper_cap(line, xc, (40, 52), y0 + 2, int(mean_y) + 1)
        out[cond] = {"points": pts, "countable": True, "bar": bar(fig, scale, cal, unc, mean_y, cap_y)}
    return {"groups": {label: out[cond] for label, cond in LABELS.items()}}
