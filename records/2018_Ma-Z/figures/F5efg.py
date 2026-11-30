"""Fig. 5e–g: force kinetics of WT (blue) and MYBPC3−/− (red) microtissues on 5 and 10 µm fibre matrices:
e upstroke time to peak force τmax, f early decay time τ50, g late decay time τ75 (all in ms). Vector box plots
(min, max, median, 25th/75th percentiles) with every microtissue drawn as a filled circle (n = 8 per box).

Each filled circle is drawn twice (a filled circle with a black outline and a coloured outline on top); only the
filled ones are taken. Boxes are assigned to a fibre diameter by the nearest x-axis tick label (5, 10), WT left of
the tick and MYBPC3−/− right of it. A whisker that is not drawn (it coincides with its box edge) is not returned."""
from livinglit.figures.source import calibrate, point

BLUE, RED = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
PANELS = "efg"


def _same(c, ref, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _hlines(d):
    return [it for it in d["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01]


def _axes(fig):
    """Each y axis (a black vertical line with short horizontal ticks) with the panel letter above-left of it."""
    letters = [(w[0], w[1], w[4]) for w in fig.words() if len(w[4]) == 1 and w[4] in PANELS]
    axes = []
    for d in fig.drawings():
        r = d["rect"]
        if _same(d.get("color"), (0, 0, 0)) and r.height > 60 and r.width < 5:
            ticks = [it[1].y for it in _hlines(d)]
            x = max(it[1].x for it in d["items"])
            near = [l for l in letters if 0 < x - l[0] < 40 and abs(l[1] - r.y0) < 15]
            if len(near) != 1:
                raise ValueError(f"no single panel letter for axis at x={x:.1f}")
            axes.append({"letter": near[0][2], "x": x, "top": r.y0, "bottom": r.y1, "ticks": ticks})
    if sorted(a["letter"] for a in axes) != list(PANELS):
        raise ValueError(f"expected panels e–g, found {[a['letter'] for a in axes]}")
    return axes


def _calibration(fig, ax):
    """Tick lines matched to their numeric labels just left of the axis."""
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        if not (0 < ax["x"] - x1 < 8 and ax["top"] - 5 < (y0 + y1) / 2 < ax["bottom"] + 5):
            continue
        try:
            v = float(t)
        except ValueError:
            continue
        y = (y0 + y1) / 2
        tick = min(ax["ticks"], key=lambda ty: abs(ty - y))
        if abs(tick - y) > 2.0:
            raise ValueError(f"no tick line for label {t}")
        marks.append((tick, v))
    if len(marks) < 4:
        raise ValueError(f"panel {ax['letter']}: too few ticks {marks}")
    return calibrate(marks)


def _fibre_ticks(fig, ax):
    """x positions of the fibre-diameter labels (5, 10) below this panel's x axis."""
    out = {}
    for x0, y0, x1, y1, t in fig.words():
        if t in ("5", "10") and ax["bottom"] < y0 < ax["bottom"] + 8 and ax["x"] < x0 < ax["x"] + 130:
            out[int(t)] = (x0 + x1) / 2
    if sorted(out) != [5, 10]:
        raise ValueError(f"panel {ax['letter']}: fibre labels {out}")
    return out


def read(fig):
    axes = _axes(fig)
    boxes = [d for d in fig.drawings()
             if d["items"] and d["items"][-1][0] == "re" and d.get("fill") is None
             and (_same(d.get("color"), BLUE) or _same(d.get("color"), RED))]
    marks = []
    for d in fig.drawings():
        r = d["rect"]
        if r.width < 3 and r.height < 3 and (_same(d.get("fill"), BLUE) or _same(d.get("fill"), RED)):
            marks.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, d["fill"]))
    groups = {}
    for ax in axes:
        cal = _calibration(fig, ax)
        unc = 0.5 + cal.residual / abs(cal.slope)
        fibres = _fibre_ticks(fig, ax)

        def iv(y, cx):
            p = point(cal, y, unc, (cx, y))
            return [p["value"], p["lo"], p["hi"]]

        mine = [b for b in boxes if ax["x"] < b["rect"].x0 < ax["x"] + 130
                and ax["top"] - 2 < b["rect"].y0 and b["rect"].y1 < ax["bottom"] + 2]
        if len(mine) != 4:
            raise ValueError(f"panel {ax['letter']}: expected 4 boxes, found {len(mine)}")
        for b in mine:
            rect = b["items"][-1][1]
            cx = (rect.x0 + rect.x1) / 2
            fibre = min(fibres, key=lambda f: abs(fibres[f] - cx))
            wt = _same(b["color"], BLUE)
            if (cx < fibres[fibre]) != wt:
                raise ValueError(f"panel {ax['letter']}: box at x={cx:.1f} on the wrong side of its tick")
            colour = BLUE if wt else RED
            label = f"{ax['letter']}_{'w' if wt else 'k'}{fibre}"
            hl = _hlines(b)
            median_y = [it[1].y for it in hl if abs(it[2].x - it[1].x) > 0.8 * rect.width]
            caps = [it[1].y for it in hl if abs(it[2].x - it[1].x) < 0.8 * rect.width]
            if len(median_y) != 1 or not 1 <= len(caps) <= 2:
                raise ValueError(f"panel {ax['letter']} {label}: box not as expected")
            bar = {"median": iv(median_y[0], cx), "q1": iv(rect.y1, cx), "q3": iv(rect.y0, cx)}
            for y in caps:
                bar["whisker_hi" if y < rect.y0 else "whisker_lo"] = iv(y, cx)
            pts = sorted((m for m in marks if _same(m[2], colour) and abs(m[0] - cx) < 7.5
                          and ax["top"] - 3 < m[1] < ax["bottom"] + 3), key=lambda m: m[1])
            groups[label] = {"points": [point(cal, y, unc, (x, y)) for x, y, _ in pts],
                             "countable": True, "bar": bar}
    return {"groups": groups}
