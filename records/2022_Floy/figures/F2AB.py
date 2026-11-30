"""2022_Floy Fig. 2A, B (journal version p. 148, one raster image at 300 dpi).

Bars (mean of 3 differentiations) with SD error bars and one dot per differentiation (the average of one well).
A: fold change in number of CMs (cTnT+) relative to CPCs seeded. B: percentage Ki67+ of MF20+ cells.
Panels E (micrographs), F (bars with SD, no dots) and G (histogram) plot no individual points and are not read.
Pixel positions are in the 300-dpi render of the crop (the image's own resolution).
"""
from _util import axis, blobs_in, markers, bar_top, upper_cap, to_points, bar

# panel frames (x0, y0, x1, y1) in px (x0 is the right column of the y-axis line, so that the light tick marks fall in
# the window _util.ticks scans); y-tick labels printed: first value, step, count
PANELS = {
    "A": {"frame": (156, 98, 798, 676), "ticks": (0, 0.5, 6)},
    "B": {"frame": (950, 96, 1641, 681), "ticks": (0, 5, 5)},
}
# x of each bar's centre (midway between its outline's edges), conditions in printed order
X = {"A": (236, 397, 557, 718), "B": (1038, 1209, 1382, 1554)}
ORDER = ("LAC", "LAEC", "LC", "LEC")

# figure group label -> (panel, condition); a condition shared by several items is read once and listed under each
LABELS = {
    "F2A_LAEC_LC/LAEC": ("A", "LAEC"), "F2A_LAEC_LC/LC": ("A", "LC"),
    "F2A_LAEC_LEC/LAEC": ("A", "LAEC"), "F2A_LAEC_LEC/LEC": ("A", "LEC"),
    "F2B_LAEC_LC/LAEC": ("B", "LAEC"), "F2B_LAEC_LC/LC": ("B", "LC"),
    "F2B_LEC_LC/LEC": ("B", "LEC"), "F2B_LEC_LC/LC": ("B", "LC"),
}


def read(fig):
    img, scale = fig.render(300)
    grey = img.astype(int).mean(2)
    # markers are near-black filled dots (about 7 x 8 px); bar outlines, error bars and caps are grey lines
    marker, line = grey < 60, grey < 200

    cache = {}
    for panel, cond in set(LABELS.values()):
        frame = PANELS[panel]["frame"]
        x0, y0, x1, y1 = frame
        cal, unc = axis(fig, scale, grey, frame, *PANELS[panel]["ticks"])
        xc = X[panel][ORDER.index(cond)]
        # an opening with a 5-px kernel keeps the dots and removes the error-bar lines and caps (at most 4 px thick)
        found = blobs_in(marker, (xc - 30, y0 + 3, xc + 31, y1 - 3), 5)
        # one dot: at most 8 x 10 px, area <= 55; two dots side by side at one height: 14-20 x <= 10 px, area 75-115
        cs = markers(found, single=(8, 10, 55), pair=(14, 20, 75, 115))
        # the bar's top edge, 30 px right of centre (outside the 40-46 px caps and the dots); the upper cap
        mean_y = bar_top(line, xc, 30, y1 - 4, y0 + 2)
        cap_y = upper_cap(line, xc, (38, 50), y0 + 2, int(mean_y) + 1)
        g = {"points": [], "countable": cs is not None, "bar": bar(fig, scale, cal, unc, mean_y, cap_y)}
        if cs is not None:
            g["points"] = to_points(fig, scale, cal, unc, cs)
        cache[(panel, cond)] = g
    return {"groups": {label: cache[key] for label, key in LABELS.items()}}
