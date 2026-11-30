"""Fig. 3f (p. 5, raster): basal respiration OCR and ATP production OCR of 'survival' neurons against m.3243A>G
heteroplasmy (%). Blue = P1-3243[40], red = P1-3243[90] (the colours of Fig. 3d-e). A group's points are returned only
when every one of its markers stands alone; touching markers make the group not countable (02-audit, Reading figures)."""
from __future__ import annotations

from _util import axis_line, calibration, dark_mask, interval, major_ticks, markers

COLOURS = {"P1-3243[40]": (55, 72, 158), "P1-3243[90]": (236, 44, 47)}
TOL = 50  # tighter than the grey of the N.S. brackets
ONE_MARKER = (150, 320)  # px at 300 dpi; a single filled circle is about 250 px, two touching circles over 450 px
# the two plots of the panel, split at the gap between them (px at 300 dpi in this crop)
PLOTS = {"basal": {"xspan": (0, 560), "y_labels": [8, 6, 4, 2, 0]},
         "ATP": {"xspan": (560, 1025), "y_labels": [4, 3, 2, 1, 0]}}
X_LABELS = [0, 20, 40, 60, 80, 100]


def read(fig):
    img, scale = fig.render(300)
    dm = dark_mask(img, 110)
    out = {}
    x_line = axis_line(dm, "x", 380, img.shape[0], 300)
    for plot, spec in PLOTS.items():
        a, b = spec["xspan"]
        y_line = axis_line(dm, "y", a, b, 300)
        ycal = calibration(fig, major_ticks(dm, "y", y_line, (30, int(x_line) + 6), 8), spec["y_labels"], "y", scale)
        xcal = calibration(fig, major_ticks(dm, "x", x_line, (int(y_line) - 6, b), 8), X_LABELS, "x", scale)
        for group, rgb in COLOURS.items():
            inside = [m for m in markers(img, rgb, TOL, (100, 10_000), (y_line + 5, b)) if m["y"] < x_line - 5]
            alone = all(ONE_MARKER[0] <= m["area"] <= ONE_MARKER[1] for m in inside)
            pts = []
            if alone:
                for m in inside:
                    px, py = fig.to_page(m["x"], m["y"], scale)
                    v, lo, hi = interval(ycal, py, scale)
                    xv = interval(xcal, px, scale)[0]
                    pts.append({"value": v, "lo": lo, "hi": hi, "at": [px, py], "x": float(f"{xv:.4g}")})
            out[f"{plot} {group}"] = {"points": pts, "countable": alone}
    return {"groups": out}
