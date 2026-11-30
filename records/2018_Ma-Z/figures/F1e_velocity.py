"""Fig. 1e: maximum contraction velocity (µm s−1) of WT microtissues on 5 µm (blue) and 10 µm (red) fibre
matrices at days 5, 10, 15, 20. Vector box plots (min, max, median, 25th/75th percentiles) with every
microtissue drawn as a filled circle (n = 6 per box)."""
from livinglit.figures.source import calibrate, point

BLUE, RED = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
DAYS = (5, 10, 15, 20)


def _same(c, ref, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _y_calibration(fig):
    """Tick lines of the y axis matched to their numeric labels (labels sit left of the axis line)."""
    labels = [(y, v) for y, v in fig.tick_marks("y") if v in (0, 5, 10, 15, 20, 25)]
    words = {(round((w[1] + w[3]) / 2, 2)): w for w in fig.words()}
    label_right = []
    for y, v in labels:
        w = words[round(y, 2)]
        if w[2] < 325:  # the y-axis labels, not the day labels underneath
            label_right.append((y, v, w[2]))
    # the y-axis path: one long vertical line plus short horizontal ticks
    ticks = []
    for d in fig.drawings():
        r = d["rect"]
        if r.height > 80 and r.width < 5:
            for it in d["items"]:
                if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01:
                    ticks.append(it[1].y)
    marks = []
    for y, v, _ in label_right:
        t = min(ticks, key=lambda ty: abs(ty - y))
        if abs(t - y) > 2.0:
            raise ValueError(f"no tick line for label {v}")
        marks.append((t, v))
    if len(marks) < 6:
        raise ValueError(f"expected 6 y ticks, found {marks}")
    return calibrate(marks)


def read(fig):
    cal = _y_calibration(fig)
    unc = 0.5 + cal.residual / abs(cal.slope)
    # boxes: one path per box, ending in the box rectangle; stroke colour gives the matrix
    boxes = []
    for d in fig.drawings():
        if d["items"] and d["items"][-1][0] == "re" and (_same(d.get("color"), BLUE) or _same(d.get("color"), RED)):
            boxes.append(d)
    if len(boxes) != 8:
        raise ValueError(f"expected 8 boxes, found {len(boxes)}")
    # filled circular markers (each is also drawn a second time as an outline; only the fill is used)
    marks = []
    for d in fig.drawings():
        r = d["rect"]
        if r.width < 3 and r.height < 3 and d.get("fill") is not None and all(i[0] == "c" for i in d["items"]):
            marks.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, d["fill"]))
    groups = {}
    for colour, fibre in ((BLUE, "5um"), (RED, "10um")):
        mine = sorted((b for b in boxes if _same(b["color"], colour)), key=lambda b: b["rect"].x0)
        for day, b in zip(DAYS, mine):
            r = b["rect"]
            cx = (r.x0 + r.x1) / 2
            rect = b["items"][-1][1]
            hlines = [it for it in b["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01]
            median_y = [it[1].y for it in hlines if abs(it[2].x - it[1].x) > 0.8 * rect.width][0]
            caps = sorted(it[1].y for it in hlines if abs(it[2].x - it[1].x) < 0.8 * rect.width)
            pts = sorted((m for m in marks if _same(m[2], colour) and abs(m[0] - cx) < 6), key=lambda m: m[1])
            label = f"{fibre}_d{day}"

            def iv(y):
                p = point(cal, y, unc, (cx, y))
                return [p["value"], p["lo"], p["hi"]]
            groups[label] = {
                "points": [point(cal, y, unc, (x, y)) for x, y, _ in pts],
                "countable": True,
                "bar": {"median": iv(median_y), "q1": iv(rect.y1), "q3": iv(rect.y0),
                        "whisker_lo": iv(caps[-1]), "whisker_hi": iv(caps[0])},
            }
    return {"groups": groups}
