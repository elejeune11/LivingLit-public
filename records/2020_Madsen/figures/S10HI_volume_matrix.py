"""Supplement Fig. X H and X I (s001 PDF p. 24): (H) cell volume [mm³] of papain-digested EHTs, cells from 3 EHTs
pooled per group, and (I) matrix protein [mg/mL] after papain digestion, n=3 EHTs per group; wild type (black) and
DNMT3A-/- (light blue), as labelled under each axis. Fig. X G is a photograph and gives no values.

Vector panel. Each measurement is a filled circle (H ~4.8 pt, I ~3.2 pt; drawn once filled and once stroked, only
the filled copy is used) in the group colour. Each group has a mean line (~36 pt, drawn as short segments); in I each
group also has an SEM bar: a vertical line with two ~18 pt caps (each cap drawn twice). H has one dot per group (the
pooled sample) and no SEM bar.

Each panel has its own linear y axis, calibrated from its black tick lines (~4.5 pt, ending at the axis) and the
numeric labels beside them. The two x ticks under each axis give the group centres, wild type left and DNMT3A-/-
right (the labels under the axis), which the script checks against the dot colours.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

COLOURS = {"wt": (0.0, 0.0, 0.0), "ko": (0.564, 0.748, 0.977)}
GROUP_ORDER = ["wt", "ko"]
PANELS = {"H": [10.0, 5.0, 0.0], "I": [1.5, 1.0, 0.5, 0.0]}  # expected tick values, top to bottom


def _is(c, rgb, tol=0.03):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _group_of_colour(c):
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
    assert len(axes) == 2, yticks

    # x ticks: black vertical strokes ~4.4 pt tall below the axis
    xticks = sorted(d["rect"].x0 for d in black if d["rect"].width < 0.01 and 4.2 < d["rect"].height < 4.6)
    assert len(xticks) == 4, xticks

    panels = {}
    for i, (name, ax) in enumerate(zip(PANELS, axes)):
        nxt = axes[i + 1] if i + 1 < len(axes) else float("inf")
        labels = fig.tick_marks("y", near=ax - 10, tol=8)
        marks = []
        for y in sorted(set(round(v, 3) for v in yticks[ax])):
            pos, v = min(labels, key=lambda m: abs(m[0] - y))
            assert abs(pos - y) < 3, (name, y, pos)
            marks.append((y, v))
        assert [v for _, v in marks] == PANELS[name], (name, marks)
        cal = calibrate(marks)
        cx = [x for x in xticks if ax < x < nxt]
        assert len(cx) == 2, (name, cx)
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
        j = min(range(2), key=lambda k: abs(cx[k] - x))
        return j if abs(cx[j] - x) < tol else None

    pts, mean_segs, caps = {}, {}, {}
    for d in fig.drawings():
        r = d["rect"]
        if d.get("type") == "f" and 2.8 < r.width < 5.2 and 2.8 < r.height < 5.2:
            g = _group_of_colour(d.get("fill"))
            if g is None:
                continue
            x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            name = panel_of(x)
            j = group_of(name, x, 9)
            assert j is not None, (name, x, y)
            assert GROUP_ORDER[j] == g, (name, j, g)
            pts.setdefault((name, j), set()).add((round(x, 3), round(y, 3)))
        elif d.get("type") == "s" and r.height < 0.01:
            g = _group_of_colour(d.get("color"))
            if g is None:
                continue
            xm = (r.x0 + r.x1) / 2
            name = panel_of(xm)
            if name is None:
                continue
            if 17 < r.width < 19:  # SEM cap, centred on the group's x tick
                j = group_of(name, xm, 0.5)
                assert j is not None and GROUP_ORDER[j] == g, (name, xm)
                caps.setdefault((name, j), set()).add(round(r.y0, 3))
            elif r.width < 1.7:  # a segment of a mean line (or of the x axis, which is filtered below)
                on_x_axis = abs(r.y0 - max(yticks[panels[name][0]])) < 0.3
                j = group_of(name, xm, 19)
                if j is not None and GROUP_ORDER[j] == g and not on_x_axis:
                    mean_segs.setdefault((name, j, round(r.y0, 2)), []).append((r.x0, r.x1))

    means = {}
    for (name, j, y), xs in mean_segs.items():
        x0, x1 = min(a for a, _ in xs), max(b for _, b in xs)
        if 34 < x1 - x0 < 38:
            assert (name, j) not in means, (name, j, y)
            means[(name, j)] = y

    out = {}
    for name in PANELS:
        cx = panels[name][3]
        for j, g in enumerate(GROUP_ORDER):
            ps = sorted(pts[(name, j)], key=lambda p: (p[1], p[0]))
            grp = {"points": [conv(name, y, (x, y)) for x, y in ps], "countable": True, "bar": {}}
            m = conv(name, means[(name, j)], (cx[j], means[(name, j)]))
            grp["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
            cs = sorted(caps.get((name, j), ()))
            if name == "I":
                assert len(cs) == 2, (name, j, cs)
                e = conv(name, cs[0], (cx[j], cs[0]))  # upper cap = upper end of the SEM bar
                grp["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
            else:
                assert not cs, (name, j, cs)  # H: pooled sample, no SEM bar
            out[f"{name}_{g}"] = grp
    return {"groups": out}
