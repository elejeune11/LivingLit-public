"""Supplement Fig. I F (s001 PDF p. 15): global DNA methylation (% methylated Cs), RRBS, wild type vs DNMT3A-/-.

Vector panel. Each sample is a filled circle (a 4-curve path, ~4.7 pt across, drawn once filled and once
stroked; only the filled copy is used): black for wild type, blue for DNMT3A-/-. Each group has a mean
line of contiguous short segments (~1.6 pt, same colour) and an SEM bar with two caps (~10.3 pt lines).
A long black dashed line (4.7 pt dashes) runs across the whole plot at the wild-type mean level; it is
ignored.

The y axis is broken: a lower segment 0-60 (ticks 0, 20, 40, 60) and an upper segment 65-75 (ticks 65,
70, 75), separated by two axis-break caps (~5.3 pt black lines). Each segment is calibrated on its own
from its black tick lines (4.5 pt, left of the axis line) paired with the nearest numeric label; a
position is converted with the segment it lies in (split midway between the break caps). Every marker of
this panel lies on the upper segment. Groups are assigned by the two x-axis tick lines, each taking the
rotated category label whose right edge is nearest ("Wild-type", "-/-").
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLACK = (0.0, 0.0, 0.0)
BLUE = (0.341, 0.341, 0.977)
LABELS = {"Wild-type": "wt", "-/-": "ko"}
COLOUR = {"wt": BLACK, "ko": BLUE}


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _axis(fig):
    ticks, breaks, xticks = set(), set(), set()
    for d in fig.drawings():
        r = d["rect"]
        if not (_is(d.get("color"), BLACK) and d.get("fill") is None and d.get("type") == "s"):
            continue
        if r.height < 0.01 and 4.3 < r.width < 4.7 and not d.get("dashes", "[] 0").startswith("[ "):
            ticks.add((round(r.y0, 3), round(r.x0, 3)))
        elif r.height < 0.01 and 5.0 < r.width < 5.6:
            breaks.add(round(r.y0, 3))
        elif r.width < 0.01 and 4.0 < r.height < 4.8:
            xticks.add(round(r.x0, 3))
    # the long dashed reference line is also cut into 4.7 pt pieces; tick lines start left of the axis line
    tick_x0 = min(x for _, x in ticks)
    ys = sorted(y for y, x in ticks if abs(x - tick_x0) < 0.05)
    labels = fig.tick_marks("y", near=tick_x0 - 8, tol=8)
    marks = []
    for y in ys:
        pos, v = min(labels, key=lambda m: abs(m[0] - y))
        assert abs(pos - y) < 3, (y, pos)
        marks.append((y, v))
    lower = [m for m in marks if m[1] <= 60]
    upper = [m for m in marks if m[1] >= 65]
    assert len(lower) == 4 and len(upper) == 3, marks
    assert len(breaks) == 2, breaks
    xticks = sorted(xticks)
    assert len(xticks) == 2, xticks
    ends = {LABELS[w[4]]: w[2] for w in fig.words() if w[4] in LABELS}
    assert len(ends) == 2, ends
    centres = {}
    for x in xticks:
        g = min(ends, key=lambda k: abs(ends[k] - x))
        assert abs(ends[g] - x) < 8 and g not in centres, (x, ends)
        centres[g] = x
    return calibrate(lower), calibrate(upper), sum(breaks) / 2, centres


def read(fig):
    cal_lo, cal_hi, split, centres = _axis(fig)
    axis_y = -cal_lo.intercept / cal_lo.slope        # page y of value 0: the x-axis line (black, cut like a mean line)

    def conv(y, at):
        cal = cal_hi if y < split else cal_lo
        return point(cal, y, VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope), at)

    def label_of(x):
        g = min(centres, key=lambda k: abs(centres[k] - x))
        return g if abs(centres[g] - x) < 10 else None

    pts = {g: set() for g in centres}
    means = {g: set() for g in centres}
    caps = {g: set() for g in centres}
    for d in fig.drawings():
        r = d["rect"]
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        g = label_of(cx)
        if g is None:
            continue
        if d.get("type") == "f" and _is(d.get("fill"), COLOUR[g]) and 4 < r.width < 5.5 and 4 < r.height < 5.5:
            pts[g].add((round(cx, 3), round(cy, 3)))
        elif d.get("type") == "s" and _is(d.get("color"), COLOUR[g]) and r.height < 0.01 \
                and not d.get("dashes", "[] 0").startswith("[ "):
            if 1.4 < r.width < 1.75 and r.y0 < axis_y - 1:   # a segment of the mean line (not the x axis)
                means[g].add(round(r.y0, 3))
            elif 9.5 < r.width < 11.0:               # an SEM cap
                caps[g].add(round(r.y0, 3))
    out = {}
    for g in centres:
        ps = sorted(pts[g], key=lambda p: (p[1], p[0]))
        grp = {"points": [conv(y, (x, y)) for x, y in ps], "countable": True, "bar": {}}
        assert len(means[g]) == 1, (g, means[g])
        y = next(iter(means[g]))
        m = conv(y, (centres[g], y))
        grp["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
        if caps[g]:
            y = min(caps[g])                         # topmost cap = upper end of the SEM bar
            e = conv(y, (centres[g], y))
            grp["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
        out[g] = grp
    return {"groups": out}
