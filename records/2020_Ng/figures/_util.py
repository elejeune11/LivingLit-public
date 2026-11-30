"""Helpers for 2020_Ng Fig. 2 scatter panels (vector): coloured markers, mean line and SE caps per column.

Tick labels in this figure are outlined glyphs (no text), so tick values are typed from the printed labels and
checked against the tick lines found on the axis and the number of glyphs beside each tick.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLUE = (0.0, 0.0, 1.0)            # Isometric Culture markers (circles)
RED = (0.97647, 0.25098, 0.25098)  # Working Culture markers (triangles)


def _close(a, b, tol=0.02):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) <= tol


def axis(fig, values):
    """Calibrate from the short horizontal tick lines left of the y-axis, matched bottom-up to printed values."""
    ticks = []
    for d in fig.drawings():
        r = d["rect"]
        if d.get("fill") is None and abs(r.y1 - r.y0) < 0.01 and 1.0 < r.width < 2.0:
            ticks.append((r.x0, (r.y0 + r.y1) / 2))
    x_axis = min(x for x, _ in ticks)
    ys = sorted({round(y, 3) for x, y in ticks if abs(x - x_axis) < 0.5}, reverse=True)
    if len(ys) != len(values):
        raise ValueError(f"found {len(ys)} ticks, expected {len(values)}")
    # each printed label is a set of black filled glyphs at the tick's height, one per digit
    glyphs = [d["rect"] for d in fig.drawings() if _close(d.get("fill"), (0, 0, 0)) and d["rect"].x1 < x_axis]
    for y, v in zip(ys, values):
        n = sum(1 for g in glyphs if g.y0 - 0.5 <= y <= g.y1 + 0.5)
        if n != len(str(v)):
            raise ValueError(f"tick at {y}: {n} glyphs, label {v} has {len(str(v))}")
    marks = list(zip(ys, values))
    return calibrate(marks), x_axis


def column(fig, cal, colour, unc):
    """Markers of one colour and the mean line / error caps centred on them."""
    pts = []
    for d in fig.drawings():
        r = d["rect"]
        if _close(d.get("fill"), colour) and r.width < 3 and r.height < 3:
            pts.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    pts.sort(key=lambda p: (p[1], p[0]))
    cx = sum(p[0] for p in pts) / len(pts)
    lines = [d["rect"] for d in fig.drawings() if d.get("fill") is None and d.get("color") is not None
             and abs(d["rect"].y1 - d["rect"].y0) < 0.01 and d["rect"].x0 < cx < d["rect"].x1]
    mean = [r for r in lines if 18 < r.width < 26]  # not the wider significance bracket
    caps = [r for r in lines if 8 < r.width < 14]
    if len(mean) != 1 or len(caps) != 2:
        raise ValueError(f"expected one mean line and two caps near x={cx:.1f}, got {len(mean)}, {len(caps)}")
    my = mean[0].y0
    top = min(c.y0 for c in caps)
    m = point(cal, my, unc, (cx, my))
    e = point(cal, top, unc, (cx, top))
    return {
        "points": [point(cal, y, unc, (x, y)) for x, y in pts],
        "countable": True,
        "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]},
    }


def read_panel(fig, tick_values):
    cal, _ = axis(fig, tick_values)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope) if cal.slope else VECTOR_UNCERTAINTY_PT
    return {"groups": {"IC": column(fig, cal, BLUE, unc), "WC": column(fig, cal, RED, unc)}}


# ---- Fig. 3 (B–G): every line is a filled rectangle; ticks are 're' items of the y-axis shape ----
F3_BLUE = (0.201, 0.311, 0.636)  # Isometric Culture markers (circles)
F3_RED = (0.935, 0.213, 0.195)   # Working Culture markers (triangles)
F3_BLACK = (0.011, 0.016, 0.017)


def _single_rects(fig):
    """Drawings that are one filled black rectangle (axis lines, mean lines, caps, error lines)."""
    return [d["rect"] for d in fig.drawings()
            if len(d["items"]) == 1 and d["items"][0][0] == "re" and _close(d.get("fill"), F3_BLACK, 0.01)]


def f3_axis(fig, values):
    """Ticks are the short 're' items of the y-axis shape, matched bottom-up to the printed values (outlined
    glyphs, so values are typed and checked by glyph count beside each tick)."""
    axes = [d for d in fig.drawings() if _close(d.get("fill"), F3_BLACK, 0.01) and d["rect"].height > 30
            and len(d["items"]) >= 3 and all(i[0] == "re" for i in d["items"])]
    if len(axes) != 1:
        raise ValueError(f"expected one y-axis shape, found {len(axes)}")
    ticks = [i[1] for i in axes[0]["items"] if i[1].width > 1.0 and i[1].height < 0.6]
    x0 = min(t.x0 for t in ticks)
    ys = sorted({round((t.y0 + t.y1) / 2, 3) for t in ticks}, reverse=True)
    if len(ys) != len(values):
        raise ValueError(f"found {len(ys)} ticks, expected {len(values)}")
    glyphs = [d["rect"] for d in fig.drawings() if _close(d.get("fill"), F3_BLACK, 0.01)
              and x0 - 12 < d["rect"].x0 and d["rect"].x1 < x0]
    for y, v in zip(ys, values):
        # digits only: a decimal point sits on the baseline, below the tick's height (Fig. 4E, G)
        n = sum(1 for g in glyphs if g.y0 - 0.5 <= y <= g.y1 + 0.5)
        digits = sum(ch.isdigit() for ch in str(v))
        if n != digits:
            raise ValueError(f"tick at {y}: {n} glyphs, label {v} has {digits} digits")
    return calibrate(list(zip(ys, values)))


def f3_column(fig, cal, colour, unc, n_expected):
    """Markers of one colour; the error line nearest them; mean line (widest) and two caps centred on it."""
    pts = []
    for d in fig.drawings():
        r = d["rect"]
        if _close(d.get("fill"), colour, 0.01) and r.width < 3 and r.height < 3:
            pts.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    if len(pts) != n_expected:
        raise ValueError(f"found {len(pts)} markers, legend n is {n_expected}")
    pts.sort(key=lambda p: (p[1], p[0]))
    cx = sum(p[0] for p in pts) / len(pts)
    rects = _single_rects(fig)
    vert = [r for r in rects if r.width < 0.6 and r.height > 1 and abs((r.x0 + r.x1) / 2 - cx) < 4]
    if len(vert) != 1:
        raise ValueError(f"expected one error line near x={cx:.1f}, got {len(vert)}")
    ex = (vert[0].x0 + vert[0].x1) / 2
    horiz = sorted((r for r in rects if r.height < 0.6 and 3 < r.width < 30 and abs((r.x0 + r.x1) / 2 - ex) < 0.3),
                   key=lambda r: r.width)
    if len(horiz) != 3 or not horiz[2].width > horiz[1].width + 3:
        raise ValueError(f"expected two caps and one wider mean line at x={ex:.1f}, got {[r.width for r in horiz]}")
    caps, mean = horiz[:2], horiz[2]
    my = (mean.y0 + mean.y1) / 2
    top = min((c.y0 + c.y1) / 2 for c in caps)
    m = point(cal, my, unc, (ex, my))
    e = point(cal, top, unc, (ex, top))
    return {
        "points": [point(cal, y, unc, (x, y)) for x, y in pts],
        "countable": True,
        "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]},
    }


def f3_panel(fig, tick_values, n_ic, n_wc):
    """Fig. 3 scatter panel: IC (blue circles) and WC (red triangles) with mean line and error caps."""
    cal = f3_axis(fig, tick_values)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)
    return {"groups": {"IC": f3_column(fig, cal, F3_BLUE, unc, n_ic), "WC": f3_column(fig, cal, F3_RED, unc, n_wc)}}


# ---- Fig. 4 (B–G): four columns (IC, IC+bleb, WC, WC+bleb) located by the x-axis tick marks ----
F4_COLUMNS = [("IC", F3_BLUE), ("IC_bleb", F3_BLUE), ("WC", F3_RED), ("WC_bleb", F3_RED)]
F4_N = {"IC": 3, "IC_bleb": 3, "WC": 4, "WC_bleb": 4}  # legend: n = 3, 3, 4, and 4 tissues


def _f4_column_ticks(fig):
    """The x-axis is one shape of 're' items: the axis line and one short vertical tick under each column."""
    axes = [d for d in fig.drawings() if _close(d.get("fill"), F3_BLACK, 0.01) and d["rect"].width > 30
            and d["rect"].height < 6 and len(d["items"]) >= 3 and all(i[0] == "re" for i in d["items"])]
    if len(axes) != 1:
        raise ValueError(f"expected one x-axis shape, found {len(axes)}")
    xs = sorted((i[1].x0 + i[1].x1) / 2 for i in axes[0]["items"] if i[1].width < 0.6 and i[1].height > 1)
    if len(xs) != len(F4_COLUMNS):
        raise ValueError(f"found {len(xs)} column ticks, expected {len(F4_COLUMNS)}")
    return xs, axes[0]["rect"].y0


def _bar_at(fig, cal, x_centre, unc, y_axis):
    """Error line nearest x_centre and above the x-axis (the 'I' of the column labels is a thin rectangle too);
    mean line (widest) and two caps centred on it. The error line may be drawn as contiguous collinear segments;
    when its lower end sits on the x-axis (clipped at 0, Fig. 4F IC) the lower cap is not drawn and one cap is
    accepted."""
    rects = [r for r in _single_rects(fig) if r.y1 <= y_axis + 0.5]
    vert = sorted((r for r in rects if r.width < 0.6 and r.height > 1 and abs((r.x0 + r.x1) / 2 - x_centre) < 4),
                  key=lambda r: r.y0)
    if not vert:
        raise ValueError(f"no error line near x={x_centre:.1f}")
    ex = (vert[0].x0 + vert[0].x1) / 2
    for a, b in zip(vert, vert[1:]):
        if abs((b.x0 + b.x1) / 2 - ex) > 0.05 or abs(b.y0 - a.y1) > 0.05:
            raise ValueError(f"error line near x={x_centre:.1f} is not one contiguous line: {vert}")
    clipped = abs(vert[-1].y1 - y_axis) < 0.6
    horiz = sorted((r for r in rects if r.height < 0.6 and 3 < r.width < 30 and abs((r.x0 + r.x1) / 2 - ex) < 0.3),
                   key=lambda r: r.width)
    n_caps = 1 if clipped else 2
    if len(horiz) != n_caps + 1 or not horiz[-1].width > horiz[-2].width + 3:
        raise ValueError(f"expected {n_caps} caps and one wider mean line at x={ex:.1f}, got {[r.width for r in horiz]}")
    caps, mean = horiz[:-1], horiz[-1]
    if clipped and abs((caps[0].y0 + caps[0].y1) / 2 - vert[0].y0) > 0.6:
        raise ValueError(f"the one cap at x={ex:.1f} is not at the top of the error line")
    my = (mean.y0 + mean.y1) / 2
    top = min((c.y0 + c.y1) / 2 for c in caps)
    m = point(cal, my, unc, (ex, my))
    e = point(cal, top, unc, (ex, top))
    return {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}


# Each reading label links to one evidence item, and WC is in two items per protein, so a column is returned
# once per item that uses it: label "<item kind>/<group>". IC+blebbistatin is read (its column is checked) but
# is in no item for panels B–F, so it is returned only where an item compares it (G, interaction).
F4_LABELS = {"WC_IC/IC": "IC", "WC_IC/WC": "WC", "bleb_WC/WC": "WC", "bleb_WC/WC_bleb": "WC_bleb"}


def f4_panel(fig, tick_values, labels=F4_LABELS, drawn=None):
    """Fig. 4 scatter panel: markers (blue circles in the IC columns, red triangles in the WC columns) assigned to
    the nearest column tick, which must be of the marker's colour; counts checked against the legend's n, or
    against `drawn` where a panel was found to draw fewer markers than n (the shortfall is kept, not filled).
    Returns each column under every label that maps to it."""
    expected = {**F4_N, **(drawn or {})}
    cal = f3_axis(fig, tick_values)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)
    xs, y_axis = _f4_column_ticks(fig)
    cols = {label: [] for label, _ in F4_COLUMNS}
    for d in fig.drawings():
        r = d["rect"]
        colour = next((c for c in (F3_BLUE, F3_RED) if _close(d.get("fill"), c, 0.01)), None)
        if colour is None or r.width >= 3 or r.height >= 3:
            continue
        x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        k = min(range(len(xs)), key=lambda i: abs(xs[i] - x))
        label, want = F4_COLUMNS[k]
        if abs(xs[k] - x) > 6 or want != colour:
            raise ValueError(f"marker at ({x:.1f}, {y:.1f}) does not sit in a column of its colour")
        cols[label].append((x, y))
    groups = {}
    for (label, _), xc in zip(F4_COLUMNS, xs):
        pts = sorted(cols[label], key=lambda p: (p[1], p[0]))
        if len(pts) != expected[label]:
            raise ValueError(f"{label}: found {len(pts)} markers, expected {expected[label]} (legend n {F4_N[label]})")
        groups[label] = {"points": [point(cal, y, unc, (x, y)) for x, y in pts], "countable": True,
                         "bar": _bar_at(fig, cal, xc, unc, y_axis)}
    return {"groups": {out: groups[col] for out, col in labels.items()}}
