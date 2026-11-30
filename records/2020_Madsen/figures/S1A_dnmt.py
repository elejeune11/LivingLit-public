"""Supplement Fig. I A (s001 PDF p. 15): DNMT1/3A/3B transcripts normalized to GUSB, hiPSC and hiPSC-CM.

Vector panel. Each sample is a grey filled circle (a 4-curve path, ~3.2 pt across, drawn once filled and
once stroked; only the filled copy is used). Each group has a dashed mean line (~17 pt of short grey
segments), an SEM bar (vertical grey line) and two SEM caps (~8.5 pt grey lines).

The y axis is broken: a lower segment 0-6 (ticks 0, 2, 4, 6) and an upper segment 20-60 (ticks 20, 40,
60; its axis line runs down to ~6, so it spans 6-60), separated by the axis break. Each segment is calibrated on its own from its black tick lines (left
of the axis line) paired with the nearest numeric tick label; a position is converted with the segment
it lies in. Groups are assigned by the x position of the category labels (1, 3A, 3B) under each half
of the panel (hiPSC left of the dotted divider, hiPSC-CM right of it).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

GREY = (0.502, 0.502, 0.502)
CATEGORIES = {"1": "DNMT1", "3A": "DNMT3A", "3B": "DNMT3B"}


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _axis(fig):
    """Tick lines (black, horizontal, ~4.5 pt, ending at the axis line) grouped into the two segments."""
    ticks = []
    for d in fig.drawings():
        r = d["rect"]
        if _is(d.get("color"), (0, 0, 0)) and d.get("fill") is None and r.height < 0.01 and 4.0 < r.width < 5.0:
            ticks.append(round(r.y0, 3))
    ticks = sorted(set(ticks))
    tick_x0 = min(r for r in (d["rect"].x0 for d in fig.drawings()
                                if _is(d.get("color"), (0, 0, 0)) and d["rect"].height < 0.01
                                and 4.0 < d["rect"].width < 5.0))
    # numeric labels just left of the tick lines
    labels = [(pos, v) for pos, v in fig.tick_marks("y", near=tick_x0 - 7, tol=7)]
    marks = []
    for y in ticks:
        pos, v = min(labels, key=lambda m: abs(m[0] - y))
        if abs(pos - y) < 3:
            marks.append((y, v))
    lower = [m for m in marks if m[1] <= 6]
    upper = [m for m in marks if m[1] >= 20]
    assert len(lower) == 4 and len(upper) == 3, (lower, upper)
    # axis-break caps: black horizontal lines ~5.3 pt wide crossing the axis line, one ending each segment
    breaks = sorted(set(round(d["rect"].y0, 3) for d in fig.drawings()
                        if _is(d.get("color"), (0, 0, 0)) and d.get("fill") is None
                        and d["rect"].height < 0.01 and 5.0 < d["rect"].width < 5.6))
    assert len(breaks) == 2, breaks
    return calibrate(lower), calibrate(upper), (breaks[0] + breaks[1]) / 2


def read(fig):
    cal_lo, cal_hi, split = _axis(fig)   # above split: upper segment (its axis line runs down to ~6)

    def conv(y, at):
        cal = cal_hi if y < split else cal_lo
        return point(cal, y, VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope), at)

    # category labels under the x axis; the divider between hiPSC and CM halves is their midpoint gap
    cats = sorted(((w[0] + w[2]) / 2, w[4]) for w in fig.words() if w[4] in CATEGORIES and w[1] > 145)
    assert len(cats) == 6, cats
    divider = (cats[2][0] + cats[3][0]) / 2
    centres = {}
    for x, t in cats:
        cell = "hipsc" if x < divider else "cm"
        centres[f"{CATEGORIES[t]}_{cell}"] = x

    def label_of(x):
        lab, cx = min(centres.items(), key=lambda kv: abs(kv[1] - x))
        return lab if abs(cx - x) < 10 else None

    pts = {k: [] for k in centres}
    caps = {k: [] for k in centres}
    means = {k: [] for k in centres}
    for d in fig.drawings():
        r = d["rect"]
        if d.get("type") == "f" and _is(d.get("fill"), GREY) and 2.5 < r.width < 4 and 2.5 < r.height < 4:
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            lab = label_of(cx)
            if lab:
                pts[lab].append((cx, cy))
        elif d.get("type") == "s" and _is(d.get("color"), GREY) and r.height < 0.01:
            cx = (r.x0 + r.x1) / 2
            if 8.0 < r.width < 9.0:            # SEM cap
                lab = label_of(cx)
                if lab:
                    caps[lab].append(r.y0)
            elif 1.0 < r.width < 1.7:          # a segment of a dashed mean line
                lab = label_of(cx)
                if lab:
                    means[lab].append(round(r.y0, 3))
    out = {}
    for lab in centres:
        ps = sorted(set((round(x, 3), round(y, 3)) for x, y in pts[lab]), key=lambda p: (p[1], p[0]))
        g = {"points": [conv(y, (x, y)) for x, y in ps], "countable": True, "bar": {}}
        ys = sorted(set(means[lab]))
        if ys:
            assert len(ys) == 1, (lab, ys)
            m = conv(ys[0], (centres[lab], ys[0]))
            g["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
        cs = sorted(set(round(c, 3) for c in caps[lab]))
        if cs:
            e = conv(cs[0], (centres[lab], cs[0]))   # topmost cap = upper end of SEM bar
            g["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
        out[lab] = g
    return {"groups": out}
