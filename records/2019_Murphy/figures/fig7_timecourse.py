"""Fig. 7a–b (main article, page 9): dot plots of developed force (a) and passive force (b) on days 6, 8 and 10.

Vector figure. Red filled circles = hCM-only control, blue filled triangles = hCSC-supplemented (legend in b).
Values normalised to mean hCM-only control at the corresponding time point (legend). Tick labels are outlined
glyphs (no text layer), so tick POSITIONS come from the vector tick marks and tick VALUES are the printed
labels (a: 0..5 step 1; b: 0..2.5 step 0.5); the lowest tick coincides with the x-axis line.
Each panel has six mean lines (long horizontal segments), left to right: Day 6 control, Day 6 supplemented,
Day 8 control, Day 8 supplemented, Day 10 control, Day 10 supplemented (printed category labels and colours).
A marker belongs to the nearest mean line of its own colour. The upper of the two short caps on a mean line is
the upper end of the SD bar. Legend keys (a marker with a legend label glyph immediately to its right at the
same height) are excluded. One red shape 0.9 pt wide lying on the x axis of panel a is not a marker (markers
are 4.1 pt) and is excluded by a minimum marker size.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

RED = (1.0, 0.15, 0.01)
BLUE = (0.25, 0.38, 0.88)
MIN_MARKER = 2.0  # pt; real markers are 3.7-4.1 pt

# panel name -> (sub-rectangle in page points, tick values bottom to top)
PANELS = {
    "DF": ((140.0, 420.0, 300.0, 530.0), [0, 1, 2, 3, 4, 5]),
    "PF": ((315.0, 420.0, 475.0, 530.0), [0, 0.5, 1.0, 1.5, 2.0, 2.5]),
}
SLOTS = [("ctrl", "d6", RED), ("csc", "d6", BLUE), ("ctrl", "d8", RED),
         ("csc", "d8", BLUE), ("ctrl", "d10", RED), ("csc", "d10", BLUE)]


def _inside(x, y, r):
    return r[0] <= x <= r[2] and r[1] <= y <= r[3]


def _lines(fig, r):
    """Straight stroked segments inside r: (x0, y0, x1, y1)."""
    out = []
    for d in fig.drawings():
        if d.get("type") != "s":
            continue
        for it in d["items"]:
            if it[0] != "l":
                continue
            p, q = it[1], it[2]
            if _inside(p.x, p.y, r) and _inside(q.x, q.y, r):
                out.append((min(p.x, q.x), min(p.y, q.y), max(p.x, q.x), max(p.y, q.y)))
    return out


def _markers(fig, rect, colour):
    out = []
    for d in fig.drawings():
        f, r = d.get("fill"), d["rect"]
        if f is None or d.get("type") != "f" or max(abs(a - b) for a, b in zip(f, colour)) > 0.03:
            continue
        if not (MIN_MARKER <= r.width <= 8 and MIN_MARKER <= r.height <= 8):
            continue
        x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if _inside(x, y, rect):
            out.append((round(x, 3), round(y, 3)))
    return sorted(set(out))


def _legend_label_rects(fig):
    """Filled black glyph runs at least 15 pt wide and under 8 pt tall (legend words), as rects."""
    return [d["rect"] for d in fig.drawings() if d.get("type") == "f" and d.get("fill")
            and max(d["fill"]) < 0.05 and d["rect"].width > 15 and d["rect"].height < 8]


def _is_legend(x, y, labels):
    return any(0 < r.x0 - x < 25 and abs((r.y0 + r.y1) / 2 - y) < 3 for r in labels)


def _panel(fig, rect, values, labels):
    segs = _lines(fig, rect)
    vert = [s for s in segs if abs(s[0] - s[2]) < 0.01]
    axis = max(vert, key=lambda s: s[3] - s[1])
    ax_x, ax_bottom = axis[0], axis[3]
    ticks = sorted({round(s[1], 3) for s in segs if abs(s[1] - s[3]) < 0.01 and abs(s[2] - ax_x) < 0.05
                    and (s[2] - s[0]) < 3}, reverse=True)
    if len(ticks) != len(values):
        raise ValueError(f"expected {len(values)} y ticks, found {len(ticks)}")
    if abs(ticks[0] - ax_bottom) > 0.05:
        raise ValueError("lowest tick is not at the x axis")
    cal = calibrate(list(zip(ticks, values)))
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    horiz = [s for s in segs if abs(s[1] - s[3]) < 0.01 and s[0] > ax_x + 1 and s[1] < ax_bottom - 0.05]
    means = sorted([s for s in horiz if 10 < (s[2] - s[0]) < 13], key=lambda s: s[0])
    if len(means) != len(SLOTS):
        raise ValueError(f"expected {len(SLOTS)} mean lines, found {len(means)}")
    centres = [(s[0] + s[2]) / 2 for s in means]
    mk = {RED: [m for m in _markers(fig, rect, RED) if not _is_legend(*m, labels)],
          BLUE: [m for m in _markers(fig, rect, BLUE) if not _is_legend(*m, labels)]}
    out = {}
    for i, (g, day, colour) in enumerate(SLOTS):
        own = [j for j, s in enumerate(SLOTS) if s[2] == colour]
        mine_pts = [(x, y) for x, y in mk[colour] if min(own, key=lambda j: abs(centres[j] - x)) == i]
        pts = [point(cal, y, unc, (x, y)) for x, y in sorted(mine_pts)]
        cx, mean = centres[i], means[i]
        caps = [s for s in horiz if s is not mean and 4 < (s[2] - s[0]) < 7 and abs((s[0] + s[2]) / 2 - cx) < 0.5]
        if len(caps) != 2:
            raise ValueError(f"expected 2 error-bar caps for {g}_{day}, found {len(caps)}")
        top = min(caps, key=lambda s: s[1])
        m, e = point(cal, mean[1], unc, (cx, mean[1])), point(cal, top[1], unc, (cx, top[1]))
        out[f"{g}_{day}"] = {"points": pts, "countable": True,
                             "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}}
    return out


def read(fig):
    labels = _legend_label_rects(fig)
    groups = {}
    for name, (rect, values) in PANELS.items():
        for g, v in _panel(fig, rect, values, labels).items():
            groups[f"{name}_{g}"] = v
    return {"groups": groups}
