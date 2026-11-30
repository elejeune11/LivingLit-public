"""Fig. 5g of 2021_Miki: contraction velocity (μm/sec), relaxation velocity (μm/sec) and maximum conduction velocity
(m/sec) of hiPSC-CMs treated with DMSO, T112, T623 or Combo; bars (mean ± SEM) with open circles. The legend gives
DMSO n = 6, T112 n = 7, T623 n = 5, Combo n = 9 for the two top panels and n = 3 independent experiments for the
conduction panel.

Vector panel of three stacked sub-panels, each with its own y axis (a long vertical line at the left, starting at 0).
Sub-panels are told apart by their axes; each one's measure is taken from the y-axis title words left of its axis
("Contraction", "Relaxation", "Conduction"). Tick marks are short horizontal lines (≈0.7 pt) starting at the axis,
matched to the nearest numeric tick label within the axis' y span. Bars are four filled rectangles whose bottom sits on
the zero line; each bar's name is taken from the x label centred under it. Points are open circles (stroked paths of
four curves, ≈1.9 pt) whose centre lies within a bar's x span (± 2 pt). The error bar is the one black vertical line
within a bar's x span (bar outlines are three-segment paths and are excluded); its top end (capped by a short black
horizontal line) is the upper end returned. The thin brown lines above the bars are p-value brackets and are not used.

Each record item compares one treatment with DMSO; each item's two groups are returned under their own label, so the
DMSO bar and points of a sub-panel appear once per item that involves it.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

NAMES = ["DMSO", "T112", "T623", "Combo"]
MEASURES = {"Contraction": "contr", "Relaxation": "relax", "Conduction": "cond"}
TREATED = {"t112": "T112", "t623": "T623", "combo": "Combo"}
BLACK = (0.0, 0.0, 0.0)


def _kinds(d):
    return [i[0] for i in d["items"]]


def _calibration(fig, lines, axis):
    ticks = [d["rect"].y0 for d in lines
             if d["rect"].height < 0.01 and 0.5 < d["rect"].width < 1.2 and abs(d["rect"].x0 - axis.x0) < 0.3
             and axis.y0 - 0.3 <= d["rect"].y0 <= axis.y1 + 0.3]
    labels = [t for t in fig.tick_marks("y", near=axis.x0 - 5, tol=5) if axis.y0 - 3 <= t[0] <= axis.y1 + 3]
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda t: abs(t[0] - ty))
        if abs(y - ty) < 2.0:
            marks.append((ty, v))
    if len(marks) != len(ticks) or len(marks) < 5:
        raise ValueError(f"axis at y {axis.y0:.1f}: ticks {ticks}, matched {marks}")
    return calibrate(marks)


def _measure(fig, axis):
    found = [MEASURES[w[4]] for w in fig.words()
             if w[4] in MEASURES and w[2] < axis.x0 and axis.y0 - 10 <= (w[1] + w[3]) / 2 <= axis.y1 + 10]
    if len(found) != 1:
        raise ValueError(f"axis at y {axis.y0:.1f}: titles {found}")
    return found[0]


def _panel(fig, drawings, lines, axis):
    cal = _calibration(fig, lines, axis)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    bars = sorted((d["rect"].x0, d["rect"].x1, d["rect"].y0, d["rect"].y1)
                  for d in drawings if d.get("fill") is not None and _kinds(d) == ["re"]
                  and d["rect"].width > 5 and axis.y0 - 1 < d["rect"].y0 and abs(d["rect"].y1 - axis.y1) < 0.3)
    if len(bars) != 4:
        raise ValueError(f"axis at y {axis.y0:.1f}: expected 4 bars, got {len(bars)}")
    words = [w for w in fig.words() if w[4] in NAMES and axis.y1 < w[1] < axis.y1 + 8]
    circles = []
    for d in drawings:
        r = d["rect"]
        if (d.get("fill") is None and _kinds(d) == ["c"] * 4 and 1.5 < r.width < 3.5 and 1.5 < r.height < 3.5
                and axis.y0 - 3 < (r.y0 + r.y1) / 2 < axis.y1 + 1):
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    stems = [d["rect"] for d in lines if d["rect"].width < 0.01 and d["rect"].height < 30
             and abs(d["rect"].x0 - axis.x0) > 1 and d.get("color") == BLACK
             and axis.y0 - 3 < d["rect"].y0 < axis.y1]
    caps = [d["rect"] for d in lines if d["rect"].height < 0.01 and 4 < d["rect"].width < 9 and d.get("color") == BLACK]

    per, used = {}, 0
    for bx0, bx1, top, _bottom in bars:
        under = [w[4] for w in words if bx0 - 2 <= (w[0] + w[2]) / 2 <= bx1 + 2]
        if len(under) != 1:
            raise ValueError(f"bar at x {bx0:.1f}: labels {under}")
        name = under[0]
        pts = sorted([c for c in circles if bx0 - 2 <= c[0] <= bx1 + 2], key=lambda c: c[1])
        used += len(pts)
        err = [r for r in stems if bx0 < r.x0 < bx1]
        if len(err) != 1:
            raise ValueError(f"{name}: expected one error bar, got {err}")
        et = err[0].y0
        if not any(abs(c.y0 - et) < 0.05 and c.x0 < err[0].x0 < c.x1 for c in caps):
            raise ValueError(f"{name}: no cap at the top of the error bar")
        mean_v = cal.value(top)
        lo, hi = cal.interval(top, unc)
        e_v = cal.value(et)
        e_lo, e_hi = cal.interval(et, unc)
        per[name] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in pts],
            "countable": True,
            "bar": {"mean": [mean_v, min(lo, mean_v), max(hi, mean_v)],
                    "error": [e_v, min(e_lo, e_v), max(e_hi, e_v)]},
        }
    if sorted(per) != sorted(NAMES):
        raise ValueError(f"bar labels {sorted(per)}")
    if used != len(circles):
        raise ValueError(f"{len(circles) - used} circles lie outside every bar")
    return per


def read(fig):
    drawings = fig.drawings()
    lines = [d for d in drawings if d.get("fill") is None and _kinds(d) == ["l"]]
    axes = sorted((d["rect"] for d in lines if d["rect"].width < 0.01 and d["rect"].height > 40
                   and d.get("color") == BLACK), key=lambda r: r.y0)
    if len(axes) != 3:
        raise ValueError(f"expected 3 y axes, got {len(axes)}")
    out = {}
    for axis in axes:
        measure = _measure(fig, axis)
        per = _panel(fig, drawings, lines, axis)
        for key, name in TREATED.items():
            for g in (name, "DMSO"):
                out[f"{measure}_{key}: {g}"] = per[g]
    return {"groups": out}
