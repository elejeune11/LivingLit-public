"""Supplement Fig. XIII B-E (s001 PDF p. 27): Seahorse Mito Stress readouts, wild type vs DNMT3A-/- cardiomyocytes.

Vector panels B (basal respiration), C (maximal respiration), D (non-mitochondrial respiration) and E (ATP
production), all in OCR (pmol/min/30 K cells). Each well is a filled circle (~2.9 pt, 4-curve path, drawn
once filled and once stroked; only the filled copy is used): black = Wild-type, blue = DNMT3A -/- (legend
squares at the top of the page, checked below). Each group has a mean line (a ~37.7 pt horizontal chain of
~1.44 pt segments in the group colour) and an SEM bar (vertical line in the group colour with an 18.7 pt
cap at each end). The axis line and baseline are also chains of short black segments.

Panel A (OCR time course) shows only per-time-point means with error bars (5.8 pt squares), no wells; it is
not read. Each panel is found from its title word under the x axis ("Basal", "Maximal",
"Non-mitochondrial", "ATP"); its y axis is calibrated from its major tick lines (black, ~5.9 pt) paired with
the nearest numeric label to their left.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

BLACK = (0.0, 0.0, 0.0)
BLUE = (0.341, 0.341, 0.977)
PANELS = {"Basal": "basal", "Maximal": "maximal", "Non-mitochondrial": "nonmito", "ATP": "atp"}
COLOURS = {"wt": BLACK, "ko": BLUE}


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _legend(fig):
    """Legend squares (8.6 pt) and the word to the right of each: black must be Wild-type, blue DNMT3A."""
    words = fig.words()
    for g, rgb, text in (("wt", BLACK, "Wild-type"), ("ko", BLUE, "DNMT3A")):
        sq = [d["rect"] for d in fig.drawings() if d.get("type") == "f" and _is(d.get("fill"), rgb)
              and 8.0 < d["rect"].width < 9.2]
        assert len(sq) == 1, (g, sq)
        r = sq[0]
        right = [w for w in words if w[0] > r.x1 and abs((w[1] + w[3]) / 2 - (r.y0 + r.y1) / 2) < 4]
        assert min(right, key=lambda w: w[0])[4] == text, (g, right)


def _panel_box(fig, title):
    """(x0, x1, y0, y1, labels) of the plot whose title word is `title`: its y tick labels are the numeric words
    right-aligned in the nearest column left of the title centre and above it."""
    tw = [w for w in fig.words() if w[4] == title]
    assert len(tw) == 1, (title, tw)
    tx0, ty0 = (tw[0][0] + tw[0][2]) / 2, tw[0][1]   # title centre (x), title top (y)
    nums = []
    for w in fig.words():
        try:
            v = float(w[4])
        except ValueError:
            continue
        if w[2] < tx0 and ty0 - 120 < w[1] < ty0:
            nums.append((round(w[2], 1), (w[1] + w[3]) / 2, v))
    col = max(n[0] for n in nums)                       # the label column nearest the title
    labels = [(y, v) for x1, y, v in nums if abs(x1 - col) < 0.5]
    return col, col + 150.0, ty0 - 120.0, ty0, labels


def read(fig):
    _legend(fig)
    out = {}
    draws = fig.drawings()
    for title, key in PANELS.items():
        x0, x1, y0, y1, labels = _panel_box(fig, title)

        def inside(r):
            return x0 <= r.x0 and r.x1 <= x1 and y0 <= r.y0 and r.y1 <= y1

        ticks = sorted(set(round(d["rect"].y0, 3) for d in draws if d.get("type") == "s" and inside(d["rect"])
                           and _is(d.get("color"), BLACK) and d["rect"].height < 0.01
                           and 5.5 < d["rect"].width < 6.3 and d["rect"].x1 < x0 + 10))
        marks = []
        for y in ticks:
            pos, v = min(labels, key=lambda m: abs(m[0] - y))
            assert abs(pos - y) < 3, (title, y, pos)
            marks.append((y, v))
        assert len(marks) == len(labels) >= 3, (title, marks, labels)
        cal = calibrate(marks)
        unc = VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope)
        zero_y = [m[0] for m in marks if m[1] == 0][0]

        for g, rgb in COLOURS.items():
            dots = sorted(set(((round((d["rect"].x0 + d["rect"].x1) / 2, 3), round((d["rect"].y0 + d["rect"].y1) / 2, 3))
                               for d in draws if d.get("type") == "f" and _is(d.get("fill"), rgb) and inside(d["rect"])
                               and 2.5 < d["rect"].width < 3.3 and 2.5 < d["rect"].height < 3.3)),
                          key=lambda p: (p[1], p[0]))
            assert dots, (title, g)
            dx0, dx1 = min(p[0] for p in dots) - 10, max(p[0] for p in dots) + 10
            cx = sum(p[0] for p in dots) / len(dots)
            # mean line: horizontal chain of short segments in the group colour over the dots, not the baseline
            rows = {}
            for d in draws:
                r = d["rect"]
                if d.get("type") == "s" and _is(d.get("color"), rgb) and inside(r) and r.height < 0.01 \
                        and r.width < 2 and dx0 <= r.x0 and r.x1 <= dx1 and abs(r.y0 - zero_y) > 1.5:
                    rows.setdefault(round(r.y0, 3), []).append(r)
            chains = [y for y, rs in rows.items() if len(rs) >= 15]
            assert len(chains) == 1, (title, g, chains)
            # SEM bar: vertical line in the group colour over the dots; its top end is the upper end of the bar
            vert = [d["rect"] for d in draws if d.get("type") == "s" and _is(d.get("color"), rgb) and inside(d["rect"])
                    and d["rect"].width < 0.01 and d["rect"].height > 2 and dx0 <= d["rect"].x0 <= dx1]
            assert len(vert) == 1, (title, g, vert)
            top = vert[0].y0
            m = point(cal, chains[0], unc, (cx, chains[0]))
            e = point(cal, top, unc, (vert[0].x0, top))
            out[f"{key}_{g}"] = {
                "points": [point(cal, y, unc, (x, y)) for x, y in dots],
                "countable": True,
                "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]},
            }
    return {"groups": out}
