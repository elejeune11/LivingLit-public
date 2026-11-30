"""Fig. 4d–f: force (µN), force per input cardiomyocyte (nN) and specific force (mN/mm²), control vs aOBB.

All three panels are vector drawings with no text layer (labels are drawn as glyph paths), so the
tick values are the printed labels, written here: d) 0, 20, 40, 60; e) 0.0 ... 0.4; f) 0.00 ... 0.15.
Each y axis is calibrated from its own tick-mark rectangles (left axis line, 0.8 pt tall ticks).
Markers are vector shapes: control = grey filled circles, aOBB = green filled squares; every marker
is its own object, so overlapping markers are still counted (countable). Each marker belongs to the
nearest x tick of its panel (d1, d3, d5, d7; f has the d7 tick only); grey markers sit left of the tick,
green right. The thick black bar beside each group is the mean ("bar presented as mean"); there are no
error bars in d–f.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

GREY = (0.83, 0.83, 0.83)
GREEN = (0.16, 0.70, 0.29)
BLACK = (0.01, 0.02, 0.02)

# panel: (x range of the plot in page pt, printed y tick labels bottom to top, x tick labels left to right)
PANELS = {
    "Force": ((80.0, 225.0), [0, 20, 40, 60], ["d1", "d3", "d5", "d7"]),
    "Force per CM": ((270.0, 415.0), [0.0, 0.1, 0.2, 0.3, 0.4], ["d1", "d3", "d5", "d7"]),
    "Specific Force": ((470.0, 545.0), [0.00, 0.05, 0.10, 0.15], ["d7"]),
}
GROUP_NAMES = {GREY: "Control", GREEN: "aOBB"}


def _close(c, ref, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, ref)) < tol


def _rects(fig):
    """Every black filled rectangle item (axes, ticks, mean bars) as (x0, y0, x1, y1)."""
    out = []
    for d in fig.drawings():
        if not _close(d.get("fill"), BLACK):
            continue
        for it in d["items"]:
            if it[0] == "re":
                r = it[1]
                out.append((r.x0, r.y0, r.x1, r.y1))
    return out


def _panel_axes(rects, xr, n_y):
    """Left y-axis line, its tick centres (bottom first) and the bottom x-axis tick centres."""
    inside = [r for r in rects if xr[0] <= r[0] <= xr[1]]
    vlines = [r for r in inside if r[3] - r[1] > 80 and r[2] - r[0] < 1.2]
    axis = min(vlines, key=lambda r: r[0])
    yt = sorted({round((r[1] + r[3]) / 2, 3) for r in inside
                 if abs(r[0] - axis[0]) < 0.05 and 4 < r[2] - r[0] < 5.5 and r[3] - r[1] < 1.2}, reverse=True)
    if len(yt) != n_y:
        raise ValueError(f"expected {n_y} y ticks at x={axis[0]:.2f}, found {yt}")
    bottom = yt[0]
    xt = sorted({round((r[0] + r[2]) / 2, 3) for r in inside
                 if r[2] - r[0] < 1.2 and 4 < r[3] - r[1] < 7.5 and abs(r[3] - (bottom + 0.41)) < 0.2})
    return axis, yt, xt, bottom


def _widen(p, res):
    p["lo"] -= res
    p["hi"] += res
    return p


def read(fig):
    rects = _rects(fig)
    groups = {}
    for panel, (xr, yvals, xlabels) in PANELS.items():
        axis, yt, xt, bottom = _panel_axes(rects, xr, len(yvals))
        if len(xt) != len(xlabels):
            raise ValueError(f"{panel}: expected {len(xlabels)} x ticks, found {xt}")
        cal = calibrate([(y, v) for y, v in zip(yt, yvals)])
        res = cal.residual
        top = axis[1] - 1  # the legend markers sit above the plot box
        for colour, name in GROUP_NAMES.items():
            for lab in xlabels:
                groups[f"{panel}, {name}, {lab}"] = {"points": [], "countable": True, "bar": {}}
            for d in fig.drawings():
                r = d["rect"]
                if not _close(d.get("fill"), colour) or r.width > 8 or r.height > 8:
                    continue
                cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
                if not (xr[0] <= cx <= xr[1] and top <= cy <= bottom + 3):
                    continue
                k = min(range(len(xt)), key=lambda i: abs(xt[i] - cx))
                side_ok = cx < xt[k] if colour == GREY else cx > xt[k]
                if not side_ok:
                    raise ValueError(f"{panel}: {name} marker at ({cx:.2f}, {cy:.2f}) on the wrong side of its tick")
                groups[f"{panel}, {name}, {xlabels[k]}"]["points"].append(
                    _widen(point(cal, cy, VECTOR_UNCERTAINTY_PT, (cx, cy)), res))
        # mean bars: black rectangles about 2.2 pt tall and ≥ 10 pt wide
        for r in rects:
            w, h = r[2] - r[0], r[3] - r[1]
            if not (xr[0] <= r[0] <= xr[1] and 1.8 < h < 2.6 and w > 10):
                continue
            cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
            k = min(range(len(xt)), key=lambda i: abs(xt[i] - cx))
            name = "Control" if cx < xt[k] else "aOBB"
            g = groups[f"{panel}, {name}, {xlabels[k]}"]["bar"]
            if "mean" in g:
                raise ValueError(f"{panel}: two mean bars for {name}, {xlabels[k]}")
            p = _widen(point(cal, cy, VECTOR_UNCERTAINTY_PT, (cx, cy)), res)
            g["mean"] = [p["value"], p["lo"], p["hi"]]
    for label, g in groups.items():
        g["points"].sort(key=lambda p: (p["at"][0], p["at"][1]))
        if "mean" not in g["bar"]:
            raise ValueError(f"no mean bar for {label}")
    return {"groups": groups}
