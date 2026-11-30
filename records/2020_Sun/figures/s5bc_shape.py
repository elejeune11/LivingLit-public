"""Fig. S5b (cell area, µm²) and S5c (cell shape index) on static flat (blue), dynamic (red) and
static wrinkled (green) surfaces (SI page 7).

Two vector box plots side by side (box = q1..q3, line inside = median, one path holding both
whiskers with caps), with every point drawn as its own filled vector circle (no two at the same
position), so the points are read exactly and counted. Each y axis is calibrated from the black
tick marks on its axis line matched to the printed tick labels just left of it
(b: 0..2500 step 500; c: 0.0..1.0 step 0.2).

Each group feeds one or two pairwise items (area: wrinkled vs dynamic; CSI: wrinkled vs flat,
wrinkled vs dynamic); a figures.yaml label links to one item, so a group is returned under one
label per item. Panel S5a (perimeter) is not read: its only item is the omnibus S5a_PER.
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5
COLOURS = {"flat": (0.017, 0.198, 1.0), "dynamic": (1.0, 0.149, 0.0), "wrinkled": (0.0, 0.779, 0.0)}
PANELS = [  # left to right in the crop: (name, expected tick values)
    ("area", [0, 500, 1000, 1500, 2000, 2500]),
    ("csi", [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]),
]
LABELS = {  # label -> (panel, group colour key)
    "area.wr_dyn.wrinkled": ("area", "wrinkled"), "area.wr_dyn.dynamic": ("area", "dynamic"),
    "csi.wr_flat.wrinkled": ("csi", "wrinkled"), "csi.wr_flat.flat": ("csi", "flat"),
    "csi.wr_dyn.wrinkled": ("csi", "wrinkled"), "csi.wr_dyn.dynamic": ("csi", "dynamic"),
}


def _is(c, rgb, tol=0.03):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _axes(fig):
    ds = fig.drawings()
    black = [d for d in ds if d["type"] == "s" and _is(d.get("color"), (0, 0, 0))]
    yaxes = sorted((d["rect"] for d in black if d["rect"].width < 0.01 and d["rect"].height > 50),
                   key=lambda r: r.x0)
    if len(yaxes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {len(yaxes)}")
    out = {}
    for i, ((name, expected), yax) in enumerate(zip(PANELS, yaxes)):
        ax_x = yax.x0
        right = yaxes[i + 1].x0 - 20 if i + 1 < len(yaxes) else float("inf")
        ticks = [d["rect"].y0 for d in black if d["rect"].height < 0.01 and d["rect"].width < 1.5
                 and abs(d["rect"].x1 - ax_x) < 0.1]
        labels = []
        for x0, y0, x1, y1, t in fig.words():
            if not (ax_x - 20 < x1 < ax_x):
                continue
            try:
                v = float(t)
            except ValueError:
                continue
            labels.append(((y0 + y1) / 2, v))
        marks = []
        for pos, v in labels:
            t = min(ticks, key=lambda y: abs(y - pos))
            if abs(t - pos) > 1.5:
                raise ValueError(f"no tick mark beside label {v}")
            marks.append((t, v))
        if sorted(v for _, v in marks) != expected:
            raise ValueError(f"{name}: unexpected tick labels {marks}")
        out[name] = (calibrate(marks), ax_x, right)
    return out


def _group(fig, rgb, cal, unc, ax_x, right):
    ds = [d for d in fig.drawings() if ax_x < d["rect"].x0 < right]
    dots = [d["rect"] for d in ds if d["type"] == "f" and d["items"][0][0] == "c" and _is(d.get("fill"), rgb)
            and 1.5 < d["rect"].width < 2.5 and 1.5 < d["rect"].height < 2.5]
    pts = sorted(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) for r in dots)
    if len(set((round(x, 2), round(y, 2)) for x, y in pts)) != len(pts):
        raise ValueError("two markers at the same position")
    strokes = [d for d in ds if d["type"] == "s" and _is(d.get("color"), rgb)]
    boxes = [d["rect"] for d in strokes if d["items"][0][0] == "re"]
    whisk = [d for d in strokes if d["items"][0][0] == "l"]
    if len(boxes) != 1 or len(whisk) != 1:
        raise ValueError(f"expected one box and one whisker path, found {len(boxes)} and {len(whisk)}")
    box = boxes[0]
    xc = (box.x0 + box.x1) / 2
    segs = [(it[1], it[2]) for it in whisk[0]["items"]]
    hz = [(a, b) for a, b in segs if abs(a.y - b.y) < 0.01]
    meds = [a.y for a, b in hz if abs(abs(b.x - a.x) - box.width) < 0.1]
    caps = sorted(a.y for a, b in hz if 0.2 * box.width < abs(b.x - a.x) < 0.5 * box.width)
    if len(meds) != 1 or len(caps) != 2:
        raise ValueError(f"expected 1 median line and 2 caps, found {len(meds)} and {len(caps)}")

    def val(y):
        p = point(cal, y, unc, (xc, y))
        return [p["value"], p["lo"], p["hi"]]

    return {
        "points": [point(cal, y, unc, (x, y)) for x, y in pts],
        "countable": True,
        "bar": {"q3": val(box.y0), "q1": val(box.y1), "median": val(meds[0]),
                "whisker_hi": val(caps[0]), "whisker_lo": val(caps[1])},
    }


def read(fig):
    per = {}
    for name, (cal, ax_x, right) in _axes(fig).items():
        unc = UNC_PT + cal.residual / abs(cal.slope)
        for k, rgb in COLOURS.items():
            per[(name, k)] = _group(fig, rgb, cal, unc, ax_x, right)
    return {"groups": {label: per[key] for label, key in LABELS.items()}}
