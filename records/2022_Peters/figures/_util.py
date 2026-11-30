"""Helpers for 2022_Peters vector bar-and-dot panels (this paper's own; not shared code).

Tick labels in these panels are outlined glyphs, not text, so the y axis is calibrated from the
tick-mark lines themselves, given the printed first label and step (read off the panel).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point


def _grey(c, level=0.48, tol=0.05):
    return c is not None and all(abs(a - level) <= tol for a in c)


def y_ticks(fig, axis_x, first, step):
    """Short horizontal tick lines ending at the y axis (x = axis_x), bottom to top, as (y, value)."""
    ys = []
    for d in fig.drawings():
        r = d["rect"]
        if d.get("fill") is None and r.height < 0.01 and 2.5 < r.width < 4.5 and abs(r.x1 - axis_x) < 0.2:
            ys.append(round((r.y0 + r.y1) / 2, 3))
    ys = sorted(set(ys), reverse=True)
    if len(ys) < 2:
        raise ValueError("fewer than two y ticks found")
    return [(y, first + i * step) for i, y in enumerate(ys)]


def bars(fig, colours):
    """Filled bar rectangles, by label: colours maps label -> RGB (0–1) of the bar fill."""
    out = {}
    for d in fig.drawings():
        f, r = d.get("fill"), d["rect"]
        if f is None or r.width < 8 or r.height < 1:
            continue
        for label, rgb in colours.items():
            if max(abs(a - b) for a, b in zip(f, rgb)) < 0.05:
                out[label] = (r.x0, r.x1, r.y0)
    return out


def error_top(fig, x_centre):
    """Upper end (smallest page y) of the vertical error-bar line(s) at a bar's centre.

    Some panels draw the bar as one line, others as two segments meeting at the mean; the top is
    the smallest y0 of the thin vertical lines at the centre.
    """
    tops = [d["rect"].y0 for d in fig.drawings()
            if d.get("fill") is None and d["rect"].width < 0.01 and d["rect"].height > 0.5
            and abs(d["rect"].x0 - x_centre) < 0.2 and d.get("width", 1) < 0.7]
    if not 1 <= len(tops) <= 2:
        raise ValueError(f"expected one error bar (one or two segments) at x={x_centre:.2f}, found {len(tops)}")
    return min(tops)


def dots(fig, grey=0.48):
    """Centres of the open grey circular markers (stroke only, about 2.3–2.7 pt across); grey is the stroke level."""
    out = []
    for d in fig.drawings():
        r = d["rect"]
        if d.get("fill") is None and _grey(d.get("color"), grey) and 1.8 < r.width < 3 and 1.8 < r.height < 3 \
                and set(i[0] for i in d["items"]) == {"c"}:
            out.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    return out


def read_panel(fig, axis_x, first, step, colours, grey=0.48):
    cal = calibrate(y_ticks(fig, axis_x, first, step))
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    found = bars(fig, colours)
    if set(found) != set(colours):
        raise ValueError(f"bars found for {sorted(found)}, expected {sorted(colours)}")
    pts = dots(fig, grey)
    groups = {}
    for label, (x0, x1, top) in found.items():
        mine = sorted((p for p in pts if x0 - 0.1 <= p[0] <= x1 + 0.1), key=lambda p: (p[1], p[0]))
        mean = point(cal, top, unc, (0.5 * (x0 + x1), top))
        etop = error_top(fig, 0.5 * (x0 + x1))
        err = point(cal, etop, unc, (0.5 * (x0 + x1), etop))
        groups[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in mine],
            "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "error": [err["value"], err["lo"], err["hi"]]},
        }
    return {"groups": groups}
