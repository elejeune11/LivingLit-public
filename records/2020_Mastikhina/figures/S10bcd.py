"""Supplemental Fig. 10b-d (mmc2.pdf p. 10, panels "B", "C", "D"): force of contraction (mN/mm2), passive tension (kPa)
and excitation threshold (V/cm) for control, fibrotic and pirfenidone tissues made with cell line B.

The three panels are vector and sit side by side in one crop. Each panel has one y-axis path (one stroked path: the axis
line plus short horizontal tick stubs); panels are told apart by these paths, left to right (B, C, D), and a panel spans
from its axis to the next panel's axis. Tick labels are real text, matched by height to the tick stubs of their axis.
Markers are filled circles (four Bezier curves); some are drawn as a fill path plus a separate stroke path of the same
circle, so only filled paths are counted. Fill colour differs by group (black control, maroon fibrotic, grey-violet
pirfenidone); each group is the column of circles under its printed x-axis label in that panel, and the circle's colour
is checked against it. Mean and SEM are stroked black lines centred on the column: the widest horizontal line is the
mean, the narrower horizontal line above it is the upper SEM cap. In panel D (N = 2) the SEM caps pass through the two
points, which are separate paths and are read as points.

Every item of unit S10bcd compares two or three of the same three groups of one panel, so each group's one reading is
returned under one label per item (label = "<item suffix>|<group>").
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5  # vector reading uncertainty (02-audit, Reading figures)
# group: (printed x-axis label, marker fill RGB)
GROUPS = {
    "control": ("Control", (0.0, 0.0, 0.0)),
    "fibrotic": ("Fibrotic", (0.624, 0.016, 0.302)),
    "pirfenidone": ("Pirfenidone", (0.600, 0.576, 0.651)),
}
# panel: number of tick stubs on its y-axis (labels B: 0-5, C: 0-30, D: 0-4)
PANELS = {"force": 6, "passive": 4, "et": 5}
# label returned: (panel, group) it reads (one label per item and group of unit S10bcd)
LABELS = {
    "force_omni|control": ("force", "control"), "force_omni|fibrotic": ("force", "fibrotic"),
    "force_omni|pirfenidone": ("force", "pirfenidone"),
    "force_fib|fibrotic": ("force", "fibrotic"), "force_fib|control": ("force", "control"),
    "force_pirf_ctrl|pirfenidone": ("force", "pirfenidone"), "force_pirf_ctrl|control": ("force", "control"),
    "passive_omni|control": ("passive", "control"), "passive_omni|fibrotic": ("passive", "fibrotic"),
    "passive_omni|pirfenidone": ("passive", "pirfenidone"),
    "passive_fib|fibrotic": ("passive", "fibrotic"), "passive_fib|control": ("passive", "control"),
    "passive_pirf_ctrl|pirfenidone": ("passive", "pirfenidone"), "passive_pirf_ctrl|control": ("passive", "control"),
    "et|control": ("et", "control"), "et|fibrotic": ("et", "fibrotic"), "et|pirfenidone": ("et", "pirfenidone"),
}


def _close(a, b, tol=0.02):
    return a is not None and max(abs(x - y) for x, y in zip(a, b)) < tol


def _axes(fig):
    """The y-axis paths (tall, narrow, stroked), left to right: (tick stub page ys, axis right edge, axis left edge)."""
    cands = sorted((d for d in fig.drawings() if d["rect"].height > 80 and d["rect"].width < 10),
                   key=lambda d: d["rect"].x0)
    if len(cands) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y-axis paths, found {len(cands)}")
    out = []
    for ax in cands:
        ticks = [it[1].y for it in ax["items"]
                 if it[0] == "l" and abs(it[1].y - it[2].y) < 1e-6 and abs(it[1].x - it[2].x) > 3]
        out.append((ticks, ax["rect"].x1, ax["rect"].x0))
    return out


def _calibration(words, ticks, axis_x0, axis_x1, n_ticks):
    labels = {}
    for x0, y0, x1, y1, t in words:
        if x1 < axis_x1 and x0 > axis_x0 - 20:
            try:
                labels[(y0 + y1) / 2] = float(t)
            except ValueError:
                pass
    marks = []
    for ty in ticks:
        near = [(abs(wy - ty), v) for wy, v in labels.items() if abs(wy - ty) < 3]
        if len(near) != 1:
            raise ValueError(f"tick at {ty:.2f} matches {len(near)} labels")
        marks.append((ty, near[0][1]))
    if len(marks) != n_ticks:
        raise ValueError(f"expected {n_ticks} calibrated ticks, found {len(marks)}")
    return calibrate(marks)


def read(fig):
    drawings = fig.drawings()
    words = fig.words()
    axes = _axes(fig)
    circles = [d for d in drawings
               if len(d["items"]) == 4 and all(i[0] == "c" for i in d["items"])
               and 2 < d["rect"].width < 6 and d.get("fill") is not None]
    hlines = [d["rect"] for d in drawings
              if len(d["items"]) == 1 and d["items"][0][0] == "l"
              and _close(d.get("color"), (0, 0, 0)) and d["rect"].height < 1e-6 and d["rect"].width > 5]

    reading = {}
    used = 0
    for i, (panel, n_ticks) in enumerate(PANELS.items()):
        ticks, axis_x1, axis_x0 = axes[i]
        right = axes[i + 1][2] if i + 1 < len(axes) else fig.crop[2]
        cal = _calibration(words, ticks, axis_x0, axis_x1, n_ticks)
        unc = UNC_PT + cal.residual / abs(cal.slope)
        for group, (word, rgb) in GROUPS.items():
            w = [x for x in words if x[4] == word and axis_x1 < (x[0] + x[2]) / 2 < right]
            if len(w) != 1:
                raise ValueError(f"{panel}/{group}: expected one axis label {word!r}, found {len(w)}")
            wx = (w[0][0] + w[0][2]) / 2
            mine = [d for d in circles if abs((d["rect"].x0 + d["rect"].x1) / 2 - wx) < 12]
            if any(not _close(d.get("fill"), rgb) for d in mine):
                raise ValueError(f"{panel}/{group}: a marker under the label has another group's colour")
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
                raise ValueError(f"{panel}/{group}: expected one cap above and one below the mean, "
                                 f"found {len(above)}, {len(below)}")
            m = point(cal, my, unc, ((mean.x0 + mean.x1) / 2, my))
            u = point(cal, above[0].y0, unc, ((above[0].x0 + above[0].x1) / 2, above[0].y0))
            reading[(panel, group)] = {"points": pts, "countable": True,
                                       "bar": {"mean": [m["value"], m["lo"], m["hi"]],
                                               "error": [u["value"], u["lo"], u["hi"]]}}
    if used != len(circles):
        raise ValueError(f"{len(circles) - used} marker(s) sit under no group label")
    return {"groups": {label: reading[key] for label, key in LABELS.items()}}
