"""Fig. 5e: spontaneous contraction frequency (Hz) of parallel aligned sheets, before (Parallel) and after
isoproterenol (Isoprot.).

Vector panel without a text layer (labels are glyph paths), so the y tick values are the printed labels,
written here: 0.0, 0.5, 1.0, 1.5. The y axis is calibrated from the four tick-mark rectangles on the left
axis line (centres). Markers are filled square objects, one per sample: green = Parallel, black =
Isoprot.; each is its own object (an outline is drawn on top as a separate path and ignored), so
markers are counted. Each marker belongs to the nearest x tick (Parallel left, Isoprot. right).
The open bar is the mean (legend: mean ± SD); its value is the centre line of the bar's top edge.
The error bar's upper cap (centre line) is the upper end of the SD bar.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

GREEN = (0.16, 0.70, 0.29)
BLACK = (0.01, 0.02, 0.02)
Y_LABELS = [0.0, 0.5, 1.0, 1.5]  # printed, bottom to top
X_LABELS = ["Parallel", "Isoprot."]  # printed, left to right
COLOUR_OF = {"Parallel": GREEN, "Isoprot.": BLACK}


def _close(c, ref, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, ref)) < tol


def _black_rects(fig):
    out = []
    for d in fig.drawings():
        if not _close(d.get("fill"), BLACK):
            continue
        for it in d["items"]:
            if it[0] == "re":
                r = it[1]
                out.append((r.x0, r.y0, r.x1, r.y1))
    return out


def _widen(p, res):
    p["lo"] -= res
    p["hi"] += res
    return p


def read(fig):
    rects = _black_rects(fig)
    # left y axis: the leftmost tall thin rectangle
    axis = min((r for r in rects if r[3] - r[1] > 100 and r[2] - r[0] < 1.2), key=lambda r: r[0])
    yt = sorted({round((r[1] + r[3]) / 2, 3) for r in rects
                 if abs(r[0] - axis[0]) < 0.05 and 4 < r[2] - r[0] < 5 and r[3] - r[1] < 1.2}, reverse=True)
    if len(yt) != len(Y_LABELS):
        raise ValueError(f"expected {len(Y_LABELS)} y ticks, found {yt}")
    cal = calibrate(list(zip(yt, Y_LABELS)))
    res = cal.residual
    bottom = yt[0]
    # x ticks: thin vertical rectangles hanging up from the bottom axis line
    xt = sorted({round((r[0] + r[2]) / 2, 3) for r in rects
                 if r[2] - r[0] < 1.2 and 3 < r[3] - r[1] < 6 and abs(r[3] - (bottom + 0.41)) < 0.2})
    if len(xt) != len(X_LABELS):
        raise ValueError(f"expected {len(X_LABELS)} x ticks, found {xt}")

    def nearest(cx):
        return X_LABELS[min(range(len(xt)), key=lambda i: abs(xt[i] - cx))]

    groups = {lab: {"points": [], "countable": True, "bar": {}} for lab in X_LABELS}
    # markers: single filled square objects about 5.3 pt wide
    for d in fig.drawings():
        if len(d["items"]) != 1 or d["items"][0][0] != "re":
            continue
        r = d["rect"]
        if not (4.5 < r.width < 6 and 4.5 < r.height < 6):
            continue
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        lab = nearest(cx)
        if not _close(d.get("fill"), COLOUR_OF[lab]):
            raise ValueError(f"marker at ({cx:.2f}, {cy:.2f}) has fill {d.get('fill')}, not the colour of {lab}")
        groups[lab]["points"].append(_widen(point(cal, cy, VECTOR_UNCERTAINTY_PT, (cx, cy)), res))
    # mean: top edge of each open bar (a filled ring path); centre line between outer and inner edge
    for d in fig.drawings():
        r = d["rect"]
        if not (_close(d.get("fill"), BLACK) and r.width > 25 and r.height > 50
                and abs(r.y1 - (bottom + 0.29)) < 0.2 and all(it[0] == "l" for it in d["items"])):
            continue
        ys = sorted({round(p.y, 3) for it in d["items"] for p in it[1:3]})
        outer, inner = ys[0], ys[1]
        cy = (outer + inner) / 2
        cx = (r.x0 + r.x1) / 2
        lab = nearest(cx)
        if "mean" in groups[lab]["bar"]:
            raise ValueError(f"two bars for {lab}")
        p = _widen(point(cal, cy, VECTOR_UNCERTAINTY_PT, (cx, cy)), res)
        groups[lab]["bar"]["mean"] = [p["value"], p["lo"], p["hi"]]
    # error caps: horizontal black rectangles about 15 pt wide, 0.8 pt tall; the upper one is the SD end
    caps = {lab: [] for lab in X_LABELS}
    for r in rects:
        w, h = r[2] - r[0], r[3] - r[1]
        if 12 < w < 18 and h < 1.2:
            cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
            caps[nearest(cx)].append((cx, cy))
    for lab, cs in caps.items():
        if len(cs) != 2:
            raise ValueError(f"{lab}: expected 2 error caps, found {cs}")
        cx, cy = min(cs, key=lambda c: c[1])
        p = _widen(point(cal, cy, VECTOR_UNCERTAINTY_PT, (cx, cy)), res)
        groups[lab]["bar"]["error"] = [p["value"], p["lo"], p["hi"]]
    for lab, g in groups.items():
        g["points"].sort(key=lambda p: (p["at"][0], p["at"][1]))
        if "mean" not in g["bar"]:
            raise ValueError(f"no mean bar for {lab}")
    return {"groups": groups}
