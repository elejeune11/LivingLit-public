"""Supplement Fig. I E (s001 PDF p. 15): DNMT3A protein normalized to ERK1/2, Western blot quantification.

Vector panel. Each EHT is a grey filled circle (a 4-curve path, ~3.2 pt across, drawn once filled and once
stroked; only the filled copy is used). Each plotted group has a dashed grey mean line (short ~1.6 pt
segments); there is no SEM bar (n=2). The DNMT3A-/- column holds no marker, only the printed text
"No band detected" over a black bracket, so it gives no reading.

The y axis (0.00-0.05) is calibrated from its six black tick lines (4.5 pt, left of the axis line) paired
with the nearest numeric label. Groups are assigned by the x-axis tick lines: each category label is set
at 45 degrees and ends (upper right) just right of its tick, so a tick takes the label whose right edge is
nearest.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

GREY = (0.502, 0.502, 0.502)
BLACK = (0.0, 0.0, 0.0)
LABELS = {"control": "iso", "+/-": "het", "-/-": "ko"}   # last word of each rotated label


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _axes(fig):
    ylines, xticks = [], []
    for d in fig.drawings():
        r = d["rect"]
        if not (_is(d.get("color"), BLACK) and d.get("fill") is None):
            continue
        if r.height < 0.01 and 4.3 < r.width < 4.7:
            ylines.append((round(r.y0, 3), r.x0))
        elif r.width < 0.01 and 4.0 < r.height < 4.8 and r.y0 > 515:
            xticks.append(round(r.x0, 3))
    ylines = sorted(set(ylines))
    labels = fig.tick_marks("y", near=ylines[0][1] - 12, tol=8)
    marks = []
    for y, _ in ylines:
        pos, v = min(labels, key=lambda m: abs(m[0] - y))
        assert abs(pos - y) < 3, (y, pos)
        marks.append((y, v))
    assert len(marks) == 6, marks
    xticks = sorted(set(xticks))
    assert len(xticks) == 3, xticks
    # rotated category labels: right edge of the word naming each group
    ends = {LABELS[w[4]]: w[2] for w in fig.words() if w[4] in LABELS}
    assert len(ends) == 3, ends
    centres = {}
    for x in xticks:
        g = min(ends, key=lambda k: abs(ends[k] - x))
        assert abs(ends[g] - x) < 8 and g not in centres, (x, ends)
        centres[g] = x
    return calibrate(marks), centres


def read(fig):
    cal, centres = _axes(fig)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)

    def label_of(x):
        g = min(centres, key=lambda k: abs(centres[k] - x))
        return g if abs(centres[g] - x) < 12 else None

    pts = {g: set() for g in centres}
    means = {g: set() for g in centres}
    for d in fig.drawings():
        r = d["rect"]
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if d.get("type") == "f" and _is(d.get("fill"), GREY) and 2.5 < r.width < 4 and 2.5 < r.height < 4:
            g = label_of(cx)
            if g:
                pts[g].add((round(cx, 3), round(cy, 3)))
        elif d.get("type") == "s" and _is(d.get("color"), GREY) and r.height < 0.01 and 1.0 < r.width < 1.8:
            g = label_of(cx)
            if g:
                means[g].add(round(r.y0, 3))
    out = {}
    for g in centres:
        if not pts[g] and not means[g]:
            continue        # DNMT3A-/-: "No band detected", nothing plotted
        ps = sorted(pts[g], key=lambda p: (p[1], p[0]))
        grp = {"points": [point(cal, y, unc, (x, y)) for x, y in ps], "countable": True, "bar": {}}
        if means[g]:
            assert len(means[g]) == 1, (g, means[g])
            y = next(iter(means[g]))
            m = point(cal, y, unc, (centres[g], y))
            grp["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
        out[g] = grp
    return {"groups": out}
