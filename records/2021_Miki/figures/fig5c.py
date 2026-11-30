"""Fig. 5c (bottom) of 2021_Miki: cTnI/ssTnI relative ratio (vs DMSO), bars (mean ± SEM) with open circles for
T112, T623 and Combo; n = 3 independent experiments per group.

Vector panel. The y axis is the long vertical line at the left; its tick marks are short horizontal lines (≈0.7 pt)
starting at the axis, matched to the nearest tick label (0–5). Bars are three filled rectangles, ordered T112, T623,
Combo from left to right as the x labels are. Points are open circles (stroked paths of four curves, ≈1.9 pt) whose
centre lies within a bar's x span (± 2 pt). The error bar is the one vertical line within a bar's x span (other than
the axis); its top is the upper end of the SEM bar, confirmed by a horizontal cap line at that height.

DMSO has no bar or points: every ratio is taken against DMSO of the same experiment, so DMSO is not plotted and is
not returned. The plotted values match the natural log of the ratio in the released workbook (sheet 'Figure 5c',
row 'Ln'), not the ratio itself, though the axis reads "relative ratio"; values are returned in axis units as drawn.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

ORDER = ["T112", "T623", "Combo"]
ITEMS = {"T112": "t112", "T623": "t623", "Combo": "combo"}


def _kinds(d):
    return [i[0] for i in d["items"]]


def _calibration(fig, lines):
    verticals = [d["rect"] for d in lines if d["rect"].width < 0.01]
    axis = min((r for r in verticals if r.height > 40), key=lambda r: r.x0)
    ticks = [r.y0 for d in lines for r in [d["rect"]]
             if r.height < 0.01 and 0.5 < r.width < 1.2 and abs(r.x0 - axis.x0) < 0.3]
    labels = fig.tick_marks("y", near=axis.x0 - 4, tol=6)
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda t: abs(t[0] - ty))
        if abs(y - ty) < 2.0:
            marks.append((ty, v))
    if len(marks) != 6:
        raise ValueError(f"expected 6 matched ticks, got {marks}")
    return calibrate(marks), axis.x0


def read(fig):
    drawings = fig.drawings()
    lines = [d for d in drawings if d.get("fill") is None and _kinds(d) == ["l"]]
    cal, axis_x = _calibration(fig, lines)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    bars = sorted((d["rect"].x0, d["rect"].x1, d["rect"].y0)
                  for d in drawings if d.get("fill") is not None and _kinds(d) == ["re"]
                  and d["rect"].width > 5 and d["rect"].height > 1)
    if len(bars) != 3:
        raise ValueError(f"expected 3 bars, got {len(bars)}")

    circles = []
    for d in drawings:
        r = d["rect"]
        if d.get("fill") is None and _kinds(d) == ["c"] * 4 and 1.5 < r.width < 3.5 and 1.5 < r.height < 3.5:
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    stems = [d["rect"] for d in lines if d["rect"].width < 0.01 and d["rect"].height < 30
             and abs(d["rect"].x0 - axis_x) > 1]
    caps = [d["rect"] for d in lines if d["rect"].height < 0.01 and 5 < d["rect"].width < 12]

    out = {}
    used = 0
    for (bx0, bx1, top), name in zip(bars, ORDER):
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
        out[f"{ITEMS[name]}: {name}"] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in pts],
            "countable": True,
            "bar": {"mean": [mean_v, min(lo, mean_v), max(hi, mean_v)],
                    "error": [e_v, min(e_lo, e_v), max(e_hi, e_v)]},
        }
    if used != len(circles):
        raise ValueError(f"{len(circles) - used} circles lie outside every bar")
    return {"groups": out}
