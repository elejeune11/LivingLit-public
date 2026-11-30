"""Supplemental Fig. 7c (mmc2.pdf p. 7, panel "C"): secreted BNP (pg/mL), Monolayer (2D): fibrotic, Losartan 1uM,
Carvedilol 50nM.

The panel is vector. Tick labels 0-500 are real text, matched by height to the six tick stubs of the y-axis path
(one stroked path: the axis line plus six short horizontal ticks). Markers are filled circles (four Bezier curves):
maroon = fibrotic, light grey-violet = Losartan 1uM, darker grey-violet = Carvedilol 50nM (two distinct fills); each
group's column is checked against the x of its printed x-axis label. Mean and SEM are stroked black lines centred on
the column: the widest horizontal line is the mean, the narrower horizontal lines above and below are the SEM caps.
Same drawing structure as panels A and B (figures/S7a_bnp.py, figures/S7b_bnp.py).
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5  # vector reading uncertainty (02-audit, Reading figures)
N_TICKS = 6  # printed labels 0, 100, 200, 300, 400, 500
GROUPS = {  # label: (marker fill RGB 0-1, first word of the printed x-axis label)
    "fibrotic": ((0.624, 0.016, 0.302), "Fibrotic"),
    "losartan": ((0.686, 0.667, 0.725), "Losartan"),
    "carvedilol": ((0.600, 0.576, 0.651), "Carvedilol"),
}


def _close(a, b, tol=0.02):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) < tol


def _axis(fig):
    """The y-axis path (tall, narrow, stroked) and its tick stubs' page y, with the right edge of the axis."""
    cands = [d for d in fig.drawings() if d["rect"].height > 100 and d["rect"].width < 10]
    if len(cands) != 1:
        raise ValueError(f"expected one y-axis path, found {len(cands)}")
    ax = cands[0]
    ticks = [it[1].y for it in ax["items"]
             if it[0] == "l" and abs(it[1].y - it[2].y) < 1e-6 and abs(it[1].x - it[2].x) > 3]
    return ticks, ax["rect"].x1


def _calibration(fig, ticks, axis_x):
    words = {}
    for x0, y0, x1, y1, t in fig.words():
        if x1 < axis_x:
            try:
                words[(y0 + y1) / 2] = float(t)
            except ValueError:
                pass
    marks = []
    for ty in ticks:
        near = [(abs(wy - ty), v) for wy, v in words.items() if abs(wy - ty) < 3]
        if len(near) != 1:
            raise ValueError(f"tick at {ty:.2f} matches {len(near)} labels")
        marks.append((ty, near[0][1]))
    if len(marks) != N_TICKS:
        raise ValueError(f"expected {N_TICKS} calibrated ticks, found {len(marks)}")
    return calibrate(marks)


def read(fig):
    ticks, axis_x = _axis(fig)
    cal = _calibration(fig, ticks, axis_x)
    unc = UNC_PT + cal.residual / abs(cal.slope)

    circles = [d for d in fig.drawings()
               if d["rect"].x0 > axis_x and len(d["items"]) == 4 and all(i[0] == "c" for i in d["items"])
               and 3 < d["rect"].width < 6]
    hlines = [d["rect"] for d in fig.drawings()
              if d["rect"].x0 > axis_x and len(d["items"]) == 1 and d["items"][0][0] == "l"
              and _close(d.get("color"), (0, 0, 0)) and d["rect"].height < 1e-6 and d["rect"].width > 5]
    words = fig.words()

    unmatched = [d for d in circles if not any(_close(d.get("fill"), rgb) for rgb, _ in GROUPS.values())]
    if unmatched:
        raise ValueError(f"{len(unmatched)} circle(s) with a fill matching no group")

    out = {}
    for label, (rgb, word) in GROUPS.items():
        mine = [d["rect"] for d in circles if _close(d.get("fill"), rgb)]
        pts = []
        for r in sorted(mine, key=lambda r: (r.y0 + r.y1) / 2):
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            pts.append(point(cal, cy, unc, (cx, cy)))
        xm = sum(p["at"][0] for p in pts) / len(pts)
        w = [x for x in words if x[4] == word]
        if len(w) != 1 or abs((w[0][0] + w[0][2]) / 2 - xm) > 8:
            raise ValueError(f"{label}: marker column at x={xm:.1f} does not sit over its axis label {word!r}")
        bars = [r for r in hlines if abs((r.x0 + r.x1) / 2 - xm) < 8]
        mean = max(bars, key=lambda r: r.width)
        my = mean.y0
        above = [r for r in bars if r.width < 0.75 * mean.width and r.y0 < my]
        below = [r for r in bars if r.width < 0.75 * mean.width and r.y0 > my]
        if len(above) != 1 or len(below) != 1:
            raise ValueError(f"{label}: expected one cap above and one below the mean, found {len(above)}, {len(below)}")
        m = point(cal, my, unc, ((mean.x0 + mean.x1) / 2, my))
        u = point(cal, above[0].y0, unc, ((above[0].x0 + above[0].x1) / 2, above[0].y0))
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [u["value"], u["lo"], u["hi"]]}}
    # The one fibrotic group is the reference of both items (S7c_losartan, S7c_carvedilol); a figure link names one
    # item, so the same reading is returned under one label per item.
    fib = out.pop("fibrotic")
    out["fibrotic_vs_losartan"] = fib
    out["fibrotic_vs_carvedilol"] = fib
    return {"groups": out}
