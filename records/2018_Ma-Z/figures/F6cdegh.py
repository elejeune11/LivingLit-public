"""Fig. 6c–e, g, h: GCaMP6f calcium transients of WT (blue) and MYBPC3−/− (red) microtissues on 5 and 10 µm fibre
matrices: c maximum intensity, d τ50 (ms), e τ75 (ms), g s.d./mean of τ75, h probability of EAD per beat. Vector box
plots (min, max, median, 25th/75th percentiles) with every microtissue drawn as a filled circle (n = 10 per box).

Each filled circle is drawn twice (a filled circle and a coloured outline on top); only the filled ones are taken.
Boxes are assigned to a fibre diameter by the nearest x-axis tick label (5, 10), WT left of the tick and MYBPC3−/−
right of it; a circle belongs to the box whose centre is within the box half-width (+1.5 pt) of it, and every circle
inside a panel must belong to exactly one box. A box whose quartiles coincide (all values 0 in h) is drawn as one
line: its median, q1 and q3 are that line. A whisker that is not drawn (it coincides with its box edge) is not
returned.

Panel g's y axis has an extra tick 4.4 pt above its bottom tick, labelled "0" and carrying a dotted line, while the
labels 0.5–2.0 lie on a linear scale whose zero is the bottom tick (the "0" tick would be 0.10 on it). s.d./mean
cannot be negative and many circles lie below the dotted line, so g is calibrated from its labels 0.5–2.0 only.
Only the boxes of the evidence items are returned (c–e: all four; g, h: the 10 µm boxes)."""
from livinglit.figures.source import calibrate, point

BLUE, RED = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
PANELS = "cdegh"
WANT = {f"{p}_{g}" for p in "cde" for g in ("w5", "k5", "w10", "k10")} | {"g_w10", "g_k10", "h_w10", "h_k10"}


