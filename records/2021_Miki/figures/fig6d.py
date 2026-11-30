"""Fig. 6d of 2021_Miki: basal respiration, maximal respiration and ATP production (OCR, pmol/min/10μg protein) of
ERRγKO hiPSC-CMs treated with DMSO or T112; bars (mean ± SEM) with open circles, n = 5 per group.

Vector panel. Three sections (Basal respiration, Maximal respiration, ATP production) each start at their own vertical
axis line, but only the first carries ticks and labels (0–550); all bars share one baseline and the axis lines share
one height, so the first axis's calibration is used for all three sections. Each tick line (x = 331.6–332.69) is matched
to the tick label beside it. A section is the x range from its axis line to the next; it is named from the heading word
(Basal, Maximal, ATP) whose centre lies in that range. Bars are filled rectangles; a bar's group is the legend entry
(DMSO, T112) whose legend swatch has the nearest fill colour. Points are open circles (stroked paths of four curves,
≈2.9 pt) whose centres lie within a bar's x span; the error bar is the vertical line within the bar's span, its top
being the upper end of the SEM bar.

Fig. 6c (OCR time course) is part of an embedded raster image and plots one connected mean ± SEM trace per group, no
individual samples; it is not read.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

SECTIONS = {"Basal": "basal", "Maximal": "max", "ATP": "atp"}
GROUPS = {"DMSO": "DMSO", "T112": "T112"}


def _is_vertical(r):
    return abs(r.x1 - r.x0) < 0.01


def read(fig):
    draws = fig.drawings()
    lines = [d["rect"] for d in draws if d.get("fill") is None and [i[0] for i in d["items"]] == ["l"]]
    axes = sorted(r.x0 for r in lines if _is_vertical(r) and r.height > 60)
    if len(axes) != 3:
        raise ValueError(f"expected three section axis lines, got {axes}")
    first = axes[0]
    ticks = [r.y0 for r in lines if abs(r.y1 - r.y0) < 0.01 and abs(r.x0 - first) < 0.05 and 0.5 < r.x1 - r.x0 < 2.0]
    labels = fig.tick_marks("y", near=first - 7.5, tol=6)
    marks = []
    for ty in ticks:
        y, v = min(labels, key=lambda m: abs(m[0] - ty))
        if abs(y - ty) < 2.5:
            marks.append((ty, v))
    if len(marks) != 12:
        raise ValueError(f"expected 12 matched ticks (0–550), got {marks}")
    cal = calibrate(marks)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    words = fig.words()
    bounds = axes + [float("inf")]
    section_of = {}
    for i in range(3):
        hits = [w[4] for w in words if w[4] in SECTIONS and bounds[i] < (w[0] + w[2]) / 2 < bounds[i + 1]]
        if len(hits) != 1:
            raise ValueError(f"section {i}: expected one heading, got {hits}")
        section_of[i] = SECTIONS[hits[0]]

    # legend: small filled swatches (12-segment rounded paths) beside the words DMSO and T112
    swatches = [d for d in draws if d.get("fill") is not None and d["items"][0][0] != "re" and d["rect"].width < 10]
    legend = {}
    for d in swatches:
        r = d["rect"]
        cy = (r.y0 + r.y1) / 2
        near = [w[4] for w in words if w[4] in GROUPS and abs((w[1] + w[3]) / 2 - cy) < 2 and 0 < w[0] - r.x1 < 6]
        if len(near) != 1:
            raise ValueError(f"legend swatch at {r}: expected one label, got {near}")
        legend[near[0]] = d["fill"]
    if set(legend) != set(GROUPS):
        raise ValueError(f"legend entries {legend}")

    bars = [d for d in draws if d.get("fill") is not None and d["items"][0][0] == "re" and d["rect"].width > 5]
    circles, verticals = [], []
    for d in draws:
        r = d["rect"]
        kinds = [i[0] for i in d["items"]]
        if d.get("fill") is None and kinds == ["c"] * 4 and 2.0 < r.width < 4.0 and 2.0 < r.height < 4.0:
            circles.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
        elif d.get("fill") is None and kinds == ["l"] and _is_vertical(r) and r.height < 60:
            verticals.append((r.x0, r.y0, r.y1))

    out = {}
    used = 0
    for b in bars:
        r = b["rect"]
        sec = max(i for i in range(3) if axes[i] < r.x0)
        grp = min(legend, key=lambda g: sum((a - c) ** 2 for a, c in zip(legend[g], b["fill"])))
        label = f"{section_of[sec]}: {GROUPS[grp]}"
        if label in out:
            raise ValueError(f"two bars for {label}")
        pts = sorted([c for c in circles if r.x0 - 1.0 <= c[0] <= r.x1 + 1.0], key=lambda c: c[0])
        used += len(pts)
        err = [v for v in verticals if r.x0 < v[0] < r.x1]
        if len(err) != 1:
            raise ValueError(f"{label}: expected one error bar, got {err}")
        top = r.y0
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
    if used != len(circles):
        raise ValueError(f"{len(circles) - used} circles lie outside every bar")
    return {"groups": out}
