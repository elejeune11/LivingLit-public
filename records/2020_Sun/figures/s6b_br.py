"""Fig. S6b, beat rate (BPM) of single hiPSC-CMs on static flat (blue), dynamic (red) and static wrinkled (green) surfaces.

Vector plot: each group is a set of filled vector circles (points), a wide horizontal line (mean)
and a three-segment error bar (vertical line with two caps). Every point is its own circle at a
distinct position, so points are read exactly and counted. The y axis is calibrated from the black
major tick marks matched to the printed labels 0, 20, 40, 60, 80, 100.

Only flat and wrinkled are returned: they are the groups of the one pairwise item (S6b_BR); the
dynamic group is drawn but no item of this unit compares it pairwise.
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5
COLOURS = {"flat": (0.017, 0.198, 1.0), "wrinkled": (0.0, 0.779, 0.0)}


def _is(c, rgb, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _axis(fig):
    black = [d for d in fig.drawings() if d["type"] == "s" and _is(d.get("color"), (0, 0, 0))]
    yax = max((d for d in black if d["rect"].width < 0.01), key=lambda d: d["rect"].height)
    ax_x = yax["rect"].x0
    # major ticks: short horizontal lines ending at the axis, longer than the minor ones
    ticks = [d["rect"].y0 for d in black
             if d["rect"].height < 0.01 and 1.2 < d["rect"].width < 3 and abs(d["rect"].x1 - ax_x) < 0.1]
    labels = [(pos, v) for pos, v in fig.tick_marks("y")
              if any(w[4] == f"{v:g}" and ax_x - 15 < w[2] < ax_x and abs((w[1] + w[3]) / 2 - pos) < 0.01
                     for w in fig.words())]
    marks = []
    for pos, v in labels:
        t = min(ticks, key=lambda y: abs(y - pos))
        if abs(t - pos) > 1.5:
            raise ValueError(f"no tick mark beside label {v}")
        marks.append((t, v))
    if sorted(v for _, v in marks) != [0, 20, 40, 60, 80, 100]:
        raise ValueError(f"unexpected tick labels {marks}")
    return calibrate(marks), ax_x


def _group(fig, rgb, cal, unc, ax_x):
    ds = [d for d in fig.drawings() if d["rect"].x0 > ax_x]
    dots = [d["rect"] for d in ds if d["type"] == "f" and _is(d.get("fill"), rgb)
            and 2 < d["rect"].width < 3.5 and 2 < d["rect"].height < 3.5]
    pts = sorted(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2) for r in dots)
    if len(set((round(x, 2), round(y, 2)) for x, y in pts)) != len(pts):
        raise ValueError("two markers at the same position")
    strokes = [d for d in ds if d["type"] == "s" and _is(d.get("color"), rgb)]
    means = [d["rect"] for d in strokes if len(d["items"]) == 1 and d["rect"].height < 0.01]
    errs = [d for d in strokes if len(d["items"]) == 3]
    if len(means) != 1 or len(errs) != 1:
        raise ValueError(f"expected one mean line and one error bar, found {len(means)} and {len(errs)}")
    mean_y = means[0].y0
    eb = errs[0]["rect"]
    xc = (means[0].x0 + means[0].x1) / 2
    top = eb.y0  # upper end of the error bar (smaller page y = larger value)

    def val(y):
        p = point(cal, y, unc, (xc, y))
        return [p["value"], p["lo"], p["hi"]]

    return {
        "points": [point(cal, y, unc, (x, y)) for x, y in pts],
        "countable": True,
        "bar": {"mean": val(mean_y), "error": val(top)},
    }


def read(fig):
    cal, ax_x = _axis(fig)
    unc = UNC_PT + cal.residual / abs(cal.slope)
    return {"groups": {k: _group(fig, rgb, cal, unc, ax_x) for k, rgb in COLOURS.items()}}
