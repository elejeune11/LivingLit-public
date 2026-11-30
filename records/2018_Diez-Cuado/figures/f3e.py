"""Fig. 3E: % EdU+, alpha-actinin+ cells per miRNA mimic, siControl vs siYAP, one line per miRNA.

Vector panel. Each miRNA is a straight line from its siControl marker to its siYAP marker; green lines
(stroke 0.37,0.73,0.28, filled markers) are miRNAs whose effect siYAP blocked (p<0.05), grey lines
(stroke 0.58, open markers) are those it did not (p>0.05). Points are the line ends (each checked
against a marker centre). Within one colour, point i of siControl and point i of siYAP are the two
ends of the same line, so the pairing is kept by index (lines sorted by their siControl end).
The y axis is calibrated on the black tick lines next to the printed labels 100, 60 and 20.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

GREEN = (0.37, 0.73, 0.28)
GREY = (0.58, 0.58, 0.58)
BLACK = (0.01, 0.02, 0.02)
X_AXIS_MAX = 330  # the y axis and its ticks sit left of the first column of markers


def _same(a, b, tol=0.02):
    return a is not None and len(a) == 3 and max(abs(x - y) for x, y in zip(a, b)) < tol


def _calibration(fig):
    labels = [(y, v) for y, v in fig.tick_marks("y") if v in (100.0, 60.0, 20.0)]
    ticks = []
    for d in fig.drawings():
        if d["type"] == "s" and _same(d.get("color"), BLACK) and len(d["items"]) == 1 and d["items"][0][0] == "l":
            p, q = d["items"][0][1], d["items"][0][2]
            if abs(p.y - q.y) < 0.01 and 0.5 < abs(p.x - q.x) < 3 and max(p.x, q.x) < X_AXIS_MAX:
                ticks.append(p.y)
    marks = []
    for y, v in labels:
        near = [t for t in ticks if abs(t - y) < 2.0]
        if len(near) != 1:
            raise ValueError(f"tick for label {v} not found uniquely ({near})")
        marks.append((near[0], v))
    if len(marks) != 3:
        raise ValueError(f"expected 3 labelled ticks, got {marks}")
    return calibrate(marks)


def _markers(fig, colour):
    out = []
    for d in fig.drawings():
        if not d["items"] or not all(i[0] == "c" for i in d["items"]):
            continue
        r = d["rect"]
        if r.width > 1.2 or r.height > 1.2:  # legend markers are ~2 pt
            continue
        if _same(d.get("fill"), colour) or (d.get("fill") is None and _same(d.get("color"), colour)):
            out.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
    return out


def _lines(fig, colour):
    segs = []
    for d in fig.drawings():
        if d["type"] == "s" and _same(d.get("color"), colour) and d["items"] and all(i[0] == "l" for i in d["items"]):
            for it in d["items"]:
                a, b = it[1], it[2]
                if abs(a.x - b.x) > 20:  # a data line spans the two columns; the legend line is ~10 pt
                    left, right = (a, b) if a.x < b.x else (b, a)
                    segs.append(((left.x, left.y), (right.x, right.y)))
    return segs


def read(fig):
    cal = _calibration(fig)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    groups = {}
    for tag, colour in (("p<0.05", GREEN), ("p>0.05", GREY)):
        marks = _markers(fig, colour)
        segs = sorted(_lines(fig, colour), key=lambda s: (s[0][1], s[1][1]))
        ctrl, yap = [], []
        for left, right in segs:
            for end in (left, right):
                if not any(abs(mx - end[0]) < 0.3 and abs(my - end[1]) < 0.3 for mx, my in marks):
                    raise ValueError(f"{tag}: line end {end} has no marker")
            ctrl.append(point(cal, left[1], unc, left))
            yap.append(point(cal, right[1], unc, right))
        if len(marks) != 2 * len(segs):
            raise ValueError(f"{tag}: {len(marks)} markers for {len(segs)} lines")
        groups[f"siControl {tag}"] = {"points": ctrl, "countable": True}
        groups[f"siYAP {tag}"] = {"points": yap, "countable": True}
    return {"groups": groups}
