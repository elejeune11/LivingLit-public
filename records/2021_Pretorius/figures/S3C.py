"""Supplementary Figure 3C (Data Sheet 1, p. 3): fibrin relative expression (A.U), week 1 and week 4.

Vector panel. Two bars (Week 1, Week 4), each with one error bar and its n = 4 samples as filled markers
(week 1 round, week 4 square). The y axis is broken: a lower segment with ticks 0, 500, 1000 and an upper segment
with ticks 20000-35000, drawn as two separate axis paths. Each segment is calibrated from its own tick rects, matched
in order to the numeric labels beside them; a point is read on the segment whose axis line spans it. The bar end is
where the error bar's two vertical strokes meet; the error value is the upper cap.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point


def _segments(fig):
    """Each y-axis segment: (top, bottom of its axis line, calibration from its tick rects and labels)."""
    labels = sorted(((y0 + y1) / 2, float(t)) for x0, y0, x1, y1, t in fig.words() if t.isdigit() and x1 < 402)
    segs = []
    for d in fig.drawings():
        r = d["rect"]
        if not (r.width < 8 and r.height > 30):
            continue
        ticks = sorted((it[1].y0 + it[1].y1) / 2 for it in d["items"] if it[0] == "re" and it[1].height < 1.5)
        lines = [it for it in d["items"] if it[0] == "l" and abs(it[1].x - it[2].x) < 0.01]
        line = max(lines, key=lambda it: abs(it[1].y - it[2].y))
        top, bottom = sorted((line[1].y, line[2].y))
        marks = []
        for t in ticks:
            y, v = min(labels, key=lambda lv: abs(lv[0] - t))
            assert abs(y - t) < 1.0, (t, y)
            marks.append((t, v))
        segs.append((top, bottom, calibrate(marks)))
    assert len(segs) == 2, len(segs)
    return segs


def read(fig):
    segs = _segments(fig)

    def seg(y):
        hits = [s for s in segs if s[0] - 2 <= y <= s[1] + 2]
        assert len(hits) == 1, y
        return hits[0][2]

    def pt(y, x):
        cal = seg(y)
        p = point(cal, y, VECTOR_UNCERTAINTY_PT, (x, y))
        p["lo"] -= cal.residual
        p["hi"] += cal.residual
        return p

    def iv(y):
        p = pt(y, 0)
        return [p["value"], p["lo"], p["hi"]]

    draw = fig.drawings()
    # error bars: vertical stroked segments; two per bar, meeting at the bar end; caps are horizontal strokes
    vert = [d for d in draw if d["type"] == "s" and d["rect"].width < 0.01 and d["rect"].height > 0.5]
    caps = [d for d in draw if d["type"] == "s" and d["rect"].height < 0.01 and d["rect"].width > 5]
    xs = sorted(set(round(d["rect"].x0, 2) for d in vert))
    assert len(xs) == 2, xs
    labels = {0: "Week 1", 1: "Week 4"}
    # markers: small filled-and-stroked shapes
    marks = [d for d in draw if d["type"] == "fs" and d["rect"].width < 5 and d["rect"].height < 5]
    out = {}
    for i, x in enumerate(xs):
        v = sorted((d for d in vert if abs(d["rect"].x0 - x) < 0.01), key=lambda d: d["rect"].y0)
        assert len(v) == 2
        end = v[0]["rect"].y1
        assert abs(end - v[1]["rect"].y0) < 0.01
        c = sorted((d["rect"].y0 for d in caps if d["rect"].x0 < x < d["rect"].x1))
        assert len(c) == 2, c
        pts = [((d["rect"].x0 + d["rect"].x1) / 2, (d["rect"].y0 + d["rect"].y1) / 2) for d in marks
               if abs((d["rect"].x0 + d["rect"].x1) / 2 - x) < 8]
        pts.sort(key=lambda p: (p[1], p[0]))
        out[labels[i]] = {
            "points": [pt(y, px) for px, y in pts],
            "countable": True,
            "bar": {"mean": iv(end), "error": iv(c[0])},
        }
    return {"groups": out}
