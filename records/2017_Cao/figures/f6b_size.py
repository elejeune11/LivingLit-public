"""Fig. 6B (p. 7): mRNA size (nt) of statistically different (unmatched) and not different (matched) genes.

Vector panel: one circle per gene (open = "Statistical Difference", filled = "No Difference"), a long horizontal
line at the group mean and an error bar with caps (spread not stated in the legend). The y axis is calibrated from
the tick lines matched to their printed labels (0 to 20000 nt).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point


def _segments(fig):
    """Single straight stroked lines in the panel: (x0, y0, x1, y1)."""
    out = []
    for d in fig.drawings():
        if len(d["items"]) == 1 and d["items"][0][0] == "l":
            r = d["rect"]
            out.append((r.x0, r.y0, r.x1, r.y1))
    return out


def read(fig):
    segs = _segments(fig)
    # y axis: vertical axis line and its short horizontal tick lines on the left
    axis = max((s for s in segs if abs(s[0] - s[2]) < 0.01), key=lambda s: s[3] - s[1])
    ax_x = axis[0]
    ticks_y = [s[1] for s in segs if abs(s[1] - s[3]) < 0.01 and abs(s[2] - ax_x) < 0.05 and s[2] - s[0] < 3]
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        try:
            v = float(t.replace(",", ""))
        except ValueError:
            continue
        if x1 < ax_x and x1 > ax_x - 10:  # tick labels just left of the axis
            yc = (y0 + y1) / 2
            ty = min(ticks_y, key=lambda y: abs(y - yc))
            if abs(ty - yc) < 2.5:
                marks.append((ty, v))
    cal = calibrate(marks)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    # x categories: tick lines below the x axis line
    xaxis = max((s for s in segs if abs(s[1] - s[3]) < 0.01), key=lambda s: s[2] - s[0])
    cats = sorted(s[0] for s in segs if abs(s[0] - s[2]) < 0.01 and abs(s[1] - xaxis[1]) < 0.05 and s[3] - s[1] < 3)
    names = {cats[0]: "unmatched", cats[1]: "matched"}  # left "Statistical Difference", right "No Difference"

    groups = {n: {"points": [], "countable": True, "bar": {}} for n in names.values()}
    fills = {n: set() for n in names.values()}
    for d in fig.drawings():
        r = d["rect"]
        if [i[0] for i in d["items"]] == ["c"] * 4 and 3 < r.width < 5 and 3 < r.height < 5:
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            c = min(cats, key=lambda x: abs(x - cx))
            fills[names[c]].add(d.get("fill") is not None)
            groups[names[c]]["points"].append(point(cal, cy, unc, (cx, cy)))
    if fills["unmatched"] != {False} or fills["matched"] != {True}:
        raise ValueError(f"marker fills do not separate the groups: {fills}")

    for c, n in names.items():
        # mean: the widest horizontal line centred on the category; error bar: vertical line on the category
        hor = [s for s in segs if abs(s[1] - s[3]) < 0.01 and abs((s[0] + s[2]) / 2 - c) < 0.1 and s[1] < xaxis[1] - 1]
        mean_y = max(hor, key=lambda s: s[2] - s[0])[1]
        vert = [s for s in segs if abs(s[0] - s[2]) < 0.01 and abs(s[0] - c) < 0.1 and s[3] < xaxis[1] - 1]
        top_y = min(s[1] for s in vert)
        for kind, y in (("mean", mean_y), ("error", top_y)):
            p = point(cal, y, unc, (c, y))
            groups[n]["bar"][kind] = [p["value"], p["lo"], p["hi"]]
    return {"groups": groups}
