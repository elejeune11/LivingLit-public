"""Fig. 3c (journal_version.pdf, page 5): Iso-dependent beat rates, four vector box-plot panels with individual points.

Panels (left to right, top to bottom): beat rate (Hz) rat, beat rate (Hz) human, beat rate (% increase) rat,
beat rate (% increase) human. Each has 8 x tick marks below its frame, in order Iso log[C] 0, -10, -9, ..., -4
(the % panels label only 0, -10, -8, -6, -4; the script checks those labels sit on ticks 1, 2, 4, 6, 8).
y ticks are short horizontal lines left of the frame, matched to the nearest numeric label.

Per the legend: box = 25th..75th percentile, middle bar = median, dashed red bar = mean, whiskers = min and max.
Points are small filled black circles; a fill drawn separately from its outline is counted once (only filled objects).
Stacked identical points (e.g. % increase at baseline, all 0) are each counted.

Each plotted group is returned under one label per (item, group) link in figures.yaml, so a group used by several
items (rat_m4 in the % panel) is returned several times with the same readings.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

DOSES = ["0", "m10", "m9", "m8", "m7", "m6", "m5", "m4"]
# panel: (frame x0, x1, y_top, y_bottom) in page pt, approximate; used only to select objects
PANELS = {
    "hz_rat": (228.0, 330.5, 330.0, 377.0),
    "hz_hum": (228.0, 331.0, 391.5, 435.5),
    "pct_rat": (364.5, 441.5, 330.0, 436.5),
    "pct_hum": (473.5, 551.0, 330.0, 436.5),
}
SPECIES = {"hz_rat": "rat", "hz_hum": "hum", "pct_rat": "rat", "pct_hum": "hum"}
# label -> (panel, group) ; label is "<item without F3c_>__<group>"
LINKS = {}
for d in DOSES:
    LINKS[f"hz_rat__rat_{d}"] = ("hz_rat", f"rat_{d}")
    LINKS[f"hz_hum__hum_{d}"] = ("hz_hum", f"hum_{d}")
    LINKS[f"pct_hum__hum_{d}"] = ("pct_hum", f"hum_{d}")
for item, other in (("pct_rat_m4_0", "0"), ("pct_rat_m4_m10", "m10"), ("pct_rat_m4_m9", "m9"),
                    ("pct_rat_m4_m8", "m8")):
    LINKS[f"{item}__rat_m4"] = ("pct_rat", "rat_m4")
    LINKS[f"{item}__rat_{other}"] = ("pct_rat", f"rat_{other}")
LINKS["pct_hum_m4_0__hum_m4"] = ("pct_hum", "hum_m4")
LINKS["pct_hum_m4_0__hum_0"] = ("pct_hum", "hum_0")


def _num(t):
    try:
        return float(t.replace("–", "-").replace("−", "-"))
    except ValueError:
        return None


def _lines(d):
    return [(it[1], it[2]) for it in d["items"] if it[0] == "l"]


def _read_panel(name, draws, words):
    x0, x1, top, bot = PANELS[name]
    inside = lambda x, y: x0 - 2 <= x <= x1 + 2 and top - 2 <= y <= bot + 2

    # --- axis frame: the black stroke path whose lines include the x axis with 8 downward ticks
    axis = None
    for d in draws:
        if d.get("color") is None or max(d["color"]) > 0.05 or d.get("fill") is not None:
            continue
        r = d["rect"]
        if abs(r.x0 - x0) < 2 and abs(r.y1 - bot) < 3 and r.width > 60:
            ticks = [1 for a, b in _lines(d) if abs(a.x - b.x) < 0.01 and 0.8 < abs(a.y - b.y) < 2.0]
            if len(ticks) == 8:
                assert axis is None, name
                axis = d
    assert axis is not None, name
    tick_lines = [(a, b) for a, b in _lines(axis) if abs(a.x - b.x) < 0.01 and 0.8 < abs(a.y - b.y) < 2.0]
    xax = max(min(a.y, b.y) for a, b in tick_lines)  # x axis: top end of the x ticks
    left = min(min(a.x, b.x) for a, b in _lines(axis))
    xticks = sorted(a.x for a, b in tick_lines)
    assert len(xticks) == 8, (name, xticks)
    yticks = sorted({round(a.y, 3) for a, b in _lines(axis)
                     if abs(a.y - b.y) < 0.01 and 0.8 < abs(a.x - b.x) < 2.0 and min(a.x, b.x) < left + 0.01})
    labels = [((w[1] + w[3]) / 2, _num(w[4])) for w in words
              if w[2] < left and w[2] > left - 16 and top - 6 <= (w[1] + w[3]) / 2 <= bot + 6 and _num(w[4]) is not None]
    marks = []
    for ty in yticks:
        ly, lv = min(labels, key=lambda l: abs(l[0] - ty))
        assert abs(ly - ty) < 1.5, (name, ty, ly)
        marks.append((ty, lv))
    assert len(marks) >= 5 and len({v for _, v in marks}) == len(marks), (name, marks)
    cal = calibrate(marks)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    # x labels printed under the frame must sit on the ticks they name
    xl = {_num(w[4]): (w[0] + w[2]) / 2 for w in words
          if xax < (w[1] + w[3]) / 2 < xax + 14 and x0 - 4 < (w[0] + w[2]) / 2 < x1 + 4 and _num(w[4]) is not None}
    for v, cx in xl.items():
        i = DOSES.index("0" if v == 0 else f"m{int(-v)}")
        assert abs(xticks[i] - cx) < 2.0, (name, v, cx, xticks[i])
    assert len(xl) >= 5, (name, xl)

    def which(x):
        i = min(range(8), key=lambda k: abs(xticks[k] - x))
        return DOSES[i] if abs(xticks[i] - x) < 3.5 else None

    def val(y):
        v = cal.value(y)
        lo, hi = cal.interval(y, unc)
        return [v, min(lo, v), max(hi, v)]

    sp = SPECIES[name]
    groups = {d: {"points": [], "countable": True, "bar": {}} for d in DOSES}
    for d in draws:
        r, f = d["rect"], d.get("fill")
        # points: filled black circles
        if f is not None and max(f) < 0.05 and 1.4 < r.width < 2.2 and 1.4 < r.height < 2.2 \
                and all(it[0] in "cl" for it in d["items"]):
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            g = which(cx) if inside(cx, cy) else None
            if g is not None:
                groups[g]["points"].append(point(cal, cy, unc, (cx, cy)))
        # boxes: grey fill = q1..q3
        elif f is not None and 0.7 < f[0] < 0.8 and abs(f[0] - f[2]) < 0.01 and 4 < r.width < 8:
            cx = (r.x0 + r.x1) / 2
            g = which(cx) if inside(cx, r.y0) else None
            if g is not None:
                groups[g]["bar"]["q3"], groups[g]["bar"]["q1"] = val(r.y0), val(r.y1)
        # box outline path: rect, rect, median line, then whisker lines and caps
        elif f is None and d.get("color") is not None and max(d["color"]) < 0.05 \
                and [it[0] for it in d["items"][:2]] == ["re", "re"]:
            box = d["items"][0][1]
            cx = (box.x0 + box.x1) / 2
            g = which(cx) if inside(cx, box.y0) else None
            if g is None:
                continue
            ls = _lines(d)
            med = ls[0]
            assert abs(med[0].y - med[1].y) < 0.01 and abs(abs(med[0].x - med[1].x) - box.width) < 0.05, (name, g)
            groups[g]["bar"]["median"] = val(med[0].y)
            ends = [a.y for a, b in ls[1:] if abs(a.y - b.y) < 0.01]  # caps
            if ends:
                groups[g]["bar"]["whisker_hi"], groups[g]["bar"]["whisker_lo"] = val(min(ends)), val(max(ends))
        # red dashed mean bars (one path for the whole figure)
        if d.get("color") is not None and d["color"][0] > 0.9 and max(d["color"][1:]) < 0.1 and f is None:
            for a, b in _lines(d):
                cx = (a.x + b.x) / 2
                if abs(a.y - b.y) < 0.01 and inside(cx, a.y):
                    g = which(cx)
                    if g is not None:
                        assert "mean" not in groups[g]["bar"], (name, g)
                        groups[g]["bar"]["mean"] = val(a.y)
    return {f"{sp}_{d}": g for d, g in groups.items()}


def read(fig):
    draws, words = fig.drawings(), fig.words()
    panels = {name: _read_panel(name, draws, words) for name in PANELS}
    out = {}
    for label, (panel, group) in LINKS.items():
        g = panels[panel][group]
        out[label] = {"points": [dict(p) for p in g["points"]], "countable": True, "bar": dict(g["bar"])}
    return {"groups": out}
