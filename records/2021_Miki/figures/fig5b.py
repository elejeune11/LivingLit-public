"""Fig. 5b of 2021_Miki: basal respiration, maximal respiration and ATP production (OCR, pmol/min/10μg protein),
bars (mean ± SEM) with open circles; DMSO n = 4, T623, T112, Combo n = 5 each.

Vector panel (the page also holds a raster image, which is blank here). The y axis is the long vertical line at the
left; its tick marks are short horizontal lines (≈0.8 pt) starting at the axis, matched to the nearest tick label.
Bars are filled rectangles: 12 in three sections of four (basal, maximal, ATP; split at the two largest x gaps),
ordered DMSO, T623, T112, Combo as in the legend (the order is checked against the bar fill colours, which repeat).
Points are open circles (stroked paths of four curves, ≈2.1 pt) whose centre lies within a bar's x span (± 2 pt).
The error bar is the one vertical line within a bar's x span (other than the axis); its top is the upper end of
the SEM bar, confirmed by a horizontal cap line at that height.

Each item compares one treated group with DMSO, so DMSO of a section is returned once per item.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

ORDER = ["DMSO", "T623", "T112", "Combo"]
SECTIONS = ["basal", "max", "atp"]
TREATED = ["T623", "T112", "Combo"]


def _kinds(d):
    return [i[0] for i in d["items"]]


def _calibration(fig, lines):
    verticals = [d["rect"] for d in lines if d["rect"].width < 0.01]
    axis = min((r for r in verticals if r.height > 40), key=lambda r: r.x0)
    ticks = [r.y0 for d in lines for r in [d["rect"]]
             if r.height < 0.01 and 0.5 < r.width < 1.2 and abs(r.x0 - axis.x0) < 0.3]
    labels = fig.tick_marks("y", near=axis.x0 - 6, tol=6)
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda t: abs(t[0] - ty))
        if abs(y - ty) < 2.0:
            marks.append((ty, v))
    if len(marks) < 5:
        raise ValueError(f"expected 6 matched ticks, got {marks}")
    return calibrate(marks), axis.x0


def read(fig):
    drawings = fig.drawings()
    lines = [d for d in drawings if d.get("fill") is None and _kinds(d) == ["l"]]
    cal, axis_x = _calibration(fig, lines)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    bars = sorted({(round(d["rect"].x0, 3), round(d["rect"].x1, 3), round(d["rect"].y0, 3),
                    tuple(round(c, 2) for c in d["fill"]))
                   for d in drawings if d.get("fill") is not None and _kinds(d) == ["re"]
                   and d["rect"].width > 5 and d["rect"].height > 1})
    if len(bars) != 12:
        raise ValueError(f"expected 12 bars, got {len(bars)}")
    gaps = sorted(range(11), key=lambda i: bars[i + 1][0] - bars[i][1])[-2:]
    if sorted(gaps) != [3, 7]:
        raise ValueError(f"sections not of four bars: gaps after {gaps}")
    fills = [b[3] for b in bars]
    if not all(fills[i] == fills[i % 4] for i in range(12)):
        raise ValueError("bar colours do not repeat in the same order across sections")

    circles = []
    for d in drawings:
        r = d["rect"]
        if d.get("fill") is None and _kinds(d) == ["c"] * 4 and 1.5 < r.width < 3.5 and 1.5 < r.height < 3.5:
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    stems = [d["rect"] for d in lines if d["rect"].width < 0.01 and d["rect"].height < 20
             and abs(d["rect"].x0 - axis_x) > 1]
    caps = [d["rect"] for d in lines if d["rect"].height < 0.01 and 3 < d["rect"].width < 6]

    by_bar = {}
    for i, (bx0, bx1, top, _fill) in enumerate(bars):
        sec, name = SECTIONS[i // 4], ORDER[i % 4]
        pts = sorted([c for c in circles if bx0 - 2 <= c[0] <= bx1 + 2], key=lambda c: c[0])
        err = [r for r in stems if bx0 < r.x0 < bx1]
        if len(err) != 1:
            raise ValueError(f"{sec} {name}: expected one error bar, got {err}")
        et = err[0].y0
        if not any(abs(c.y0 - et) < 0.05 and c.x0 < err[0].x0 < c.x1 for c in caps):
            raise ValueError(f"{sec} {name}: no cap at the top of the error bar")
        mean_v = cal.value(top)
        lo, hi = cal.interval(top, unc)
        e_v = cal.value(et)
        e_lo, e_hi = cal.interval(et, unc)
        by_bar[(sec, name)] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in pts],
            "countable": True,
            "bar": {"mean": [mean_v, min(lo, mean_v), max(hi, mean_v)],
                    "error": [e_v, min(e_lo, e_v), max(e_hi, e_v)]},
        }

    out = {}
    for sec in SECTIONS:
        for t in TREATED:
            out[f"{sec}_{t.lower()}: {t}"] = by_bar[(sec, t)]
            out[f"{sec}_{t.lower()}: DMSO"] = by_bar[(sec, "DMSO")]
    return {"groups": out}
