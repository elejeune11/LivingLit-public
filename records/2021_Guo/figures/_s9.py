"""Shared reading of Fig. S9A-D's raster scatter-bar panels (SI p. 13); S9A.py ... S9D.py give each panel's settings.

The figure is one image embedded at 300 dpi in nine horizontal strips, rendered at its native resolution. It is drawn
like Fig. 5C-J (main text), so the method is _f5's (masks, side_lines, bar_top, upper_cap): open black bars with one
marker per tissue drawn over them and SD error bars (legend) drawn over the markers. A and C (Ca2+ tau30 and tau50,
spontaneous beating, day 9 then day 16) have red discs (5 kPa), blue squares (15 kPa) and green triangles (30 kPa)
with black error bars; B and D (day 16, 1.5 Hz pacing) have blue discs with red error bars. The y axis is calibrated
from its drawn tick marks (labels are part of the image).

Differences from _f5: marker sizes are this figure's (SIZES, from the core areas of isolated markers), and a group
whose upper error cap is hidden under markers gives its bar mean without an error (the error is not needed for any
check). Countability is _f5's rule: no two fitted centres closer than size - 1, no cluster of feasible centres wider
than MAX_EXTENT, every core marker pixel explained by a fitted marker; otherwise the group gives its bar only.
The same readings are returned once per evidence item that uses the group (labels "<item>: <group label>").
"""
import numpy as np

from _f5 import CORE_MARGIN, MAX_EXTENT, MIN_FILL, bar_top, masks, side_lines, upper_cap
from _util import fit_markers, ink, neutral_ink, unexplained, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
# px at 300 dpi, sqrt(4 A / pi) for discs and sqrt(A) for squares from the core areas A of isolated markers
# (red discs 68-69 px, blue squares 87-97 px, blue discs in B and D 118-121 px); triangles as _f5
SPONT = [  # Fig. S9A and C, left to right
    ("s5d9", "5 kPa, day 9", "red", "disc", 9.4),
    ("s15d9", "15 kPa, day 9", "blue", "square", 9.5),
    ("s30d9", "30 kPa, day 9", "green", "triangle", 9.0),
    ("s5d16", "5 kPa, day 16", "red", "disc", 9.4),
    ("s15d16", "15 kPa, day 16", "blue", "square", 9.5),
    ("s30d16", "30 kPa, day 16", "green", "triangle", 9.0),
]
PACED = [  # Fig. S9B and D, left to right
    ("p5d16", "5 kPa, day 16, 1.5 Hz pacing", "blue", "disc", 12.3),
    ("p15d16", "15 kPa, day 16, 1.5 Hz pacing", "blue", "disc", 12.3),
    ("p30d16", "30 kPa, day 16, 1.5 Hz pacing", "blue", "disc", 12.3),
]


def read_panel(fig, ticks_values, groups, items, err_colour):
    """ticks_values: y tick values top to bottom; groups: [(group id, label, colour, shape, size)] left to right;
    items: {item id: [group ids]}; err_colour: "black" or "red"."""
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(ticks_values), x_max_frac=0.3)
    cal = calibrate(list(zip(ticks, ticks_values)))
    cal_px = cal.residual / abs(cal.slope)
    zero_y = ticks[-1]
    m, core = masks(img), masks(img, CORE_MARGIN)
    white, line = ~ink(img), neutral_ink(img)
    sides = side_lines(line, axis_x, zero_y)
    if len(sides) != 2 * len(groups):
        raise ValueError(f"expected {2 * len(groups)} bar side lines, found {len(sides)}: {sides}")
    bars = [(sides[2 * i][0], sides[2 * i + 1][1]) for i in range(len(groups))]
    centres = [(a + b) / 2 for a, b in bars]
    half = min(np.diff(centres)) / 2 - 2
    err = line if err_colour == "black" else m["red"]
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px
    per_group = {}
    for (gid, label, colour, shape, size), (lft, rgt), cx in zip(groups, bars, centres):
        top = bar_top(~white, lft, rgt, zero_y)
        try:
            cap_y, cap = upper_cap(err, ~white, cx, top[0])
        except ValueError:
            cap_y, cap = None, None  # cap hidden under markers
        region = (int(cx - half), int(ticks[0]) - 5, int(cx + half), int(round(zero_y)) - 2)
        mine = m[colour]
        found = fit_markers(mine | m["red"] if err_colour == "red" else mine, white, shape, size, region,
                            min_fill=MIN_FILL)
        left = unexplained(core[colour], found, shape, size, region)
        gap = min((np.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(found) for q in found[i + 1:]),
                  default=np.inf)
        countable = bool(found) and left == 0 and gap >= size - 1 and all(ext <= MAX_EXTENT for *_, ext in found)
        pts = []
        extra = size / 6 if shape == "triangle" else 0.0
        if countable:
            for x, y, hy, _ in found:
                u = unc + hy
                v = cal.value(y)
                lo, hi = cal.interval(y, u)
                if extra:  # the data value may sit at the centroid, size/6 below the box centre
                    lo = min(lo, cal.value(y + extra + u))
                    hi = max(hi, cal.value(y + extra + u))
                pts.append({"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": list(fig.to_page(x, y, scale))})
        bar_y = top[0] - 0.5
        mv = cal.value(bar_y)
        mlo, mhi = cal.interval(bar_y, unc)
        bar = {"mean": [mv, min(mlo, mv), max(mhi, mv)]}
        if cap_y is not None:
            ev = cal.value(cap_y)
            elo, ehi = cal.interval(cap_y, unc)
            bar["error"] = [ev, min(elo, ev), max(ehi, ev)]
        per_group[gid] = (label, {"points": pts, "countable": countable, "bar": bar,
                                  "_diag": {"found": len(found), "unexplained": left,
                                            "extents": [round(t[3], 2) for t in found], "bar": (lft, rgt),
                                            "min_gap": round(float(gap), 1), "top_rows": top, "cap_rows": cap}})
    out = {}
    for item, gids in items.items():
        for gid in gids:
            label, g = per_group[gid]
            out[f"{item}: {label}"] = {k: v for k, v in g.items() if k != "_diag"} | {
                "points": [dict(p) for p in g["points"]]}
    return {"groups": out}, per_group


def diagnose(result):
    for gid, (label, g) in result[1].items():
        pts = [p["value"] for p in g["points"]]
        e = g["bar"].get("error", [float("nan")])[0]
        print(gid, "countable" if g["countable"] else "NOT countable", g["_diag"],
              "mean %.4g err %.4g" % (g["bar"]["mean"][0], e),
              "| n=%d pts mean %.4g sd %.4g" % (len(pts), np.mean(pts), np.std(pts, ddof=1)) if len(pts) > 1 else "")