def _same(c, ref, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _hlines(d):
    return [it for it in d["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01 and abs(it[2].x - it[1].x) > 1]


def _axes(fig):
    """Each y axis (a black vertical line with short horizontal ticks) with its panel letter above-left of it."""
    letters = [(w[0], w[1], w[4]) for w in fig.words() if len(w[4]) == 1 and w[4] in PANELS]
    axes = []
    for d in fig.drawings():
        r = d["rect"]
        if _same(d.get("color"), (0, 0, 0)) and r.height > 60 and r.width < 5:
            x = max(it[1].x for it in d["items"])
            near = [l for l in letters if 0 < x - l[0] < 40 and 0 < r.y0 - l[1] < 22]
            if len(near) > 1:
                raise ValueError(f"several panel letters for axis at x={x:.1f}")
            if not near:
                continue  # panels f, i
            ticks = [it[1].y for it in _hlines(d)]
            axes.append({"letter": near[0][2], "x": x, "top": r.y0, "bottom": r.y1, "ticks": ticks})
    if sorted(a["letter"] for a in axes) != list(PANELS):
        raise ValueError(f"expected panels {PANELS}, found {[a['letter'] for a in axes]}")
    return axes


def _calibration(fig, ax):
    """Tick lines matched to their numeric labels just left of the axis."""
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        if not (0 < ax["x"] - x1 < 8 and ax["top"] - 5 < (y0 + y1) / 2 < ax["bottom"] + 5):
            continue
        try:
            v = float(t.replace(",", ""))
        except ValueError:
            continue
        y = (y0 + y1) / 2
        tick = min(ax["ticks"], key=lambda ty: abs(ty - y))
        if abs(tick - y) > 2.0:
            raise ValueError(f"no tick line for label {t}")
        marks.append((tick, v))
    if ax["letter"] == "g":
        zero = [m for m in marks if m[1] == 0]
        if len(zero) != 1 or abs(zero[0][0] - max(ax["ticks"])) < 2:
            raise ValueError("panel g: the offset '0' tick is not as described")
        marks = [m for m in marks if m[1] != 0]
    if len(marks) < 3:
        raise ValueError(f"panel {ax['letter']}: too few ticks {marks}")
    return calibrate(marks)


def _fibre_ticks(fig, ax):
    """x positions of the fibre-diameter labels (5, 10) below this panel's x axis."""
    out = {}
    for x0, y0, x1, y1, t in fig.words():
        if t in ("5", "10") and ax["bottom"] < y0 < ax["bottom"] + 8 and ax["x"] < x0 < ax["x"] + 135:
            out[int(t)] = (x0 + x1) / 2
    if sorted(out) != [5, 10]:
        raise ValueError(f"panel {ax['letter']}: fibre labels {out}")
    return out


def _box(d):
    """(centre x, half-width, top, bottom, median y, caps) of a box drawing, or None if it is not a box."""
    hl = _hlines(d)
    full = [it for it in hl if abs(it[2].x - it[1].x) > 14]
    if len(full) != 1:
        return None
    med = full[0]
    x0, x1 = sorted((med[1].x, med[2].x))
    rects = [it[1] for it in d["items"] if it[0] == "re"]
    if len(rects) > 1:
        return None
    top, bottom = (rects[0].y0, rects[0].y1) if rects else (med[1].y, med[1].y)
    caps = [it[1].y for it in hl if abs(it[2].x - it[1].x) < 10]
    return (x0 + x1) / 2, (x1 - x0) / 2, top, bottom, med[1].y, caps


def read(fig):
    axes = _axes(fig)
    boxes = []
    for d in fig.drawings():
        if d.get("fill") is None and (_same(d.get("color"), BLUE) or _same(d.get("color"), RED)):
            b = _box(d)
            if b is not None:
                boxes.append((b, _same(d["color"], BLUE)))
    marks = []
    for d in fig.drawings():
        r = d["rect"]
        if r.width < 3 and r.height < 3 and d["items"] and d["items"][0][0] == "c" and \
                (_same(d.get("fill"), BLUE) or _same(d.get("fill"), RED)):
            marks.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, _same(d["fill"], BLUE)))
    groups = {}
    for ax in axes:
        cal = _calibration(fig, ax)
        unc = 0.5 + cal.residual / abs(cal.slope)
        fibres = _fibre_ticks(fig, ax)

        def iv(y, cx):
            p = point(cal, y, unc, (cx, y))
            return [p["value"], p["lo"], p["hi"]]

        inside = lambda x, y: ax["x"] < x < ax["x"] + 135 and ax["top"] - 3 < y < ax["bottom"] + 3
        mine = [(b, wt) for b, wt in boxes if inside(b[0], b[4])]
        if len(mine) != 4:
            raise ValueError(f"panel {ax['letter']}: expected 4 boxes, found {len(mine)}")
        pmarks = [m for m in marks if inside(m[0], m[1])]
        used = set()
        for (cx, hw, top, bottom, med, caps), wt in mine:
            fibre = min(fibres, key=lambda f: abs(fibres[f] - cx))
            if (cx < fibres[fibre]) != wt:
                raise ValueError(f"panel {ax['letter']}: box at x={cx:.1f} on the wrong side of its tick")
            label = f"{ax['letter']}_{'w' if wt else 'k'}{fibre}"
            bar = {"median": iv(med, cx), "q1": iv(bottom, cx), "q3": iv(top, cx)}
            for y in caps:
                bar["whisker_hi" if y < top else "whisker_lo"] = iv(y, cx)
            idx = [i for i, m in enumerate(pmarks) if m[2] == wt and abs(m[0] - cx) < hw + 1.5]
            if used & set(idx):
                raise ValueError(f"panel {ax['letter']}: a circle near two boxes")
            used |= set(idx)
            pts = sorted((pmarks[i] for i in idx), key=lambda m: (m[1], m[0]))
            if label in WANT:
                groups[label] = {"points": [point(cal, y, unc, (x, y)) for x, y, _ in pts],
                                 "countable": True, "bar": bar}
        if len(used) != len(pmarks):
            raise ValueError(f"panel {ax['letter']}: {len(pmarks) - len(used)} circles belong to no box")
    return {"groups": groups}
