"""Fig. 6b of 2021_Miki: TNNI3mCherry+ cells (%) in day-16 ERRγKO hiPSC-CMs, bars (mean ± SEM) with open circles (n = 4).

Vector panel. The y axis is calibrated from its tick lines (x = 356.3–357.66) matched to the tick labels 0–60 beside
them. Bars are filled rectangles; each bar's group is the x label (NT, DMSO, T112, T623) whose centre lies within the
bar's x span. Points are open circles (stroked paths of four curves, ≈3.6 pt) whose centres lie within a bar's x span;
the error bar is the vertical line within the bar's span (the y axis excluded), its top being the upper end of the SEM bar.

Only the groups figures-needed listed are returned: NT and T623, and DMSO once for each of the three comparisons
(the same DMSO points, linked to F6b_nt, F6b_t112 and F6b_t623). T112's mean and SEM are printed in the text.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

LABELS = ["NT", "DMSO", "T112", "T623"]
WANTED = {"nt: NT": "NT", "nt: DMSO": "DMSO", "t112: DMSO": "DMSO", "t623: T623": "T623", "t623: DMSO": "DMSO"}


def _axis_x(fig):
    """x of the y axis: the longest vertical line in the crop."""
    v = [d["rect"] for d in fig.drawings() if d.get("fill") is None and [i[0] for i in d["items"]] == ["l"]
         and abs(d["rect"].x1 - d["rect"].x0) < 0.01]
    return max(v, key=lambda r: r.height).x0


def _y_calibration(fig, axis_x):
    ticks = []
    for d in fig.drawings():
        r = d["rect"]
        if d.get("fill") is None and abs(r.y1 - r.y0) < 0.01 and abs(r.x0 - axis_x) < 0.05 and 0.5 < r.x1 - r.x0 < 2.0:
            ticks.append(r.y0)
    labels = fig.tick_marks("y", near=axis_x - 7.5, tol=5)
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda m: abs(m[0] - ty))
        if abs(y - ty) < 2.5:
            marks.append((ty, v))
    if len(marks) != 7:
        raise ValueError(f"expected 7 matched ticks (0–60), got {marks}")
    return calibrate(marks)


def read(fig):
    axis_x = _axis_x(fig)
    cal = _y_calibration(fig, axis_x)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    bars = sorted({(round(d["rect"].x0, 2), round(d["rect"].x1, 2), round(d["rect"].y0, 3))
                   for d in fig.drawings() if d.get("fill") is not None and d["items"][0][0] == "re"
                   and d["rect"].width > 5 and d["rect"].height > 1})
    words = [w for w in fig.words() if w[4] in LABELS]
    name_of = {}
    for x0, x1, top in bars:
        hits = [w[4] for w in words if x0 <= (w[0] + w[2]) / 2 <= x1]
        if len(hits) != 1:
            raise ValueError(f"bar {x0}-{x1}: expected one x label, got {hits}")
        name_of[hits[0]] = (x0, x1, top)
    circles, verticals = [], []
    for d in fig.drawings():
        r = d["rect"]
        kinds = [i[0] for i in d["items"]]
        if d.get("fill") is None and kinds == ["c"] * 4 and 2.5 < r.width < 4.5 and 2.5 < r.height < 4.5:
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
        elif d.get("fill") is None and kinds == ["l"] and abs(r.x1 - r.x0) < 0.01 and r.y1 - r.y0 > 0.3 \
                and abs(r.x0 - axis_x) > 1:
            verticals.append((r.x0, r.y0, r.y1))
    out = {}
    for label, bar_name in WANTED.items():
        x0, x1, top = name_of[bar_name]
        pts = sorted([c for c in circles if x0 - 1.0 <= c[0] <= x1 + 1.0], key=lambda c: c[0])
        err = [v for v in verticals if x0 < v[0] < x1]
        if len(err) != 1:
            raise ValueError(f"{bar_name}: expected one error bar, got {err}")
        mean_v = cal.value(top)
        mean_lo, mean_hi = cal.interval(top, unc)
        err_top = err[0][1]
        e_v = cal.value(err_top)
        e_lo, e_hi = cal.interval(err_top, unc)
        out[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in pts],
            "countable": True,
            "bar": {"mean": [mean_v, min(mean_lo, mean_v), max(mean_hi, mean_v)],
                    "error": [e_v, min(e_lo, e_v), max(e_hi, e_v)]},
        }
    return {"groups": out}
