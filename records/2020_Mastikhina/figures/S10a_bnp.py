"""Supplemental Fig. 10a (mmc2.pdf p. 10, panel "A"): secreted BNP (pg/mL) for control, fibrotic and pirfenidone tissues
made with cell line B.

The panel is vector. Tick labels 0-1500 are real text, matched by height to the four tick stubs of the y-axis path (one
stroked path: the axis line plus four short horizontal ticks). Markers are filled circles (four Bezier curves) whose fill
colour differs by group (black control, maroon fibrotic, grey-violet pirfenidone); each group is the column of circles under
its printed x-axis label, and the circle's colour is checked against it. Mean and SEM are stroked black lines centred on the
column: the widest horizontal line is the mean, the narrower horizontal line above it is the upper SEM cap.

Every item of unit S10a compares two or three of the same three groups, so each group's one reading is returned under one
label per item (label = "<item suffix>|<group>").
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5  # vector reading uncertainty (02-audit, Reading figures)
# group: (first word of the printed x-axis label, marker fill RGB)
GROUPS = {
    "control": ("Control", (0.0, 0.0, 0.0)),
    "fibrotic": ("Fibrotic", (0.624, 0.016, 0.302)),
    "pirfenidone": ("Pirfenidone", (0.686, 0.667, 0.725)),
}
# label returned: group it reads (one label per item and group of unit S10a)
LABELS = {
    "omni|control": "control", "omni|fibrotic": "fibrotic", "omni|pirfenidone": "pirfenidone",
    "fib|fibrotic": "fibrotic", "fib|control": "control",
    "pirf|pirfenidone": "pirfenidone", "pirf|fibrotic": "fibrotic",
    "pirf_ctrl|pirfenidone": "pirfenidone", "pirf_ctrl|control": "control",
}
N_TICKS = 4


def _close(a, b, tol=0.02):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) < tol


def _axis(fig):
    """The y-axis path (tall, narrow, stroked) and its tick stubs' page y, with the right edge of the axis."""
    cands = [d for d in fig.drawings() if d["rect"].height > 80 and d["rect"].width < 10]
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
               and 2 < d["rect"].width < 6]
    hlines = [d["rect"] for d in fig.drawings()
              if d["rect"].x0 > axis_x and len(d["items"]) == 1 and d["items"][0][0] == "l"
              and _close(d.get("color"), (0, 0, 0)) and d["rect"].height < 1e-6 and d["rect"].width > 5]
    words = fig.words()

    reading = {}
    used = 0
    for group, (word, rgb) in GROUPS.items():
        w = [x for x in words if x[4] == word]
        if len(w) != 1:
            raise ValueError(f"{group}: expected one axis label {word!r}, found {len(w)}")
        wx = (w[0][0] + w[0][2]) / 2
        mine = [d for d in circles if abs((d["rect"].x0 + d["rect"].x1) / 2 - wx) < 12]
        if any(not _close(d.get("fill"), rgb) for d in mine):
            raise ValueError(f"{group}: a marker under the label has another group's colour")
        used += len(mine)
        pts = []
        for r in sorted((d["rect"] for d in mine), key=lambda r: (r.y0 + r.y1) / 2):
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            pts.append(point(cal, cy, unc, (cx, cy)))
        bars = [r for r in hlines if abs((r.x0 + r.x1) / 2 - wx) < 8]
        mean = max(bars, key=lambda r: r.width)
        my = mean.y0
        above = [r for r in bars if r.width < 0.75 * mean.width and r.y0 < my]
        below = [r for r in bars if r.width < 0.75 * mean.width and r.y0 > my]
        if len(above) != 1 or len(below) != 1:
            raise ValueError(f"{group}: expected one cap above and one below the mean, found {len(above)}, {len(below)}")
        m = point(cal, my, unc, ((mean.x0 + mean.x1) / 2, my))
        u = point(cal, above[0].y0, unc, ((above[0].x0 + above[0].x1) / 2, above[0].y0))
        reading[group] = {"points": pts, "countable": True,
                          "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [u["value"], u["lo"], u["hi"]]}}
    if used != len(circles):
        raise ValueError(f"{len(circles) - used} marker(s) sit under no group label")
    return {"groups": {label: reading[g] for label, g in LABELS.items()}}
