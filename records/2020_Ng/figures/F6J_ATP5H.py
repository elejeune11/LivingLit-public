"""Fig. 6J: ATP5H fold change (F.C.), columns High Afterload Culture (purple squares) and Low Afterload Culture
(green triangles); y ticks 0.0-2.0.

Drawn like Fig. 5D: every line is a stroked path ('l' items, no fill): axis, ticks, mean lines, caps and error
lines. Tick labels are outlined glyphs, so values are typed from the printed labels and checked by the number of
digit glyphs beside each tick (the decimal point is a small 're' square on the baseline). Columns are found from
the two x-axis ticks; the left one is labelled 'High Afterload Culture' (four glyphs 'High' above 'Afterload' /
'Culture'), the right one 'Low ...' (three glyphs).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLACK = (0.011, 0.016, 0.017)
HA_PURPLE = (0.547, 0.15, 0.49)     # High Afterload Culture markers (squares)
LA_GREEN = (0.0, 0.489, 0.258)      # Low Afterload Culture markers (triangles)
TICKS = [0.0, 0.5, 1.0, 1.5, 2.0]   # printed labels, bottom-up
N = {"HA": 8, "LA": 8}              # legend: n = 8 tissues in each condition
COLUMN_LABEL_GLYPHS = {"HA": 4, "LA": 3}  # first label word: 'High', 'Low'


def _close(a, b, tol=0.01):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) <= tol


def _strokes(fig):
    """Black stroked line-only paths, as rects."""
    return [d["rect"] for d in fig.drawings()
            if d.get("fill") is None and _close(d.get("color"), BLACK) and all(i[0] == "l" for i in d["items"])]


def _glyphs(fig):
    return [d["rect"] for d in fig.drawings() if _close(d.get("fill"), BLACK)]


def _axis(fig, strokes):
    yaxis = [r for r in strokes if r.width < 0.01 and r.height > 30]
    if len(yaxis) != 1:
        raise ValueError(f"expected one y-axis line, found {len(yaxis)}")
    xa = yaxis[0].x0
    ticks = sorted({round(r.y0, 3) for r in strokes
                    if r.height < 0.01 and 1.0 < r.width < 3.0 and abs(r.x1 - xa) < 0.05}, reverse=True)
    if len(ticks) != len(TICKS):
        raise ValueError(f"found {len(ticks)} y ticks, expected {len(TICKS)}")
    glyphs = [g for g in _glyphs(fig) if xa - 12 < g.x0 and g.x1 < xa and g.width > 1.0]
    for y, v in zip(ticks, TICKS):
        n = sum(1 for g in glyphs if g.y0 - 0.5 <= y <= g.y1 + 0.5)
        digits = sum(ch.isdigit() for ch in f"{v:.1f}")
        if n != digits:
            raise ValueError(f"tick at {y}: {n} glyphs, label {v:.1f} has {digits} digits")
    xaxis = [r for r in strokes if r.height < 0.01 and r.width > 30]
    if len(xaxis) != 1:
        raise ValueError(f"expected one x-axis line, found {len(xaxis)}")
    return calibrate(list(zip(ticks, TICKS))), xaxis[0].y0


def _markers(fig, colour):
    pts = []
    for d in fig.drawings():
        r = d["rect"]
        if _close(d.get("fill"), colour) and r.width < 3 and r.height < 3:
            pts.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    return sorted(pts, key=lambda p: (p[1], p[0]))


def _check_column_label(fig, cx, y_axis, label):
    """The first line of the column's label, just below the axis, has the expected number of glyphs."""
    first = [g for g in _glyphs(fig) if y_axis + 1.5 < g.y0 < y_axis + 4 and abs((g.x0 + g.x1) / 2 - cx) < 8]
    if len(first) != COLUMN_LABEL_GLYPHS[label]:
        raise ValueError(f"column at x={cx:.2f}: {len(first)} glyphs in the first label word, "
                         f"expected {COLUMN_LABEL_GLYPHS[label]} for {label}")


def _bar(strokes, cal, cx, unc, y_axis):
    """Error line at the column tick; widest horizontal centred on it is the mean, the two narrower ones caps."""
    vert = [r for r in strokes if r.width < 0.01 and 0.5 < r.height < 30 and abs(r.x0 - cx) < 0.05
            and r.y1 < y_axis - 0.5]
    if not vert:
        raise ValueError(f"no error line at x={cx:.2f}")
    horiz = sorted((r for r in strokes if r.height < 0.01 and 3 < r.width < 25 and abs((r.x0 + r.x1) / 2 - cx) < 0.1),
                   key=lambda r: r.width)
    if len(horiz) != 3 or not horiz[2].width > horiz[1].width + 3:
        raise ValueError(f"expected two caps and one wider mean line at x={cx:.2f}, got {[r.width for r in horiz]}")
    caps, mean = horiz[:2], horiz[2]
    lo_end, hi_end = min(r.y0 for r in vert), max(r.y1 for r in vert)
    if abs(min(c.y0 for c in caps) - lo_end) > 0.05 or abs(max(c.y0 for c in caps) - hi_end) > 0.05:
        raise ValueError(f"caps at x={cx:.2f} are not at the ends of the error line")
    my, top = mean.y0, min(c.y0 for c in caps)
    m = point(cal, my, unc, (cx, my))
    e = point(cal, top, unc, (cx, top))
    return {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}


def read(fig):
    strokes = _strokes(fig)
    cal, y_axis = _axis(fig, strokes)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)
    col_ticks = sorted(r.x0 for r in strokes if r.width < 0.01 and 1.0 < r.height < 3.0 and abs(r.y0 - y_axis) < 0.3)
    if len(col_ticks) != 2:
        raise ValueError(f"found {len(col_ticks)} x-axis column ticks, expected 2")
    groups = {}
    for label, colour, cx in (("HA", HA_PURPLE, col_ticks[0]), ("LA", LA_GREEN, col_ticks[1])):
        _check_column_label(fig, cx, y_axis, label)
        pts = _markers(fig, colour)
        if len(pts) != N[label]:
            raise ValueError(f"{label}: found {len(pts)} markers, legend n is {N[label]}")
        if any(abs(x - cx) > 6 for x, _ in pts):
            raise ValueError(f"{label}: a marker lies outside its column at x={cx:.2f}")
        groups[label] = {"points": [point(cal, y, unc, (x, y)) for x, y in pts], "countable": True,
                         "bar": _bar(strokes, cal, cx, unc, y_axis)}
    return {"groups": groups}
