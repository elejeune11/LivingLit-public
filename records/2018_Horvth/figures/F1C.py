"""Fig. 1C (main.pdf p. 2): Ba2+-sensitive IK1 amplitude at -100 mV (nA) against cell capacitance (pF).

Vector scatter, one marker per cell: ML blue circles, EHT red squares, RA black triangles,
LV green diamonds. Each point returns value = IK1 amplitude (nA, y axis) and x = capacitance
(pF, x axis), both calibrated from the main axes' tick marks.

Only the main plot is read (markers ~3.7 pt; diamonds ~4.6 pt). The inset (upper scale,
0-1 nA, markers ~2.8 pt) re-plots the low-amplitude points of the main plot and is skipped.
Four main-plot markers lie under the inset's white box (drawn after them) and are hidden on
the printed page; they are still in the vector data and are read. The legend markers (one per
group, at the legend's marker column) are excluded.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLUE = (0.0, 0.224, 1.0)
RED = (1.0, 0.0, 0.0)
BLACK = (0.0, 0.0, 0.0)
GREEN = (0.0, 0.569, 0.0)

# main plot frame (page points): y axis line at x=70.9 from y=244.4 to 322.2; x axis line at y=328.3
PLOT = (70.0, 240.0, 204.0, 327.0)
LEGEND = (159.0, 302.0, 211.0, 329.0)
LEGEND_MARKER_X = 163.0  # legend symbols sit in one column at x ~163


def _close(a, b, tol=0.05):
    return a is not None and len(a) == 3 and max(abs(x - y) for x, y in zip(a, b)) <= tol


def _group(d):
    """Group label of a main-plot marker path, or None."""
    r, ops, col = d["rect"], "".join(i[0] for i in d["items"]), d.get("color")
    if d["type"] not in ("s", "fs"):
        return None
    if ops == "cccc" and 3.3 < r.width < 4.1 and 3.3 < r.height < 4.1 and _close(col, BLUE):
        return "ML"
    if ops == "re" and 3.3 < r.width < 4.1 and 3.3 < r.height < 4.1 and _close(col, RED):
        return "EHT"
    if ops == "lll" and 3.3 < r.width < 4.1 and 3.3 < r.height < 4.1 and _close(col, BLACK):
        return "RA"
    if ops == "qu" and 4.2 < r.width < 5.0 and 4.2 < r.height < 5.0 and _close(col, GREEN):
        return "LV"
    return None


def _ticks(fig):
    """(position, value) of the main axes' tick labels: y labels left of the y axis, x labels below the x axis."""
    ys, xs = [], []
    for x0, y0, x1, y1, t in fig.words():
        try:
            v = float(t)
        except ValueError:
            continue
        if x1 < 70.0 and 240 < y0 < 327:  # y-axis labels (0..5 nA)
            ys.append(((y0 + y1) / 2, v))
        elif 330 < y0 < 338 and 70 < x0 < 205:  # x-axis labels (0..150 pF)
            xs.append(((x0 + x1) / 2, v))
    return ys, xs


def read(fig):
    ys, xs = _ticks(fig)
    # major tick lines (1.8 pt long) beside the labels give the fit; the labels give the values
    ytick = sorted((d["rect"].y0 for d in fig.drawings()
                    if d["rect"].height < 0.01 and 1.6 < d["rect"].width < 1.9 and abs(d["rect"].x1 - 70.9) < 0.1),
                   reverse=True)
    xtick = sorted((d["rect"].x0 for d in fig.drawings()
                    if d["rect"].width < 0.01 and 1.6 < d["rect"].height < 1.9 and abs(d["rect"].y0 - 328.28) < 0.1))
    ys = sorted(ys, key=lambda t: -t[0])
    xs = sorted(xs, key=lambda t: t[0])
    if len(ytick) != len(ys) or len(xtick) != len(xs):
        raise ValueError(f"tick lines ({len(ytick)}, {len(xtick)}) do not match labels ({len(ys)}, {len(xs)})")
    # each major tick must sit beside its label (the 1.0 pt minor ticks lie half-way between and are not used)
    for p, (q, v) in list(zip(ytick, ys)) + list(zip(xtick, xs)):
        if abs(p - q) > 1.5:
            raise ValueError(f"tick {p:.2f} is not beside its label {v} at {q:.2f}")
    ycal = calibrate([(p, v) for p, (_, v) in zip(ytick, ys)])
    xcal = calibrate([(p, v) for p, (_, v) in zip(xtick, xs)])

    pts = {"ML": [], "EHT": [], "RA": [], "LV": []}
    for d in fig.drawings():
        g = _group(d)
        if g is None:
            continue
        r = d["rect"]
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if not (PLOT[0] < cx < PLOT[2] and PLOT[1] < cy < PLOT[3]):
            continue
        if LEGEND[0] < cx < LEGEND[2] and LEGEND[1] < cy < LEGEND[3] and abs(cx - LEGEND_MARKER_X) < 0.6:
            continue
        # each marker is one closed path (squares: a white fill path plus a stroked path; only the stroke is
        # taken), so two markers at the same spot are two cells (one ML pair at ~50 pF, ~0.5 nA) and both are kept
        # a triangle's data position may be its box centre or its centroid (h/6 lower): widen by h/6
        unc = VECTOR_UNCERTAINTY_PT + (r.height / 6 if g == "RA" else 0.0)
        x = xcal.value(cx)  # capacitance; its own interval is +-0.5 pt (~0.66 pF), not stored by the schema
        p = point(ycal, cy, unc + ycal.residual / abs(ycal.slope), (cx, cy), x=round(x, 3))
        pts[g].append((cx, cy, p))

    out = {}
    for g, lst in pts.items():
        lst.sort(key=lambda t: (t[0], t[1]))
        out[g] = {"points": [t[2] for t in lst], "countable": True}
    return {"groups": out}
