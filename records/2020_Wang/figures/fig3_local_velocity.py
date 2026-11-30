"""Fig. 3b, c, d, g (journal p. 5): local contraction and relaxation velocity (µm/s), box plots with dots.

Every panel is vector. Each group (blue = thick side "Thick", red = thin side "Thin") is drawn as a box (one filled
path: an outer rectangle with the inner outline cut out, so a box edge lies midway between the outer and inner
rectangles), a median bar (one thin rectangle across the box), two whisker caps (thin rectangles narrower than the
box) and one small filled circle per data point. The y axis of each panel is one filled path: the axis line and six
tick rectangles; the tick values are the printed labels left of each tick (digits are separate words and are joined).

Only the panels whose groups are needed are read: b contraction, b relaxation, c contraction, d contraction,
d relaxation and g relaxation. A panel is found as the y-axis path nearest a nominal page position.
"""
from livinglit.figures.source import calibrate, point, VECTOR_UNCERTAINTY_PT

BLUE = (0.22, 0.32, 0.64)
RED = (0.93, 0.12, 0.14)
SIDES = {"Thick": BLUE, "Thin": RED}
# panel key: (nominal x of the y-axis line, nominal top of the axis), page points
PANELS = {
    "b contraction": (77.5, 375.6),
    "b relaxation": (201.5, 375.4),
    "c contraction": (77.8, 463.3),
    "d contraction": (77.0, 556.4),
    "d relaxation": (199.5, 556.2),
    "g relaxation": (454.8, 556.8),
}


def _same(c, ref, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _axis(drs, nx, ny):
    """The y-axis path (seven rectangles: axis line + six ticks) nearest (nx, ny)."""
    cands = [d for d in drs if d.get("fill") and max(d["fill"]) < 0.2 and len(d["items"]) == 7
             and all(it[0] == "re" for it in d["items"]) and d["rect"].height > 40]
    best = min(cands, key=lambda d: abs(d["rect"].x0 - nx) + abs(d["rect"].y0 - ny))
    if abs(best["rect"].x0 + 1 - nx) > 5 or abs(best["rect"].y0 - ny) > 5:
        raise ValueError(f"no y axis near {(nx, ny)}")
    return best


def _calibration(fig, ax):
    rects = [it[1] for it in ax["items"]]
    line = max(rects, key=lambda r: r.height)
    ticks = [r for r in rects if r is not line]
    words = fig.words()
    marks = []
    for t in ticks:
        yc = (t.y0 + t.y1) / 2
        ws = sorted((w for w in words if abs((w[1] + w[3]) / 2 - yc) < 2.0 and t.x0 - 12 < w[0] and w[2] <= t.x0 + 0.5),
                    key=lambda w: w[0])
        if not ws:
            raise ValueError(f"no label at tick y={yc:.1f}")
        marks.append((yc, float("".join(w[4] for w in ws))))
    if len(marks) != 6:
        raise ValueError(f"found {len(marks)} ticks")
    return calibrate(marks), line


def _group(fig, drs, cal, x_lo, x_hi, y_lo, y_hi, rgb, unc):
    inside = [d for d in drs if _same(d.get("fill"), rgb) and x_lo < d["rect"].x0 and d["rect"].x1 < x_hi
              and y_lo < d["rect"].y0 and d["rect"].y1 < y_hi]
    dots = [d for d in inside if d["type"] == "fs" and d["rect"].width < 3 and d["rect"].height < 3
            and all(it[0] == "c" for it in d["items"])]
    boxes = [d for d in inside if len(d["items"]) == 9 and d["items"][0][0] == "re"]
    if len(boxes) != 1:
        raise ValueError(f"found {len(boxes)} boxes")
    box = boxes[0]
    outer = box["items"][0][1]
    inner_ys = [p.y for it in box["items"][1:] for p in it[1:3]]
    inner_top, inner_bot = min(inner_ys), max(inner_ys)
    # half the outline's thickness: the inner outline's corner cut (outer edge to inner edge)
    q3_y = (outer.y0 + inner_top) / 2
    q1_y = (outer.y1 + inner_bot) / 2
    bars = [d["rect"] for d in inside if len(d["items"]) == 1 and d["items"][0][0] == "re" and d["rect"].height < 1.2]
    medians = [r for r in bars if r.width > 0.8 * outer.width]
    caps = [r for r in bars if 0.3 * outer.width < r.width < 0.7 * outer.width]
    if len(medians) != 1 or len(caps) != 2:
        raise ValueError(f"found {len(medians)} medians and {len(caps)} whisker caps")
    xc = (outer.x0 + outer.x1) / 2

    def at(y):
        p = point(cal, y, unc, (xc, y))
        return [p["value"], p["lo"], p["hi"]]

    med = medians[0]
    cy = sorted((r.y0 + r.y1) / 2 for r in caps)
    pts = []
    for d in sorted(dots, key=lambda d: ((d["rect"].y0 + d["rect"].y1) / 2, d["rect"].x0)):
        r = d["rect"]
        c = ((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        pts.append(point(cal, c[1], unc, c))
    return {"points": pts, "countable": True,
            "bar": {"median": at((med.y0 + med.y1) / 2), "q1": at(q1_y), "q3": at(q3_y),
                    "whisker_lo": at(cy[1]), "whisker_hi": at(cy[0])}}


def read(fig):
    drs = fig.drawings()
    groups = {}
    for key, (nx, ny) in PANELS.items():
        ax = _axis(drs, nx, ny)
        cal, line = _calibration(fig, ax)
        unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
        x0, top, bottom = line.x1, line.y0 - 3, line.y1 + 3
        x_mid = x0 + 45  # the x axis is ~89 pt long; Thick sits in the left half, Thin in the right
        for (side, rgb), (a, b) in zip(SIDES.items(), [(x0, x_mid), (x_mid, x0 + 95)]):
            groups[f"{key} {side}"] = _group(fig, drs, cal, a, b, top, bottom, rgb, unc)
    return {"groups": groups}
