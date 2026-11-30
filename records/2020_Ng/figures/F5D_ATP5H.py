"""Fig. 5D: ATP5H fold change (F.C.), columns IC (blue circles) and DSC (orange squares); y ticks 0.0-2.0.

Unlike Figs. 3-4, every line here is a stroked path ('l' items, no fill): axis, ticks, mean lines, caps and the
error lines. Tick labels are outlined glyphs, so values are typed from the printed labels and checked by the
number of digit glyphs beside each tick (the decimal point is a small 're' square on the baseline).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLACK = (0.011, 0.016, 0.017)
IC_BLUE = (0.201, 0.311, 0.636)     # Isometric Culture markers (circles)
DSC_ORANGE = (0.959, 0.497, 0.16)   # Delayed Shortening Culture markers (squares)
TICKS = [0.0, 0.5, 1.0, 1.5, 2.0]   # printed labels, bottom-up
N = {"IC": 6, "DSC": 4}             # legend: IC (n = 6 tissues), DSC (n = 4 tissues)


def _close(a, b, tol=0.01):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) <= tol


def _strokes(fig):
    """Black stroked single-line paths: (x0, y0, x1, y1)."""
    out = []
    for d in fig.drawings():
        if d.get("fill") is None and _close(d.get("color"), BLACK) and all(i[0] == "l" for i in d["items"]):
            r = d["rect"]
            out.append(r)
    return out


def _axis(fig, strokes):
    yaxis = [r for r in strokes if r.width < 0.01 and r.height > 30]
    if len(yaxis) != 1:
        raise ValueError(f"expected one y-axis line, found {len(yaxis)}")
    xa = yaxis[0].x0
    ticks = sorted({round(r.y0, 3) for r in strokes
                    if r.height < 0.01 and 1.0 < r.width < 3.0 and abs(r.x1 - xa) < 0.05}, reverse=True)
    if len(ticks) != len(TICKS):
        raise ValueError(f"found {len(ticks)} y ticks, expected {len(TICKS)}")
    glyphs = [d["rect"] for d in fig.drawings() if _close(d.get("fill"), BLACK)
              and xa - 12 < d["rect"].x0 and d["rect"].x1 < xa and d["rect"].width > 1.0]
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


def _bar(strokes, cal, cx, unc, y_axis):
    """Error line(s) at the column tick; widest horizontal centred on it is the mean, the two narrower ones caps."""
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
    for label, colour, cx in (("IC", IC_BLUE, col_ticks[0]), ("DSC", DSC_ORANGE, col_ticks[1])):
        pts = _markers(fig, colour)
        if len(pts) != N[label]:
            raise ValueError(f"{label}: found {len(pts)} markers, legend n is {N[label]}")
        if any(abs(x - cx) > 6 for x, _ in pts):
            raise ValueError(f"{label}: a marker lies outside its column at x={cx:.2f}")
        groups[label] = {"points": [point(cal, y, unc, (x, y)) for x, y in pts], "countable": True,
                         "bar": _bar(strokes, cal, cx, unc, y_axis)}
    return {"groups": groups}
