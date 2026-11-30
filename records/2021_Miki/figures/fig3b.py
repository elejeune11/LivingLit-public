"""Fig. 3b of 2021_Miki: mCherry+ cells (%), day-16 cells, bars (mean ± SEM) with open circles (n = 3).

Vector panel. The y axis is calibrated from its tick lines (x ≈ 387.3–388.2) matched to the tick labels beside
them. Bars are filled rectangles; each bar's group is the rotated x label whose right edge is nearest the bar's
right edge. Points are open circles (stroked paths of four curves, ≈2.4 pt) within a bar's x span; the error bar is
the vertical line within the bar's span whose top is the upper end of the SEM bar.

Only the groups figures-needed listed are returned: NT and PC, and DMSO once for each of their two comparisons
(the same DMSO points, linked to F3b_nt and to F3b_pc).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

AXIS_X = 387.34
LABELS = ["NT", "DMSO", "PC", "T623", "T112", "Combo"]
WANTED = {"nt: NT": "NT", "nt: DMSO": "DMSO", "pc: PC": "PC", "pc: DMSO": "DMSO"}


def _y_calibration(fig):
    ticks = []
    for d in fig.drawings():
        r = d["rect"]
        if d.get("fill") is None and abs(r.y1 - r.y0) < 0.01 and abs(r.x0 - AXIS_X) < 0.05 and 0.5 < r.x1 - r.x0 < 1.5:
            ticks.append(r.y0)
    labels = [(y, v) for y, v in fig.tick_marks("y", near=382.5, tol=5)]
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda m: abs(m[0] - ty))
        if abs(y - ty) < 2.0:
            marks.append((ty, v))
    if len(marks) < 5:
        raise ValueError(f"expected 6 matched ticks, got {marks}")
    return calibrate(marks)


def read(fig):
    cal = _y_calibration(fig)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    bars = sorted({(round(d["rect"].x0, 2), round(d["rect"].x1, 2), round(d["rect"].y0, 3))
                   for d in fig.drawings() if d.get("fill") is not None and d["items"][0][0] == "re"
                   and d["rect"].width > 5 and d["rect"].height > 1})
    words = {w[4]: w for w in fig.words() if w[4] in LABELS and w[1] > 137}
    name_of = {}
    for x0, x1, top in bars:
        lab = min(LABELS, key=lambda t: abs(words[t][2] - x1))
        name_of[lab] = (x0, x1, top)
    circles, verticals = [], []
    for d in fig.drawings():
        r = d["rect"]
        kinds = [i[0] for i in d["items"]]
        if d.get("fill") is None and kinds == ["c"] * 4 and 1.5 < r.width < 3.5 and 1.5 < r.height < 3.5:
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
        elif d.get("fill") is None and kinds == ["l"] and abs(r.x1 - r.x0) < 0.01 and r.y1 - r.y0 > 0.3 \
                and abs(r.x0 - AXIS_X) > 1:
            verticals.append((r.x0, r.y0, r.y1))
    out = {}
    for label, bar_name in WANTED.items():
        x0, x1, top = name_of[bar_name]
        pts = sorted([c for c in circles if x0 - 1.5 <= c[0] <= x1 + 1.5], key=lambda c: c[0])
        err = [v for v in verticals if x0 < v[0] < x1]
        if len(err) != 1:
            raise ValueError(f"{bar_name}: expected one error bar, got {err}")
        mean_v, mean_lo, mean_hi = point(cal, top, unc, (0, 0))["value"], *cal.interval(top, unc)
        err_top = err[0][1]
        e_v = cal.value(err_top)
        e_lo, e_hi = cal.interval(err_top, unc)
        out[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in pts],
            "countable": True,
            "bar": {"mean": [mean_v, min(mean_lo, mean_v), max(mean_hi, mean_v)],
                    "error": [e_v, min(e_lo, e_v), max(e_hi, e_v)]},
        }
    return out and {"groups": out}
