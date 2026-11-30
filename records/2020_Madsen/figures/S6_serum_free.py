"""Supplement Fig. VI (s001 PDF p. 20): (A) force [mN] and (B) RR scatter of EHTs under 10% serum (d20) and
after one week without serum (d30); wild type, DNMT3A+/-, DNMT3A-/- #1 and #2.

Vector panel. Each EHT is a filled circle (~2.9 pt, drawn once filled and once stroked; only the filled copy
is used) in the line's colour (black wild type, pink +/-, light blue -/- #1, blue -/- #2). Each group has a
mean line (~16.5 pt, drawn as short segments) and an SEM bar with two ~8.2 pt caps, all in the group colour.

Only the "No serum" half of each panel is read (the items that need figure values; the 10% serum groups carry
an omnibus "ns" only). A group's centre is the midpoint of its mean line; the half is taken from the x position
of the "No" label under the axis. Dots are assigned to the group of their colour whose centre is nearest.

Panel A: linear y axis, ticks 0.0-0.3. Panel B: broken y axis, a lower segment 0-3 (ticks 0, 1, 2, 3) and an
upper segment from ~3 to 25 (ticks 5, 15, 25); the two short horizontal break caps on the axis mark where each
segment ends and a position is converted with the segment it lies on (split halfway between the caps).

The wild-type group (and in B the other groups) enters several items; its reading is returned under one label
per item so that each label links to one item.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

COLOURS = {
    "wt": (0.0, 0.0, 0.0),
    "het": (0.98, 0.596, 0.779),
    "ko1": (0.564, 0.748, 0.977),
    "ko2": (0.341, 0.341, 0.977),
}
# label -> (panel, line); one label per (item, group) pair the record needs
LABELS = {
    "A_het_f": ("A", "het"), "A_wt_f_vs_het": ("A", "wt"),
    "A_ko1_f": ("A", "ko1"), "A_wt_f_vs_ko1": ("A", "wt"),
    "A_ko2_f": ("A", "ko2"), "A_wt_f_vs_ko2": ("A", "wt"),
    "B_ko1_f": ("B", "ko1"), "B_wt_f": ("B", "wt"),
    "B_het_f": ("B", "het"), "B_ko2_f": ("B", "ko2"),
}


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _line_of(c):
    for k, rgb in COLOURS.items():
        if _is(c, rgb):
            return k
    return None


def _y_axes(fig):
    """Per panel: the y axis line x, its tick lines (black, horizontal, ~4.1 pt, ending at the axis)."""
    vert = {}
    for d in fig.drawings():
        r = d["rect"]
        if d.get("type") == "s" and _is(d.get("color"), (0, 0, 0)) and r.width < 0.01:
            vert.setdefault(round(r.x0, 2), 0)
            vert[round(r.x0, 2)] += r.height
    axes = sorted(x for x, h in vert.items() if h > 80)
    assert len(axes) == 2, vert
    out = {}
    for name, ax in zip("AB", axes):
        ticks, caps = [], []
        for d in fig.drawings():
            r = d["rect"]
            if d.get("type") != "s" or not _is(d.get("color"), (0, 0, 0)) or r.height > 0.01:
                continue
            if 3.8 < r.width < 4.4 and abs(r.x1 - ax) < 0.1:
                ticks.append(round(r.y0, 3))
            elif 4.5 < r.width < 5.2 and r.x0 < ax < r.x1:
                caps.append(round(r.y0, 3))
        labels = fig.tick_marks("y", near=ax - 10, tol=8)
        marks = []
        for y in sorted(set(ticks)):
            pos, v = min(labels, key=lambda m: abs(m[0] - y))
            assert abs(pos - y) < 3, (name, y, pos)
            marks.append((y, v))
        out[name] = (ax, marks, sorted(set(caps)))
    return out


def read(fig):
    axes = _y_axes(fig)
    ax_a, marks_a, caps_a = axes["A"]
    assert len(marks_a) == 4 and not caps_a, (marks_a, caps_a)
    cal_a = calibrate(marks_a)
    ax_b, marks_b, caps_b = axes["B"]
    assert len(caps_b) == 2, caps_b
    split = sum(caps_b) / 2
    lower = [m for m in marks_b if m[0] > split]
    upper = [m for m in marks_b if m[0] < split]
    assert [v for _, v in lower] == [3, 2, 1, 0] and [v for _, v in upper] == [25, 15, 5], (lower, upper)
    cal_lo, cal_hi = calibrate(lower), calibrate(upper)

    def conv(panel, y, at):
        cal = cal_a if panel == "A" else (cal_hi if y < split else cal_lo)
        return point(cal, y, VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope), at)

    # the x axis of each panel is broken (white diagonal strokes) between the 10% serum and No serum halves
    white = [(d["rect"].x0 + d["rect"].x1) / 2 for d in fig.drawings()
             if d.get("type") == "s" and _is(d.get("color"), (1, 1, 1)) and 2 < d["rect"].width < 3
             and 4 < d["rect"].height < 5]
    left, right = [x for x in white if x < ax_b], [x for x in white if x > ax_b]
    assert left and right, white
    breaks = [min(left), min(right)]
    nos = sorted(w[0] for w in fig.words() if w[4] == "No")
    assert len(nos) == 2 and breaks[0] < nos[0] < ax_b < breaks[1] < nos[1], (breaks, nos)
    half = {"A": breaks[0], "B": breaks[1]}

    # mean lines: coloured (or black) horizontal segments, clustered by (line, y) to one line each
    segs = {}
    for d in fig.drawings():
        r = d["rect"]
        if d.get("type") != "s" or r.height > 0.01 or r.width > 1.6:
            continue
        line = _line_of(d.get("color"))
        if line is None:
            continue
        panel = "A" if r.x0 < ax_b else "B"
        if r.x0 < half[panel] or r.x0 <= (ax_a if panel == "A" else ax_b) + 0.5:
            continue
        segs.setdefault((panel, line, round(r.y0, 2)), []).append((r.x0, r.x1))
    centres, means = {}, {}
    for (panel, line, y), xs in segs.items():
        x0, x1 = min(a for a, _ in xs), max(b for _, b in xs)
        if 15 < x1 - x0 < 18:
            assert (panel, line) not in centres, (panel, line, y)
            centres[(panel, line)] = (x0 + x1) / 2
            means[(panel, line)] = y
    assert len(centres) == 8, centres

    caps = {k: [] for k in centres}
    for d in fig.drawings():
        r = d["rect"]
        line = _line_of(d.get("color"))
        if d.get("type") == "s" and line and r.height < 0.01 and 7.8 < r.width < 8.6:
            cx = (r.x0 + r.x1) / 2
            for (panel, ln), c in centres.items():
                if ln == line and abs(c - cx) < 0.5:
                    caps[(panel, ln)].append(round(r.y0, 3))

    pts = {k: set() for k in centres}
    for d in fig.drawings():
        r = d["rect"]
        if d.get("type") != "f" or not (2.5 < r.width < 3.3 and 2.5 < r.height < 3.3):
            continue
        line = _line_of(d.get("fill"))
        if line is None:
            continue
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        panel = "A" if cx < ax_b else "B"
        if cx < half[panel]:
            continue
        c = centres[(panel, line)]
        assert abs(c - cx) < 12, (panel, line, cx, c)
        pts[(panel, line)].add((round(cx, 3), round(cy, 3)))

    per = {}
    for key in centres:
        panel = key[0]
        ps = sorted(pts[key], key=lambda p: (p[1], p[0]))
        g = {"points": [conv(panel, y, (x, y)) for x, y in ps], "countable": True, "bar": {}}
        m = conv(panel, means[key], (centres[key], means[key]))
        g["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
        cs = sorted(set(caps[key]))
        assert len(cs) == 2, (key, cs)
        e = conv(panel, cs[0], (centres[key], cs[0]))   # upper cap = upper end of the SEM bar
        g["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
        per[key] = g
    return {"groups": {lab: per[k] for lab, k in LABELS.items()}}
