"""Fig. 3D (main.pdf p. 4): CCh (2 uM) effect as absolute current change at -100 mV (Im @ -100 mV, pA/pF).

Vector scatter, one marker per experiment: ML blue open circles, EHT red open squares, RA black open
triangles. Mean +- SEM drawn over each column: ML and EHT as black horizontal lines at 0 with a
zero-length error stroke (blue for ML, black for EHT); RA as a grey line with grey SEM caps.

Each marker is its own path, so markers drawn on top of one another (many ML and EHT markers sit at the
same spot on the 0 line) are each kept as one point. The y axis is calibrated from the major tick lines
(1.8 pt long) beside the tick labels 0..50; the 1.1 pt minor ticks are not used.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLUE = (0.0, 0.224, 1.0)
RED = (1.0, 0.0, 0.0)
BLACK = (0.0, 0.0, 0.0)
GREY = (0.6875, 0.689, 0.703)

Y_AXIS_X = 234.23  # the y axis line; major ticks end on it
PLOT = (236.0, 236.0, 371.0, 326.0)  # inside the axes, above the x axis line (y = 327.3)
COLUMNS = {"ML": (240.0, 285.0), "EHT": (285.0, 325.0), "RA": (325.0, 371.0)}  # x ranges of the three columns


def _close(a, b, tol=0.05):
    return a is not None and len(a) == 3 and max(abs(x - y) for x, y in zip(a, b)) <= tol


def _ops(d):
    return "".join(i[0] for i in d["items"])


def _group(d):
    """Group label of a marker path, or None."""
    r, ops, col = d["rect"], _ops(d), d.get("color")
    if not (3.4 < r.width < 4.2 and 3.4 < r.height < 4.2):
        return None
    if d["type"] == "fs" and ops == "cccc" and _close(col, BLUE):
        return "ML"
    if d["type"] == "s" and ops == "re" and _close(col, RED):
        return "EHT"
    if d["type"] == "s" and ops == "lll" and _close(col, BLACK):
        return "RA"
    return None


def _column(x):
    for g, (a, b) in COLUMNS.items():
        if a <= x < b:
            return g
    return None


def _calibration(fig):
    labels = []
    for x0, y0, x1, y1, t in fig.words():
        try:
            v = float(t)
        except ValueError:
            continue
        if x1 < Y_AXIS_X and 236 < y0 < 325:
            labels.append(((y0 + y1) / 2, v))
    labels.sort(key=lambda t: -t[0])
    ticks = sorted((d["rect"].y0 for d in fig.drawings()
                    if _ops(d) == "l" and d["rect"].height < 0.01 and 1.6 < d["rect"].width < 1.9
                    and abs(d["rect"].x1 - Y_AXIS_X) < 0.1), reverse=True)
    ticks = sorted(set(round(t, 2) for t in ticks), reverse=True)  # the 0 tick is drawn twice
    if len(ticks) != len(labels) or len(labels) < 3:
        raise ValueError(f"{len(ticks)} major tick lines do not match {len(labels)} labels")
    for p, (q, v) in zip(ticks, labels):
        if abs(p - q) > 1.5:
            raise ValueError(f"tick {p:.2f} is not beside its label {v} at {q:.2f}")
    return calibrate([(p, v) for p, (_, v) in zip(ticks, labels)])


def read(fig):
    cal = _calibration(fig)
    fit = cal.residual / abs(cal.slope)

    pts = {"ML": [], "EHT": [], "RA": []}
    means, errors = {}, {}
    for d in fig.drawings():
        r = d["rect"]
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if not (PLOT[0] < cx < PLOT[2] and PLOT[1] < cy < PLOT[3]):
            continue
        g = _group(d)
        if g is not None:
            # a triangle's data position may be its box centre or its centroid (h/6 lower): widen by h/6
            unc = VECTOR_UNCERTAINTY_PT + (r.height / 6 if g == "RA" else 0.0)
            pts[g].append((cx, cy, point(cal, cy, unc + fit, (cx, cy))))
            continue
        if d["type"] != "s" or r.height > 0.01:
            continue
        col = _column(cx)
        # mean line: horizontal, ~28.9 pt wide, centred on its column (black for ML/EHT, grey for RA)
        if col and 28.0 < r.width < 30.0 and (_close(d.get("color"), BLACK) or _close(d.get("color"), GREY)):
            means[col] = cy
        # SEM: RA has grey caps 14.4 pt wide (upper end = smaller page y); ML/EHT a zero-length stroke on the mean
        elif col == "RA" and 14.0 < r.width < 15.0 and _close(d.get("color"), GREY):
            errors[col] = min(errors.get(col, cy), cy)
        elif col in ("ML", "EHT") and r.width < 0.01:
            errors[col] = cy

    out = {}
    for g, lst in pts.items():
        lst.sort(key=lambda t: (t[0], t[1]))
        grp = {"points": [t[2] for t in lst], "countable": True}
        if g in means and g in errors:
            bar = {}
            for kind, pos in (("mean", means[g]), ("error", errors[g])):
                p = point(cal, pos, VECTOR_UNCERTAINTY_PT + fit, (0.0, pos))
                bar[kind] = [p["value"], p["lo"], p["hi"]]
            grp["bar"] = bar
        out[g] = grp
    # RA is compared with both ML and EHT (two evidence items); each label links to one item, so the RA
    # column is returned under both items' labels (same markers, same values)
    return {"groups": {f"{item}|{g}": out[g] for item, g in LINKS}}


LINKS = [("ML_RA", "ML"), ("ML_RA", "RA"), ("EHT_RA", "EHT"), ("EHT_RA", "RA")]
