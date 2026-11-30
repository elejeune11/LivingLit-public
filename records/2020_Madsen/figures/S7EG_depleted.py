"""Supplement Fig. VII E-G (s001 PDF p. 21): (E) frequency and (F) force, both normalized to control EHTs in
standard medium, and (G) RR scatter of EHTs cultured in lipoprotein-deficient serum (LDS) or dialyzed serum;
isogenic control (orange) and DNMT3A-/- #1 (light blue), as in the figure legend at the top of the page.

Vector panel. Each EHT is a filled circle (~3.2 pt, drawn once filled and once stroked; only the filled copy is
used) in the line's colour. Each group has a mean line (~10 pt, drawn as short segments), and an SEM bar: a
vertical line with two ~5 pt caps (each cap drawn twice), all in the group colour.

Each panel has its own linear y axis, calibrated from its black tick lines (~4.5 pt, ending at the axis) and the
numeric labels beside them. The four x ticks under each axis give the group centres; left to right they are
LDS and Dialysis of the isogenic control, then LDS and Dialysis of DNMT3A-/- #1 (the labels under the axis), which
the script checks against the dot colours. The dashed black line at 1.0 in E and F is the control reference.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

COLOURS = {"iso": (1.0, 0.502, 0.0), "ko1": (0.564, 0.748, 0.977)}
GROUP_ORDER = [("iso", "lds"), ("iso", "dia"), ("ko1", "lds"), ("ko1", "dia")]
PANELS = "EFG"


def _is(c, rgb, tol=0.03):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _line_of(c):
    for k, rgb in COLOURS.items():
        if _is(c, rgb):
            return k
    return None


def read(fig):
    black = [d for d in fig.drawings() if d.get("type") == "s" and _is(d.get("color"), (0, 0, 0))]

    # y tick lines: black horizontal strokes ~4.5 pt wide; their right end is the y axis
    yticks = {}
    for d in black:
        r = d["rect"]
        if r.height < 0.01 and 4.3 < r.width < 4.7:
            yticks.setdefault(round(r.x1, 1), []).append(r.y0)
    axes = sorted(yticks)
    assert len(axes) == 3, yticks

    # x ticks: black vertical strokes ~4.4 pt tall below the axis
    xticks = sorted((d["rect"].x0, d["rect"].y0) for d in black
                    if d["rect"].width < 0.01 and 4.2 < d["rect"].height < 4.6)
    assert len(xticks) == 12, xticks

    panels = {}
    for i, (name, ax) in enumerate(zip(PANELS, axes)):
        nxt = axes[i + 1] if i + 1 < len(axes) else float("inf")
        labels = fig.tick_marks("y", near=ax - 12, tol=8)
        marks = []
        for y in sorted(set(round(v, 3) for v in yticks[ax])):
            pos, v = min(labels, key=lambda m: abs(m[0] - y))
            assert abs(pos - y) < 3, (name, y, pos)
            marks.append((y, v))
        expected = [2.5, 2.0, 1.5, 1.0, 0.5, 0.0] if name in "EF" else [2.0, 1.5, 1.0, 0.5, 0.0]
        assert [v for _, v in marks] == expected, (name, marks)
        cal = calibrate(marks)
        cx = [x for x, _ in xticks if ax < x < nxt]
        assert len(cx) == 4, (name, cx)
        panels[name] = (ax, nxt, cal, cx)

    def panel_of(x):
        for name, (ax, nxt, _, _) in panels.items():
            if ax < x < nxt:
                return name
        return None

    def conv(name, y, at):
        cal = panels[name][2]
        return point(cal, y, VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope), at)

    def group_of(name, x, tol):
        cx = panels[name][3]
        j = min(range(4), key=lambda k: abs(cx[k] - x))
        return j if abs(cx[j] - x) < tol else None

    pts, mean_segs, caps = {}, {}, {}
    for d in fig.drawings():
        r = d["rect"]
        if d.get("type") == "f" and 2.8 < r.width < 3.6 and 2.8 < r.height < 3.6:
            line = _line_of(d.get("fill"))
            if line is None:
                continue
            x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            name = panel_of(x)
            j = group_of(name, x, 7)
            assert j is not None, (name, x, y)
            assert GROUP_ORDER[j][0] == line, (name, j, line)
            pts.setdefault((name, j), set()).add((round(x, 3), round(y, 3)))
        elif d.get("type") == "s" and r.height < 0.01:
            line = _line_of(d.get("color"))
            if line is None:
                continue
            xm = (r.x0 + r.x1) / 2
            name = panel_of(xm)
            if name is None:
                continue
            if 4.8 < r.width < 5.3:  # cap, centred on the group's x tick
                j = group_of(name, xm, 0.5)
                assert j is not None and GROUP_ORDER[j][0] == line, (name, xm)
                caps.setdefault((name, j), set()).add(round(r.y0, 3))
            elif r.width < 1.7:  # a segment of a mean line
                j = group_of(name, xm, 6)
                if j is not None and GROUP_ORDER[j][0] == line:
                    mean_segs.setdefault((name, j, round(r.y0, 2)), []).append((r.x0, r.x1))

    means = {}
    for (name, j, y), xs in mean_segs.items():
        x0, x1 = min(a for a, _ in xs), max(b for _, b in xs)
        if 9 < x1 - x0 < 11.5:
            assert (name, j) not in means, (name, j, y)
            means[(name, j)] = y

    out = {}
    for name in PANELS:
        cx = panels[name][3]
        for j, (line, serum) in enumerate(GROUP_ORDER):
            ps = sorted(pts[(name, j)], key=lambda p: (p[1], p[0]))
            g = {"points": [conv(name, y, (x, y)) for x, y in ps], "countable": True, "bar": {}}
            m = conv(name, means[(name, j)], (cx[j], means[(name, j)]))
            g["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
            cs = sorted(caps.get((name, j), ()))
            assert len(cs) == 2, (name, j, cs)
            e = conv(name, cs[0], (cx[j], cs[0]))  # upper cap = upper end of the SEM bar
            g["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
            out[f"{name}_{line}_{serum}"] = g
    return {"groups": out}
