"""Fig. 2f (main.pdf p. 4): secreted BNP (pg/mL) by ELISA, control vs fibrotic, one point per seeding run (N = 4).

The panel is vector and drawn like Fig. 2e. Tick labels are glyph outlines (no text), so the printed labels
0, 500, 1000, 1500, 2000 are listed here and matched to the five tick stubs of the y-axis path, bottom to top.
Each tick stub is a thin filled rounded rectangle (a pair of horizontal edges); its centre is the pair's midpoint.
Markers are filled circles (closed paths of exactly four Bezier curves; each also has a slightly larger outline
path, which is ignored): black = control, maroon = fibrotic. The mean line and SEM caps are thin filled black
rounded rectangles centred on each group's marker column: the widest one is the mean, the narrower one above
it is the upper cap. The control SEM is so small that its caps overlap the mean line; they are still separate paths.
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5  # vector reading uncertainty (02-audit, Reading figures)
LABELS = [0, 500, 1000, 1500, 2000]  # printed y tick labels, bottom to top
GROUPS = {"control": (0.0, 0.0, 0.0), "fibrotic": (0.6235, 0.0157, 0.302)}  # marker fills (RGB 0-1)


def _close(a, b, tol=0.05):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) < tol


def _axis(fig):
    """The y-axis path: the tallest narrow filled path; returns its tick centres (page y), bottom first."""
    cands = [d for d in fig.drawings() if d["rect"].height > 100 and d["rect"].width < 10]
    ax = max(cands, key=lambda d: d["rect"].height)
    xr = ax["rect"].x1
    ys = sorted({round(p[1].y, 3) for p in ax["items"]
                 if p[0] == "l" and abs(p[1].y - p[2].y) < 1e-6 and abs(p[1].x - p[2].x) > 3})
    ticks = []
    while ys:
        y = ys.pop(0)
        mate = [v for v in ys if v - y < 2.0]
        if len(mate) != 1:
            raise ValueError(f"tick edge at {y} has no single mate")
        ys.remove(mate[0])
        ticks.append((y + mate[0]) / 2)
    return sorted(ticks, reverse=True), xr


def read(fig):
    ticks, axis_x = _axis(fig)
    if len(ticks) != len(LABELS):
        raise ValueError(f"found {len(ticks)} ticks, expected {len(LABELS)}")
    cal = calibrate(list(zip(ticks, LABELS)))
    unc = UNC_PT + cal.residual / abs(cal.slope)

    circles = [d for d in fig.drawings()
               if d["rect"].x0 > axis_x and len(d["items"]) == 4 and all(i[0] == "c" for i in d["items"])
               and 3 < d["rect"].width < 6]
    rects = [d["rect"] for d in fig.drawings()
             if d["rect"].x0 > axis_x and _close(d.get("fill"), (0, 0, 0)) and len(d["items"]) == 6
             and d["rect"].width > 5 * d["rect"].height]  # rounded rectangles (l, c, c, l, c, c)

    out = {}
    for label, rgb in GROUPS.items():
        mine = [d["rect"] for d in circles if _close(d.get("fill"), rgb)]
        pts = []
        for r in sorted(mine, key=lambda r: (r.y0 + r.y1) / 2):
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            pts.append(point(cal, cy, unc, (cx, cy)))
        xm = sum(p["at"][0] for p in pts) / len(pts)
        bars = [r for r in rects if abs((r.x0 + r.x1) / 2 - xm) < 8]
        mean = max(bars, key=lambda r: r.width)
        my = (mean.y0 + mean.y1) / 2
        caps = [r for r in bars if r.width < 0.75 * mean.width]
        above = [r for r in caps if (r.y0 + r.y1) / 2 < my]
        below = [r for r in caps if (r.y0 + r.y1) / 2 > my]
        if len(above) != 1 or len(below) != 1:
            raise ValueError(f"{label}: expected one cap above and one below the mean, found {len(above)}, {len(below)}")
        uy = (above[0].y0 + above[0].y1) / 2
        m = point(cal, my, unc, ((mean.x0 + mean.x1) / 2, my))
        u = point(cal, uy, unc, ((above[0].x0 + above[0].x1) / 2, uy))
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [u["value"], u["lo"], u["hi"]]}}
    return {"groups": out}
