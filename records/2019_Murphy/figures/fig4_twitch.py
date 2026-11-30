"""Fig. 4b–d (main article, page 7): dot plots of developed force, +dF/dt and −dF/dt, normalised to mean control.

Vector figure. Red filled circles = hCM-only control, blue filled triangles = hCSC-supplemented (legend).
Tick labels are outlined glyphs (no text layer), so tick POSITIONS come from the vector tick marks and the
tick VALUES are the printed labels (b: 0..5 step 1; c, d: 0..10 step 2); the lowest tick coincides with the
x-axis line. Category order (Control left, Supplemented right) is from the printed axis labels.
Bars: the long horizontal line is the mean, the upper of the two short caps is the upper end of the SD bar.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

RED = (1.0, 0.15, 0.01)
BLUE = (0.25, 0.38, 0.88)

# panel name -> (sub-rectangle in page points, tick values bottom to top)
PANELS = {
    "DF": ((300.0, 440.0, 539.0, 545.0), [0, 1, 2, 3, 4, 5]),
    "pdFdt": ((120.0, 565.0, 300.0, 668.0), [0, 2, 4, 6, 8, 10]),
    "ndFdt": ((300.0, 565.0, 539.0, 668.0), [0, 2, 4, 6, 8, 10]),
}
GROUPS = ["ctrl", "csc"]  # left to right on the x axis


def _inside(x, y, r):
    return r[0] <= x <= r[2] and r[1] <= y <= r[3]


def _lines(fig, r):
    """Straight stroked segments inside r: (x0, y0, x1, y1, width)."""
    out = []
    for d in fig.drawings():
        if d.get("type") != "s":
            continue
        for it in d["items"]:
            if it[0] != "l":
                continue
            p, q = it[1], it[2]
            if _inside(p.x, p.y, r) and _inside(q.x, q.y, r):
                out.append((min(p.x, q.x), min(p.y, q.y), max(p.x, q.x), max(p.y, q.y), d.get("width") or 0))
    return out


def _panel(fig, rect, values):
    segs = _lines(fig, rect)
    # y axis: the longest vertical segment
    vert = [s for s in segs if abs(s[0] - s[2]) < 0.01]
    axis = max(vert, key=lambda s: s[3] - s[1])
    ax_x, ax_bottom = axis[0], axis[3]
    # y ticks: short horizontal segments ending on the axis, left of it
    ticks = sorted({round(s[1], 3) for s in segs if abs(s[1] - s[3]) < 0.01 and abs(s[2] - ax_x) < 0.05
                    and (s[2] - s[0]) < 3}, reverse=True)
    if len(ticks) != len(values):
        raise ValueError(f"expected {len(values)} y ticks, found {len(ticks)}")
    if abs(ticks[0] - ax_bottom) > 0.05:
        raise ValueError("lowest tick is not at the x axis")
    cal = calibrate(list(zip(ticks, values)))
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    # x category ticks: short vertical segments hanging below the x axis, right of the y axis
    cats = sorted({round(s[0], 3) for s in vert if s[0] > ax_x + 1 and abs(s[1] - ax_bottom) < 0.05
                   and (s[3] - s[1]) < 3})
    if len(cats) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} category ticks, found {len(cats)}")
    # error-bar lines: thin horizontal segments centred on a category
    horiz = [s for s in segs if abs(s[1] - s[3]) < 0.01 and (s[2] - s[0]) > 5 and s[1] < ax_bottom - 0.05]
    out = {}
    for g, cx, colour in zip(GROUPS, cats, (RED, BLUE)):
        mks = [(x, y) for x, y in fig.markers(fill=colour, tol=0.03) if _inside(x, y, rect)]
        mks = [(x, y) for x, y in mks if min(cats, key=lambda c: abs(c - x)) == cx]
        pts = [point(cal, y, unc, (x, y)) for x, y in sorted(mks)]
        mine = [s for s in horiz if abs((s[0] + s[2]) / 2 - cx) < 0.5]
        mean = max(mine, key=lambda s: s[2] - s[0])
        caps = [s for s in mine if s is not mean]
        if len(caps) != 2:
            raise ValueError(f"expected 2 error-bar caps for {g}, found {len(caps)}")
        top = min(caps, key=lambda s: s[1])
        m, e = point(cal, mean[1], unc, (cx, mean[1])), point(cal, top[1], unc, (cx, top[1]))
        out[g] = {"points": pts, "countable": True,
                  "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}}
    return out


def read(fig):
    groups = {}
    for name, (rect, values) in PANELS.items():
        for g, v in _panel(fig, rect, values).items():
            groups[f"{name}_{g}"] = v
    return {"groups": groups}
