"""Fig. 7H: fractional area change per animal, from the embedded image rendered at 300 dpi.

Day 7, hEHT and cell-free markers touch no other marker but some meet the mean line, cap or stem, so each is
located by one edge clear of them plus half the height of isolated markers of the same group. One hEHT triangle has
its base inside the mean line and its apex in the stem: it is placed by matching its visible row widths to the
isolated triangles. Basal markers touch each other: mean and error bar only.
"""
import numpy as np

from livinglit.figures.source import calibrate, point

PX = 0.6
MARKER_PX = 1.0

TICK_COLS = (66, 72)
TICKS = [((75, 88), 60), ((185, 198), 40), ((295, 308), 20), ((406, 418), 0)]

# (which edge, columns, rows bracketing the edge)
DAY7 = [("top", (247, 257), (185, 194)), ("top", (267, 277), (203, 211)), ("top", (287, 297), (230, 239)),
        ("top", (227, 237), (235, 245)), ("bottom", (247, 257), (258, 266)), ("bottom", (268, 277), (258, 266)),
        ("top", (247, 257), (270, 278)), ("bottom", (267, 277), (287, 296)), ("top", (267, 277), (335, 343)),
        ("top", (247, 257), (341, 349))]
DAY7_ALONE = [((247, 257), (185, 194), (199, 208)), ((267, 277), (203, 211), (216, 225)),
              ((267, 277), (335, 343), (348, 357)), ((247, 257), (341, 349), (354, 362))]
HEHT_ALONE = [(386, (132, 144), (144, 152)), (357, (237, 248), (249, 256)), (375, (249, 260), (260, 267)),
              (396, (249, 260), (260, 267)), (416, (232, 243), (243, 250)), (386, (183, 193), (194, 201))]
HEHT_MATCH = (386, (212, 219))  # centre column, rows showing the triangle's sides
# cell-free: centre column, columns used for the flat top, rows bracketing it
FREE = [(510, ((505, 516),), (148, 155)), (490, ((486, 495),), (209, 215)), (510, ((505, 508), (514, 516)), (225, 232)),
        (530, ((525, 536),), (225, 232)), (500, ((496, 504),), (242, 248)), (520, ((515, 526),), (253, 260)),
        (510, ((505, 516),), (275, 282))]
FREE_ALONE = [(FREE[0], (158, 168)), (FREE[5], (262, 273)), (FREE[6], (285, 295))]
# mean columns, mean rows, upper cap columns, upper cap rows
BARS = {"day7": ((218, 236), (263, 272), (241, 244), (247, 257)), "hEHT": ((346, 374), (217, 226), (367, 380), (200, 211)),
        "cellfree": ((470, 496), (231, 240), (519, 528), (215, 226))}


def dark(img):
    return (255 - img.astype(float).mean(axis=2)) / 255


def stroke(ink, xs, ys):
    """Darkness-weighted row of one horizontal stroke."""
    v = ink[ys[0]:ys[1], xs[0]:xs[1]].mean(axis=1)
    v = np.where(v < 0.15, 0, v)
    return ys[0] + float((v * np.arange(len(v))).sum() / v.sum())


def edge(ink, which, spans, ys):
    """Sub-pixel row where mean darkness crosses one half."""
    cols = np.concatenate([np.arange(*s) for s in spans])
    v = ink[ys[0]:ys[1]][:, cols].mean(axis=1)
    if which == "top":
        i = int(np.flatnonzero((v[:-1] < 0.5) & (v[1:] >= 0.5))[0])
    else:
        i = int(np.flatnonzero((v[:-1] >= 0.5) & (v[1:] < 0.5))[-1])
    return ys[0] + i + float((0.5 - v[i]) / (v[i + 1] - v[i]))


def tip(ink, cx, ys, first):
    rows = np.flatnonzero((ink[ys[0]:ys[1], cx - 2:cx + 3] > 0.5).any(axis=1))
    return ys[0] + int(rows[0] if first else rows[-1])


def widths(ink, cx, rows):
    return ink[rows[0]:rows[1], cx - 8:cx + 9].sum(axis=1)


def read(fig):
    img, s = fig.render(300)
    ink = dark(img)
    cal = calibrate([(stroke(ink, TICK_COLS, ys), v) for ys, v in TICKS])
    misfit = cal.residual / abs(cal.slope)

    def val(row, unc=PX):
        p = point(cal, row, unc + misfit, (0, 0))
        return [p["value"], p["lo"], p["hi"]]

    def pt(cx, row):
        return point(cal, row, MARKER_PX + misfit, fig.to_page(cx, row, s))

    groups = {}
    half = float(np.mean([edge(ink, "bottom", (xs,), b) - edge(ink, "top", (xs,), t) for xs, t, b in DAY7_ALONE])) / 2
    groups["day7"] = {"points": [pt((xs[0] + xs[1] - 1) / 2, edge(ink, w, (xs,), ys) + (half if w == "top" else -half))
                                 for w, xs, ys in DAY7]}

    bases = [edge(ink, "bottom", ((cx - 4, cx + 5),), b) for cx, _, b in HEHT_ALONE]
    h = float(np.mean([base - tip(ink, cx, a, True) for base, (cx, a, _) in zip(bases, HEHT_ALONE)])) / 2
    pts = [pt(cx, base - h) for base, (cx, _, _) in zip(bases, HEHT_ALONE)]
    # template: row width against height above the base, from the triangles on the same centre column
    height = np.arange(0.0, 14, 0.05)
    cx, rows = HEHT_MATCH
    template = np.mean([np.interp(base - height, np.arange(b[0] - 14, b[1] - 1), widths(ink, c, (b[0] - 14, b[1] - 1)))
                        for base, (c, _, b) in zip(bases, HEHT_ALONE) if c == cx], axis=0)
    w, ys = widths(ink, cx, rows), np.arange(*rows)
    cands = [c for c in np.arange(rows[1], rows[1] + 6, 0.05) if c - ys[-1] >= 0.5 and c - ys[0] <= 13.9]
    best = min(cands, key=lambda c: float(((np.interp(c - ys, height, template) - w) ** 2).sum()))
    pts.append(pt(cx, best - h))
    groups["hEHT"] = {"points": pts}

    h = float(np.mean([tip(ink, cx, a, False) - edge(ink, "top", spans, t) for (cx, spans, t), a in FREE_ALONE])) / 2
    groups["cellfree"] = {"points": [pt(cx, edge(ink, "top", spans, ys) + h) for cx, spans, ys in FREE]}

    for g, (mx, my, ex, ey) in BARS.items():
        groups[g]["countable"] = True
        groups[g]["bar"] = {"mean": val(stroke(ink, mx, my)), "error": val(stroke(ink, ex, ey))}

    # basal: the upper cap is clear only on its lower edge at its right end; half a cap's thickness (hEHT) is taken off
    thick = (edge(ink, "bottom", ((367, 380),), (204, 211)) - edge(ink, "top", ((367, 380),), (199, 206))) / 2
    cap = edge(ink, "bottom", ((152, 157),), (197, 204)) - thick
    groups["basal"] = {"points": [], "countable": False,
                       "bar": {"mean": val(stroke(ink, (97, 102), (201, 210))), "error": val(cap, MARKER_PX)}}
    return {"groups": groups}
