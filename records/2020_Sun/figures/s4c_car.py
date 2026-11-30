"""Fig. S4c, cell aspect ratio on static flat (blue), dynamic (red) and static wrinkled (green) surfaces.

Vector box plots (box = q1..q3, line = median, whisker caps at the lowest and highest points)
with every point drawn as its own filled vector circle (no two at the same position), so the
points are read exactly and counted. The y axis is calibrated from the black tick marks
matched to the printed tick labels 0, 5, 10, 15, 20.

Each group feeds two pairwise items (dynamic vs flat, wrinkled vs flat, wrinkled vs dynamic);
a figures.yaml label links to one item, so every group is returned under one label per item.
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5
COLOURS = {"flat": (0.0, 0.0, 1.0), "dynamic": (1.0, 0.0, 0.0), "wrinkled": (0.0, 0.753, 0.0)}
LABELS = {  # label -> group colour key
    "dyn_flat.dynamic": "dynamic", "dyn_flat.flat": "flat",
    "wr_flat.wrinkled": "wrinkled", "wr_flat.flat": "flat",
    "wr_dyn.wrinkled": "wrinkled", "wr_dyn.dynamic": "dynamic",
}


def _is(c, rgb, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _axis(fig):
    ds = fig.drawings()
    black = [d for d in ds if d["type"] == "s" and _is(d.get("color"), (0, 0, 0))]
    # the y axis is the tallest vertical black line; tick marks are short horizontal lines touching it on the right
    yax = max((d for d in black if d["rect"].width < 0.01), key=lambda d: d["rect"].height)
    ax_x = yax["rect"].x0
    ticks = [(d["rect"].y0) for d in black
             if d["rect"].height < 0.01 and d["rect"].width < 3 and abs(d["rect"].x0 - ax_x) < 0.1]
    labels = [(pos, v) for pos, v in fig.tick_marks("y") if pos > yax["rect"].y0 - 5 and pos < yax["rect"].y1 + 5]
    labels = [(pos, v) for pos, v in labels
              if any(w[4] == f"{v:g}" and w[2] < ax_x and w[2] > ax_x - 10 for w in fig.words())]
    marks = []
    for pos, v in labels:
        t = min(ticks, key=lambda y: abs(y - pos))
        if abs(t - pos) > 1.5:
            raise ValueError(f"no tick mark beside label {v}")
        marks.append((t, v))
    if sorted(v for _, v in marks) != [0, 5, 10, 15, 20]:
        raise ValueError(f"unexpected tick labels {marks}")
    return calibrate(marks), ax_x


def _group(fig, rgb, cal, unc, ax_x):
    ds = [d for d in fig.drawings() if d["rect"].x0 > ax_x]
    dots = [d["rect"] for d in ds if d["type"] == "f" and _is(d.get("fill"), rgb)
            and 0.8 < d["rect"].width < 2 and 0.8 < d["rect"].height < 2]
    pts = sorted(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) for r in dots)
    if len(set((round(x, 2), round(y, 2)) for x, y in pts)) != len(pts):
        raise ValueError("two markers at the same position")
    strokes = [d for d in ds if d["type"] == "s" and _is(d.get("color"), rgb)]
    boxes = [d["rect"] for d in strokes if d["items"][0][0] == "re"]
    if len(boxes) != 1:
        raise ValueError(f"expected one box, found {len(boxes)}")
    box = boxes[0]
    xc = (box.x0 + box.x1) / 2
    hlines = [d["rect"] for d in strokes if d["items"][0][0] == "l" and d["rect"].height < 0.01]
    meds = [r for r in hlines if abs(r.width - box.width) < 0.05 and box.y0 - 0.01 <= r.y0 <= box.y1 + 0.01]
    caps = sorted((r for r in hlines if 0.3 * box.width < r.width < 0.7 * box.width), key=lambda r: r.y0)
    if len(meds) != 1 or len(caps) != 2:
        raise ValueError(f"expected 1 median line and 2 caps, found {len(meds)} and {len(caps)}")

    def val(y):
        p = point(cal, y, unc, (xc, y))
        return [p["value"], p["lo"], p["hi"]]

    return {
        "points": [point(cal, y, unc, (x, y)) for x, y in pts],
        "countable": True,
        "bar": {"q3": val(box.y0), "q1": val(box.y1), "median": val(meds[0].y0),
                "whisker_hi": val(caps[0].y0), "whisker_lo": val(caps[1].y0)},
    }


def read(fig):
    cal, ax_x = _axis(fig)
    unc = UNC_PT + cal.residual / abs(cal.slope)
    per = {k: _group(fig, rgb, cal, unc, ax_x) for k, rgb in COLOURS.items()}
    return {"groups": {label: per[k] for label, k in LABELS.items()}}
