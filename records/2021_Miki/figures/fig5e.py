"""Fig. 5e of 2021_Miki: roundness (A.U) of hiPSC-CMs treated with DMSO, T112, T623 or Combo; bars (mean ± SEM) with
open circles, n = 3 independent experiments per group.

Vector panel. The y axis (0.45–0.52, not starting at zero) is the long vertical line at the left; its tick marks are
short horizontal lines (≈0.7 pt) starting at the axis, matched to the nearest tick label. Bars are four filled
rectangles whose bottom sits on the 0.45 tick; each bar's order is taken from the x label centred under it. Points are
open circles (stroked paths of four curves, ≈1.8 pt) whose centre lies within a bar's x span. The error bar is the one
black vertical line within a bar's x span (bar outlines are three-segment paths and are excluded); it runs from the lower
to the upper end of the SEM bar, each end capped by a short horizontal line, and its top is the upper end returned.
The thin brown horizontal lines above the bars are the p-value brackets and are not used.

The record has six pairwise items (each pair of groups); each item's two groups are returned under their own label,
so every group's bar and points appear once per item that involves it.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

NAMES = ["DMSO", "T112", "T623", "Combo"]
# item suffix -> the two groups it compares (record order)
ITEMS = {
    "t112_dmso": ["T112", "DMSO"],
    "t623_dmso": ["T623", "DMSO"],
    "combo_dmso": ["Combo", "DMSO"],
    "t623_t112": ["T623", "T112"],
    "combo_t112": ["Combo", "T112"],
    "combo_t623": ["Combo", "T623"],
}


def _kinds(d):
    return [i[0] for i in d["items"]]


def _calibration(fig, lines):
    verticals = [d["rect"] for d in lines if d["rect"].width < 0.01]
    axis = min((r for r in verticals if r.height > 40), key=lambda r: r.x0)
    ticks = [d["rect"].y0 for d in lines
             if d["rect"].height < 0.01 and 0.5 < d["rect"].width < 1.2 and abs(d["rect"].x0 - axis.x0) < 0.3]
    labels = fig.tick_marks("y", near=axis.x0 - 7, tol=6)
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda t: abs(t[0] - ty))
        if abs(y - ty) < 2.0:
            marks.append((ty, v))
    if len(marks) != 8:
        raise ValueError(f"expected 8 matched ticks, got {marks}")
    return calibrate(marks), axis


def read(fig):
    drawings = fig.drawings()
    lines = [d for d in drawings if d.get("fill") is None and _kinds(d) == ["l"]]
    cal, axis = _calibration(fig, lines)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    bars = sorted((d["rect"].x0, d["rect"].x1, d["rect"].y0, d["rect"].y1)
                  for d in drawings if d.get("fill") is not None and _kinds(d) == ["re"]
                  and d["rect"].width > 5 and d["rect"].height > 1)
    if len(bars) != 4:
        raise ValueError(f"expected 4 bars, got {len(bars)}")

    # name each bar from the x label centred under it
    words = [w for w in fig.words() if w[4] in NAMES and w[1] > axis.y1]
    named = []
    for bx0, bx1, top, bottom in bars:
        under = [w[4] for w in words if bx0 - 2 <= (w[0] + w[2]) / 2 <= bx1 + 2]
        if len(under) != 1:
            raise ValueError(f"bar at x {bx0:.1f}: labels {under}")
        named.append((under[0], bx0, bx1, top))
    if sorted(n for n, *_ in named) != sorted(NAMES):
        raise ValueError(f"bar labels {named}")

    circles = []
    for d in drawings:
        r = d["rect"]
        if d.get("fill") is None and _kinds(d) == ["c"] * 4 and 1.5 < r.width < 3.5 and 1.5 < r.height < 3.5:
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    stems = [d for d in lines if d["rect"].width < 0.01 and d["rect"].height < 30
             and abs(d["rect"].x0 - axis.x0) > 1 and d.get("color") == (0.0, 0.0, 0.0)]
    caps = [d["rect"] for d in lines if d["rect"].height < 0.01 and 4 < d["rect"].width < 9
            and d.get("color") == (0.0, 0.0, 0.0)]

    per = {}
    used = 0
    for name, bx0, bx1, top in named:
        pts = sorted([c for c in circles if bx0 - 2 <= c[0] <= bx1 + 2], key=lambda c: c[1])
        used += len(pts)
        err = [d["rect"] for d in stems if bx0 < d["rect"].x0 < bx1]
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
    if used != len(circles):
        raise ValueError(f"{len(circles) - used} circles lie outside every bar")

    out = {}
    for item, names in ITEMS.items():
        for name in names:
            out[f"{item}: {name}"] = per[name]
    return {"groups": out}
