"""Fig. S3C (SI p. 4): pillar force–displacement coefficient for four milliPillar batches.

Vector scatter: one small closed path per pillar (circles, squares, triangles, inverted
triangles), a thin filled rectangle per batch at the median of its points (the legend does
not say; it matches the median, not the mean, in all four batches), no error bars. The y axis is
calibrated from its tick rectangles, each matched to the nearest numeric tick label.
A marker's position is the centre of its bounding box.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point


def _y_axis(fig):
    labels = [(p, v) for p, v in fig.tick_marks("y") if v in (0, 1, 2, 3)]
    label_x = min(w[2] for w in fig.words() if w[4] in ("0", "1", "2", "3"))
    ticks = []
    for d in fig.drawings():
        for it in d["items"]:
            if it[0] == "re":
                r = it[1]
                if r.height < 2 and r.width < 6 and r.x0 >= label_x:  # short horizontal tick beside the labels
                    ticks.append((r.y0 + r.y1) / 2)
    marks = []
    for pos, v in labels:
        t = min(ticks, key=lambda y: abs(y - pos))
        if abs(t - pos) < 2:
            marks.append((t, v))
    return calibrate(marks), max(ticks)


def read(fig):
    cal, y_zero = _y_axis(fig)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)
    words = fig.words()
    centres = {}
    for i, w in enumerate(words):
        if w[4] == "Batch" and i + 1 < len(words):
            centres[f"Batch {words[i + 1][4]}"] = (w[0] + words[i + 1][2]) / 2
    groups = {lab: {"points": [], "countable": True, "bar": {}} for lab in centres}

    def batch(x):
        return min(centres, key=lambda k: abs(centres[k] - x))

    for d in fig.drawings():
        r = d["rect"]
        if r.y1 >= y_zero or d.get("fill") is None:
            continue
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if 2.5 < r.width < 5 and 2.5 < r.height < 5:  # a marker
            groups[batch(cx)]["points"].append(point(cal, cy, unc, (cx, cy)))
        elif 20 < r.width < 30 and r.height < 2:  # the centre line: it sits at the median of the points, not their mean
            p = point(cal, cy, unc, (cx, cy))
            groups[batch(cx)]["bar"]["median"] = [p["value"], p["lo"], p["hi"]]
    for g in groups.values():
        g["points"].sort(key=lambda p: (p["at"][1], p["at"][0]))
    return {"groups": groups}
