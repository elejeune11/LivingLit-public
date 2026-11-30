"""Supplement Fig. V C (s001 PDF p. 19): relaxation time RT80% [s] at 2 Hz, wild type vs isogenic control.

Vector panel. Each EHT is a filled circle (a 4-curve path, ~3.2 pt across, drawn once filled and once
stroked; only the filled copy is used), coloured as in the legend at the top of the page: black wild type,
orange isogenic control. The dots are stacked in rows (a beeswarm on discrete RT80% values). Each group
has a dashed mean line (~1.6 pt segments at one height), a vertical SEM line and two ~10.3 pt SEM caps, in
the group's colour.

The y axis (0.00-0.20 s) is calibrated from its five black tick lines (4.5 pt, left of the axis line) paired
with the nearest numeric tick label. The x axis line (black, also drawn as ~1.6 pt segments) lies at the
0.00 tick and is excluded from the black mean line. Panel B (the averaged contraction peak) is not read: it
is a mean curve, not points.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

COLOURS = {"wt": (0.0, 0.0, 0.0), "iso": (1.0, 0.502, 0.0)}


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _hlines(fig, rgb, lo, hi):
    return [d for d in fig.drawings()
            if d.get("type") == "s" and _is(d.get("color"), rgb)
            and d["rect"].height < 0.01 and lo < d["rect"].width < hi]


def _axis(fig):
    ticks = sorted(set(round(d["rect"].y0, 3) for d in _hlines(fig, (0, 0, 0), 4.3, 4.7)))
    tick_x0 = min(d["rect"].x0 for d in _hlines(fig, (0, 0, 0), 4.3, 4.7))
    labels = fig.tick_marks("y", near=tick_x0 - 12, tol=12)
    marks = []
    for y in ticks:
        pos, v = min(labels, key=lambda m: abs(m[0] - y))
        if abs(pos - y) < 3:
            marks.append((y, v))
    assert len(marks) == 5, marks
    return calibrate(marks), max(ticks)


def read(fig):
    cal, x_axis = _axis(fig)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)

    def conv(y, at):
        return point(cal, y, unc, at)

    out = {}
    for g, rgb in COLOURS.items():
        pts = sorted(set(
            (round((d["rect"].x0 + d["rect"].x1) / 2, 3), round((d["rect"].y0 + d["rect"].y1) / 2, 3))
            for d in fig.drawings()
            if d.get("type") == "f" and _is(d.get("fill"), rgb)
            and 2.5 < d["rect"].width < 4 and 2.5 < d["rect"].height < 4), key=lambda p: (p[1], p[0]))
        if not pts:
            continue
        x_c = sum(p[0] for p in pts) / len(pts)
        means = set(round(d["rect"].y0, 3) for d in _hlines(fig, rgb, 1.4, 1.8)
                    if d["rect"].y0 < x_axis - 0.05)
        caps = set(round(d["rect"].y0, 3) for d in _hlines(fig, rgb, 9.5, 11.0))
        grp = {"points": [conv(y, (x, y)) for x, y in pts], "countable": True, "bar": {}}
        assert len(means) == 1, (g, means)
        y = next(iter(means))
        m = conv(y, (x_c, y))
        grp["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
        assert len(caps) == 2, (g, caps)
        y = min(caps)                      # topmost cap = upper end of the SEM bar
        e = conv(y, (x_c, y))
        grp["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
        out[g] = grp
    return {"groups": out}
