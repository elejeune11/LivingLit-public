"""Supplement Fig. XV E (s001 PDF p. 29): glycolytic capacity, wild type vs DNMT3A-/- cardiomyocytes.

Vector panel, ECAR (mpH/min/30 K cells). Each well is a filled circle (~2.9 pt, 4-curve path, drawn once
filled and once stroked; only the filled copy is used): black = Wild-type, blue = DNMT3A -/- (legend circles
above panel D, outside this crop). Each group has a mean line (a horizontal chain of ~1.44 pt segments in the
group colour) and an error bar (vertical line in the group colour with an 18.7 pt cap at each end; the legend
does not say SD or SEM). A black chain over both groups is the "ns" bracket; the x axis is a black chain at 0.

The y axis is calibrated from the four major tick lines (black, ~5.9 pt) paired with the nearest numeric
label word to their left; the three minor ticks (~3.1 pt) are not used.

Panel D (ECAR time course) plots one mean per group per time point, with no wells and no error bars, so it is
not read (02-audit, Reading figures: points only).
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLACK = (0.0, 0.0, 0.0)
BLUE = (0.341, 0.341, 0.977)
COLOURS = {"wt": BLACK, "ko": BLUE}


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def read(fig):
    draws = fig.drawings()
    labels = []
    for w in fig.words():
        try:
            labels.append(((w[1] + w[3]) / 2, float(w[4]), w[2]))
        except ValueError:
            pass
    ticks = sorted(set(round(d["rect"].y0, 3) for d in draws if d.get("type") == "s" and _is(d.get("color"), BLACK)
                       and d["rect"].height < 0.01 and 5.5 < d["rect"].width < 6.3))
    marks = []
    for y in ticks:
        pos, v, x1 = min(labels, key=lambda m: abs(m[0] - y))
        assert abs(pos - y) < 3, (y, pos)
        marks.append((y, v))
    assert len(marks) == len(labels) >= 3, (marks, labels)
    cal = calibrate(marks)
    unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)
    zero_y = [m[0] for m in marks if m[1] == 0][0]

    out = {}
    for g, rgb in COLOURS.items():
        dots = sorted(set(((round((d["rect"].x0 + d["rect"].x1) / 2, 3), round((d["rect"].y0 + d["rect"].y1) / 2, 3))
                           for d in draws if d.get("type") == "f" and _is(d.get("fill"), rgb)
                           and 2.5 < d["rect"].width < 3.3 and 2.5 < d["rect"].height < 3.3)),
                      key=lambda p: (p[1], p[0]))
        assert dots, g
        dx0, dx1 = min(p[0] for p in dots) - 10, max(p[0] for p in dots) + 10
        cx = sum(p[0] for p in dots) / len(dots)
        # mean line: a horizontal chain of short segments in the group colour (~37.7 pt long) centred on the
        # group's dots; the x axis (at 0) and the "ns" bracket (~64 pt, spanning both groups) are not
        rows = {}
        for d in draws:
            r = d["rect"]
            if d.get("type") == "s" and _is(d.get("color"), rgb) and r.height < 0.01 and r.width < 2 \
                    and abs(r.y0 - zero_y) > 1.5:
                rows.setdefault(round(r.y0, 3), []).append(r)
        chains = [y for y, rs in rows.items() if len(rs) >= 15
                  and 30 < max(r.x1 for r in rs) - min(r.x0 for r in rs) < 45
                  and abs((max(r.x1 for r in rs) + min(r.x0 for r in rs)) / 2 - cx) < 5]
        assert len(chains) == 1, (g, chains)
        # error bar: one vertical line in the group colour; its top end is the upper end of the bar
        vert = [d["rect"] for d in draws if d.get("type") == "s" and _is(d.get("color"), rgb)
                and d["rect"].width < 0.01 and d["rect"].height > 2 and dx0 <= d["rect"].x0 <= dx1]
        assert len(vert) == 1, (g, vert)
        top = vert[0].y0
        m = point(cal, chains[0], unc, (cx, chains[0]))
        e = point(cal, top, unc, (vert[0].x0, top))
        out[g] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in dots],
            "countable": True,
            "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]},
        }
    return {"groups": out}
