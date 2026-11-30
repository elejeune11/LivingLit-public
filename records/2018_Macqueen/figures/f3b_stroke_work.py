"""Fig. 3b (right column): normalised stroke work WS/WS0 against Iso log[C], rat (top) and human (bottom) box plots
with individual points overlaid. Vector panel (journal_version.pdf, page 5).

Each panel: y ticks are short horizontal lines left of the axis, matched to the nearest numeric label. Points are
small filled black circles; a point drawn as a fill plus a separate outline is counted once (only filled objects
are counted). Points at Iso 0 are WS0/WS0 = 1 and are drawn as stacked identical objects; each object is a point.
Boxes: grey rectangle = q1..q3, full-width line inside = median, dotted line (three tiny dots) = mean, short caps
centred on the box = whiskers (min/max per the legend). Only Iso 0 and Iso -4 are returned (the item's groups).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

PANELS = {"rat": (165.0, 212.0), "hum": (230.0, 276.0)}  # y range of each plot frame (page pt)
X_LABELS = {"0": "0", "–4": "m4"}  # x tick label -> group suffix


def _num(t):
    try:
        return float(t.replace("–", "-").replace("−", "-"))
    except ValueError:
        return None


def read(fig):
    words = fig.words()
    draws = fig.drawings()
    out = {}
    for species, (top, bot) in PANELS.items():
        # --- y calibration: short tick lines left of the frame, matched to labels
        ticks = []
        for d in draws:
            for it in d["items"]:
                if it[0] != "l":
                    continue
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 0.01 and 0.8 < abs(a.x - b.x) < 2.0 and top <= a.y <= bot and a.x < 492:
                    ticks.append(a.y)
        ticks = sorted(set(round(t, 3) for t in ticks))
        labels = [((w[1] + w[3]) / 2, _num(w[4])) for w in words
                  if 470 < w[0] < 490 and top - 3 <= (w[1] + w[3]) / 2 <= bot + 3 and _num(w[4]) is not None]
        marks = []
        for ty in ticks:
            ly, lv = min(labels, key=lambda l: abs(l[0] - ty))
            assert abs(ly - ty) < 1.5, (species, ty, ly)
            marks.append((ty, lv))
        assert len(marks) == 4, (species, marks)
        cal = calibrate(marks)
        unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

        def val(y):
            v = cal.value(y)
            lo, hi = cal.interval(y, unc)
            return [v, min(lo, v), max(hi, v)]

        # --- x positions of groups from the x tick labels under this panel
        xs = {}
        for w in words:
            cy = (w[1] + w[3]) / 2
            if bot < cy < bot + 12 and w[4] in X_LABELS:
                xs[X_LABELS[w[4]]] = (w[0] + w[2]) / 2
        assert set(xs) == {"0", "m4"}, (species, xs)

        def which(x):
            k = min(xs, key=lambda g: abs(xs[g] - x))
            return k if abs(xs[k] - x) < 5 else None

        groups = {g: {"points": [], "countable": True, "bar": {}} for g in xs}
        # --- points: filled black circles (curves), one per object
        for d in draws:
            r, f = d["rect"], d.get("fill")
            if f is None or max(f) > 0.05 or not (1.5 < r.width < 2.6 and 1.5 < r.height < 2.6):
                continue
            if not all(it[0] == "c" or it[0] == "l" for it in d["items"]):
                continue
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            if not (top < cy < bot):
                continue
            g = which(cx)
            if g is None:
                continue
            groups[g]["points"].append(point(cal, cy, unc, (cx, cy)))
        # --- box parts
        boxes = {}
        for d in draws:
            r, f = d["rect"], d.get("fill")
            if f is not None and 0.6 < f[0] < 0.9 and top < r.y0 < bot and r.width > 8:
                g = which((r.x0 + r.x1) / 2)
                if g is not None:
                    boxes[g] = (r.x0, r.x1, r.y0, r.y1)
        for d in draws:
            for it in d["items"]:
                if it[0] != "l":
                    continue
                a, b = it[1], it[2]
                if abs(a.y - b.y) > 0.05 or not (top < a.y < bot) or a.x > 545 or a.x < 492:
                    continue
                cx, ln = (a.x + b.x) / 2, abs(b.x - a.x)
                g = which(cx)
                if g is None:
                    continue
                bar = groups[g]["bar"]
                if 10 < ln < 11.5:  # full box width: median
                    bar["median"] = val(a.y)
                elif 2.5 < ln < 3.2:  # whisker caps
                    bar.setdefault("_caps", set()).add(round(a.y, 3))
            its = d["items"]
            if len(its) == 3 and all(it[0] == "l" and abs(it[1].x - it[2].x) < 0.1 for it in its):
                ys = {round(it[1].y, 2) for it in its}
                xs3 = sorted(it[1].x for it in its)
                if len(ys) == 1 and 7 < xs3[-1] - xs3[0] < 9 and top < its[0][1].y < bot:
                    g = which((xs3[0] + xs3[-1]) / 2)
                    if g is not None:
                        groups[g]["bar"]["mean"] = val(its[0][1].y)
        for g, b in groups.items():
            bar = b["bar"]
            caps = sorted(bar.pop("_caps", set()))
            if caps:
                bar["whisker_hi"], bar["whisker_lo"] = val(caps[0]), val(caps[-1])
            if g in boxes:
                bar["q3"], bar["q1"] = val(boxes[g][2]), val(boxes[g][3])
            out[f"{species}_{g}"] = b
    return {"groups": out}
