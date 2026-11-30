"""Fig. 7G: global circumferential strain per animal, from the embedded image rendered at 300 dpi.

Day 7, hEHT and cell-free markers touch no other marker but some meet the mean line, cap or stem, so each is
located by one edge clear of them plus half the height of isolated markers of the same group. Two cell-free
triangles have their base inside a cap: they are placed by matching their visible row widths to the isolated
triangles. Basal markers touch each other: mean and error bar only.
"""
import numpy as np

from livinglit.figures.source import calibrate, point

PX = 0.6
MARKER_PX = 1.0

TICK_COLS = (95, 102)
TICKS = [((75, 89), 40), ((158, 171), 30), ((240, 253), 20), ((322, 336), 10), ((404, 418), 0)]

# (which edge, columns, rows bracketing the edge)
DAY7 = [("top", (286, 298), (220, 230)), ("top", (256, 268), (265, 275)), ("top", (316, 328), (265, 275)),
        ("top", (276, 288), (274, 284)), ("top", (296, 308), (273, 283)), ("bottom", (276, 288), (314, 322)),
        ("bottom", (296, 308), (322, 332)), ("top", (266, 278), (326, 336)), ("top", (306, 318), (334, 344)),
        ("top", (286, 298), (340, 350))]
HEHT = [(415, (176, 186)), (427, (249, 256)), (405, (260, 267)), (395, (277, 284)), (435, (277, 284)),
        (415, (282, 290)), (415, (317, 327))]
FREE_TOP = [(539, (200, 208)), (519, (243, 250)), (559, (253, 260)), (549, (305, 312)), (539, (327, 334))]
FREE_MATCH = [(539, (266, 270)), (529, (299, 308))]  # centre column, rows showing the triangle's sides
BARS = {"day7": ((318, 330), (296, 309), (310, 313), (284, 296)), "hEHT": ((440, 448), (253, 266), (395, 405), (237, 250)),
        "cellfree": ((570, 575), (273, 286), (522, 534), (257, 270))}


def dark(img):
    return (255 - img.astype(float).mean(axis=2)) / 255


def stroke(ink, xs, ys):
    """Darkness-weighted row of one horizontal stroke."""
    v = ink[ys[0]:ys[1], xs[0]:xs[1]].mean(axis=1)
    v = np.where(v < 0.15, 0, v)
    return ys[0] + float((v * np.arange(len(v))).sum() / v.sum())


def edge(ink, which, xs, ys):
    """Sub-pixel row where mean darkness crosses one half."""
    v = ink[ys[0]:ys[1], xs[0]:xs[1]].mean(axis=1)
    if which == "top":
        i = int(np.flatnonzero((v[:-1] < 0.5) & (v[1:] >= 0.5))[0])
    else:
        i = int(np.flatnonzero((v[:-1] >= 0.5) & (v[1:] < 0.5))[-1])
    return ys[0] + i + float((0.5 - v[i]) / (v[i + 1] - v[i]))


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
    half = float(np.mean([edge(ink, "bottom", (286, 298), (233, 243)) - edge(ink, "top", (286, 298), (220, 230)),
                          edge(ink, "bottom", (266, 278), (338, 348)) - edge(ink, "top", (266, 278), (326, 336)),
                          edge(ink, "bottom", (286, 298), (354, 364)) - edge(ink, "top", (286, 298), (340, 350))])) / 2
    groups["day7"] = {"points": [pt((xs[0] + xs[1] - 1) / 2, edge(ink, w, xs, ys) + (half if w == "top" else -half))
                                 for w, xs, ys in DAY7]}

    def tip(cx, ys, first):
        rows = np.flatnonzero((ink[ys[0]:ys[1], cx - 2:cx + 3] > 0.5).any(axis=1))
        return ys[0] + int(rows[0] if first else rows[-1])

    def base(which, cx, ys):
        # half the triangle's 13 columns, away from its sloping corners
        xs = (cx - 4, cx + 5) if not (which == "bottom" and cx == 427) else (424, 433)
        return edge(ink, which, xs, ys)

    h = float(np.mean([base("bottom", 415, (176, 186)) - tip(415, (160, 186), True),
                       base("bottom", 415, (317, 327)) - tip(415, (300, 327), True)])) / 2
    groups["hEHT"] = {"points": [pt(425 if cx == 427 else cx, base("bottom", cx, ys) - h) for cx, ys in HEHT]}

    h = float(np.mean([tip(cx, (top[0], top[0] + 18), False) - base("top", cx, top)
                       for cx, top in (FREE_TOP[0], FREE_TOP[3], FREE_TOP[4])])) / 2
    pts = [pt(cx, base("top", cx, ys) + h) for cx, ys in FREE_TOP]
    iso = [(cx, base("top", cx, ys), ys[0]) for cx, ys in (FREE_TOP[0], FREE_TOP[3], FREE_TOP[4])]
    depth = np.arange(0.5, 12, 0.05)
    template = np.mean([np.interp(b + depth, np.arange(r0, r0 + 18), widths(ink, cx, (r0, r0 + 18)))
                        for cx, b, r0 in iso], axis=0)
    for cx, rows in FREE_MATCH:
        w = widths(ink, cx, rows)
        ys = np.arange(*rows)
        cands = [b for b in np.arange(rows[0] - 8, rows[0], 0.05) if ys[0] - b >= 0.5 and ys[-1] - b <= 11.9]
        best = min(cands, key=lambda b: float(((np.interp(ys - b, depth, template) - w) ** 2).sum()))
        pts.append(pt(cx, best + h))
    groups["cellfree"] = {"points": pts}

    for g, (mx, my, ex, ey) in BARS.items():
        groups[g]["countable"] = True
        groups[g]["bar"] = {"mean": val(stroke(ink, mx, my)), "error": val(stroke(ink, ex, ey))}

    # basal: upper cap is clear only on its lower edge; half its thickness is taken from the cell-free cap
    thick = (edge(ink, "bottom", (552, 568), (291, 303)) - edge(ink, "top", (552, 568), (287, 297))) / 2
    cap = edge(ink, "bottom", (176, 182), (236, 243)) - thick
    groups["basal"] = {"points": [], "countable": False,
                       "bar": {"mean": val(stroke(ink, (127, 138), (238, 254))), "error": val(cap, MARKER_PX)}}
    return {"groups": groups}
