"""2022_Floy Fig. 1B, C, E, F (journal version p. 146, one raster image at 300 dpi).

Bars (mean) with error bars and one dot per differentiation. B: percentage cTnT+ (red) and Calponin+ (blue).
C: % MLC2v+ of cTnT+. E: % cTnI+ of cTnT+. F: median FSC of cTnT+ (normalised). Panel D is not read (no item
group needs it). Pixel positions are in the 300-dpi render of the crop (the image's own resolution).
"""
from _util import axis, blobs_in, markers, bar_top, upper_cap, to_points, bar

# panel frames (x0, y0, x1, y1) in px; y-tick labels printed: first value, step, count
PANELS = {
    "B": {"frame": (1150, 156, 1886, 797), "ticks": (0, 10, 11)},
    "C": {"frame": (187, 956, 941, 1597), "ticks": (0, 10, 6)},
    "E": {"frame": (186, 1736, 941, 2375), "ticks": (0, 2, 6)},
    "F": {"frame": (1110, 1735, 1857, 2375), "ticks": (0, 0.2, 7)},
}
X_CFE = {"C": (280, 469, 657, 846), "E": (280, 469, 657, 846), "F": (1203, 1390, 1576, 1763)}
ORDER = ("LAC", "LAEC", "LC", "LEC")
# B: x of each condition's red (cTnT) and blue (Calponin) bar centre
X_B = {"cTnT": {"LAEC": 1425, "LEC": 1793}, "Calponin": {"LAC": 1199, "LAEC": 1383}}

# figure group label -> (panel, series, condition)
LABELS = {
    "F1B_ctnt/LAEC": ("B", "cTnT", "LAEC"), "F1B_ctnt/LEC": ("B", "cTnT", "LEC"),
    "F1B_calponin/LAC": ("B", "Calponin", "LAC"), "F1B_calponin/LAEC": ("B", "Calponin", "LAEC"),
    "F1C_LAEC_LAC/LAEC": ("C", None, "LAEC"), "F1C_LAEC_LAC/LAC": ("C", None, "LAC"),
    "F1C_LAEC_LC/LAEC": ("C", None, "LAEC"), "F1C_LAEC_LC/LC": ("C", None, "LC"),
    "F1C_LAEC_LEC/LAEC": ("C", None, "LAEC"), "F1C_LAEC_LEC/LEC": ("C", None, "LEC"),
    "F1E_LAEC_LEC/LAEC": ("E", None, "LAEC"), "F1E_LAEC_LEC/LEC": ("E", None, "LEC"),
    "F1E_LEC_LC/LEC": ("E", None, "LEC"), "F1E_LEC_LC/LC": ("E", None, "LC"),
    "F1F_LAEC_LEC/LAEC": ("F", None, "LAEC"), "F1F_LAEC_LEC/LEC": ("F", None, "LEC"),
    "F1F_LEC_LC/LEC": ("F", None, "LEC"), "F1F_LEC_LC/LC": ("F", None, "LC"),
}


def read(fig):
    img, scale = fig.render(300)
    rgb = img.astype(int)
    grey = rgb.mean(2)
    R, G, B = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    # black panels: markers are near-black filled dots; bar outlines and error bars are thinner grey lines
    black_marker, black_line = grey < 60, grey < 200
    colour_marker = {"cTnT": (R - G > 100) & (R - B > 80), "Calponin": (B - R > 90) & (B - G > 50)}
    colour_line = {"cTnT": (R - G > 40) & (R - B > 25), "Calponin": (B - R > 40) & (B - G > 20)}

    cache = {}
    for panel, series, cond in set(LABELS.values()):
        x0, y0, x1, y1 = PANELS[panel]["frame"]
        cal, unc = axis(fig, scale, grey, PANELS[panel]["frame"], *PANELS[panel]["ticks"])
        if panel == "B":
            xc = X_B[series][cond]
            found = blobs_in(colour_marker[series], (xc - 8, y0 + 3, xc + 9, y1 - 2), 3)
            # one dot: at most 7 x 8 px, area <= 42 px (dots that touch overlap and are not counted)
            cs = markers(found, single=(7, 8, 42), pair=None)
            line, half_bar, cap_w = colour_line[series], 15, (17, 24)
        else:
            xc = X_CFE[panel][ORDER.index(cond)]
            found = blobs_in(black_marker, (xc - 26, y0 + 3, xc + 27, y1 - 3), 7)
            # one dot: at most 9 x 10 px, area <= 65; two dots side by side at one height: 15-20 x <= 10, area 85-130
            cs = markers(found, single=(9, 10, 65), pair=(15, 20, 85, 130))
            line, half_bar, cap_w = black_line, 35, (44, 52)
        mean_y = bar_top(line, xc, half_bar, y1 - 4, y0 + 2)
        cap_y = upper_cap(line, xc, cap_w, y0 + 2, int(mean_y) + 1)
        g = {"points": [], "countable": cs is not None, "bar": bar(fig, scale, cal, unc, mean_y, cap_y)}
        if cs is not None:
            g["points"] = to_points(fig, scale, cal, unc, cs)
        cache[(panel, series, cond)] = g
    return {"groups": {label: cache[key] for label, key in LABELS.items()}}
