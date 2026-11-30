"""Fig. 3e, left plot (p. 5, raster): m.3243A>G heteroplasmy (%) of P1-3243[40] 'Survival' neurons (blue filled
circles) and 'Dead' neurospheres (blue crosses). A group's points are returned only when every one of its markers
stands alone; touching markers make the group not countable (02-audit, Reading figures). No means or error bars are
drawn. The two thin horizontal lines across the plot are not group values and are not read."""
from __future__ import annotations

from _util import axis_line, calibration, dark_mask, interval, major_ticks, markers

BLUE = (55, 72, 158)
TOL = 50
ONE_MARKER = (200, 400)  # px at 300 dpi: one cross is about 280 px, one filled circle about 350 px
GROUPS = {"P1-3243[40] Survival": (75, 150), "P1-3243[40] Dead": (150, 260)}  # x spans (px) of the two columns
Y_LABELS = [100, 80, 60, 40, 20, 0]


def read(fig):
    img, scale = fig.render(300)
    dm = dark_mask(img, 110)
    y_line = axis_line(dm, "y", 40, 100, 300)
    x_line = axis_line(dm, "x", 400, 460, 180)
    ycal = calibration(fig, major_ticks(dm, "y", y_line, (30, int(x_line) + 6), 8), Y_LABELS, "y", scale)
    out = {}
    for group, xspan in GROUPS.items():
        inside = [m for m in markers(img, BLUE, TOL, (20, 100_000), xspan) if m["y"] < x_line - 5]
        alone = bool(inside) and all(ONE_MARKER[0] <= m["area"] <= ONE_MARKER[1] for m in inside)
        pts = []
        if alone:
            for m in sorted(inside, key=lambda m: m["y"]):
                px, py = fig.to_page(m["x"], m["y"], scale)
                v, lo, hi = interval(ycal, py, scale)
                pts.append({"value": v, "lo": lo, "hi": hi, "at": [px, py]})
        out[group] = {"points": pts, "countable": alone}
    return {"groups": out}
