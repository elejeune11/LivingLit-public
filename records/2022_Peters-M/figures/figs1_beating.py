"""Supplementary Fig. 1 (p. 1 of szac061_suppl_supplementary_material.pdf): beating rate (Beats/minute) of RPMI-L
and MM iPSC-CMs after 24 h in 21% O2 or 1% O2.

Vector scatter. Each marker is a separate filled vector circle (about 4 pt across): red fill = "21% O2 24h", black
fill = "1% O2 24h" (legend swatches at x > 220, outside the crop). Two categories on the x axis, each with a tick
mark: RPMI-L (left) and MM (right); within a category the 21% markers lie left of the tick and the 1% markers right
of it. Each group has a horizontal mean line (stroke 1.44 pt) and a three-segment SEM bar (cap, stem, cap) centred
on it. Only the MM groups are read (the groups figures-needed lists for this unit).

Axis: the y tick marks (short horizontal strokes left of the y axis) are paired with the nearest numeric label.
"""
from __future__ import annotations

from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

RED = (0.988, 0.145, 0.039)    # marker fill, 21% O2 24h
BLACK = (0.0, 0.004, 0.039)    # marker fill, 1% O2 24h
CATEGORY = "MM"                # x tick label of the category read
GROUPS = {"MM 21% O2 24h": (RED, -1), "MM 1% O2 24h": (BLACK, +1)}   # (fill, side of category tick)


def _close(a, b, tol=0.08):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) <= tol


def read(fig):
    draws = fig.drawings()
    words = fig.words()

    # y axis: vertical axis line, ticks are short horizontal strokes ending at it
    axis = [d for d in draws if d["rect"].width < 0.01 and d["rect"].height > 50][0]
    ax_x = axis["rect"].x0
    ticks = [d["rect"].y0 for d in draws
             if d["rect"].height < 0.01 and d["rect"].width < 6 and abs(d["rect"].x1 - ax_x) < 0.1]
    labels = [((y0 + y1) / 2, float(t)) for x0, y0, x1, y1, t in words if x1 < ax_x and t.isdigit()]
    marks = [(ty, min(labels, key=lambda l: abs(l[0] - ty))[1]) for ty in ticks]
    cal = calibrate(marks)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)

    # x axis: horizontal axis line, category ticks hang below it
    base = max(ticks)
    cat_ticks = sorted(d["rect"].x0 for d in draws
                       if d["rect"].width < 0.01 and d["rect"].height < 6 and abs(d["rect"].y0 - base) < 0.1)
    cats = sorted([((x0 + x1) / 2, t) for x0, y0, x1, y1, t in words if y0 > base and not t.isdigit()])
    tick_x = cat_ticks[[t for _, t in cats].index(CATEGORY)]
    half = (cat_ticks[1] - cat_ticks[0]) / 2

    means = [d for d in draws if d["rect"].height < 0.01 and d["rect"].width > 10 and (d.get("width") or 0) > 1.2]
    sems = [d for d in draws if len(d["items"]) == 3 and d.get("fill") is None and d["rect"].width < 10]

    out = {}
    for label, (fill, side) in GROUPS.items():
        pts = sorted(fig.markers(fill=fill))
        pts = [(x, y) for x, y in pts if 0 < side * (x - tick_x) < half]
        mean = [m for m in means if 0 < side * ((m["rect"].x0 + m["rect"].x1) / 2 - tick_x) < half]
        if len(mean) != 1:
            raise ValueError(f"{label}: expected one mean line, found {len(mean)}")
        mx = (mean[0]["rect"].x0 + mean[0]["rect"].x1) / 2
        my = mean[0]["rect"].y0
        sem = [s for s in sems if abs((s["rect"].x0 + s["rect"].x1) / 2 - mx) < 0.5]
        if len(sem) != 1:
            raise ValueError(f"{label}: expected one SEM bar, found {len(sem)}")
        top = sem[0]["rect"].y0
        m, e = point(cal, my, unc, (mx, my)), point(cal, top, unc, (mx, top))
        out[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in sorted(pts, key=lambda p: (p[1], p[0]))],
            "countable": True,
            "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]},
        }
    return {"groups": out}
