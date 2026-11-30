"""Fig. 2e–h of 2019_Hoang: per-cluster scatter of nonlinear metrics against beat rate and contraction velocity.

Raster (embedded image, ~300 dpi native). Each panel plots one marker per cluster per day (n = 6 per day),
coloured by day. Panel e: steady correlation dimension (y) vs beat rate (x); f: steady correlation vs
contraction velocity (µm/s); g: mean capacity dimension vs beat rate; h: mean capacity vs contraction velocity.

Axes are calibrated from the outward tick marks found in the raster (values as printed beside them).
A day's markers in a panel are countable only when exactly six blobs of that colour each stand alone
(single-marker area and size); otherwise the group is returned with countable False and no points.
Within a panel, the y-reading and x-reading of the same marker share the same index.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
# panel regions in render px of the crop (x0, y0, x1, y1) and printed tick values
PANELS = {
    "e": {"box": (0, 0, 760, 490), "y": [0, 0.5, 1, 1.5, 2, 2.5], "x": [20, 30, 40, 50, 60, 70]},
    "f": {"box": (760, 0, 1563, 490), "y": [0, 0.5, 1, 1.5, 2, 2.5], "x": [0, 5, 10, 15, 20, 25, 30]},
    "g": {"box": (0, 490, 760, 980), "y": [1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8], "x": [20, 30, 40, 50, 60, 70]},
    "h": {"box": (760, 490, 1563, 980), "y": [1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8], "x": [0, 5, 10, 15, 20, 25, 30]},
}
COLOURS = {"day9": (37, 107, 180), "day13": (0, 172, 70), "day19": (250, 0, 0), "day24": (250, 190, 0)}
N_PER_DAY = 6
SINGLE_AREA = (105, 145)   # one whole marker, px at 300 dpi (legend markers are ~87 px and lie outside the axes)
SINGLE_SIDE = 14

# label -> (panel, axis, day); one label per item and day
LABELS = {
    "steady_correlation/day9": ("e", "y", "day9"),
    "steady_correlation/day13": ("f", "y", "day13"),
    "steady_correlation/day19": ("e", "y", "day19"),
    "steady_correlation/day24": ("e", "y", "day24"),
    "mean_capacity/day9": ("g", "y", "day9"),
    "mean_capacity/day13": ("h", "y", "day13"),
    "mean_capacity/day19": ("g", "y", "day19"),
    "mean_capacity/day24": ("g", "y", "day24"),
    "beat_rate/day9": ("e", "x", "day9"),
    "beat_rate/day13": ("e", "x", "day13"),
    "beat_rate/day19": ("e", "x", "day19"),
    "beat_rate/day24": ("e", "x", "day24"),
    "contraction_velocity/day9": ("f", "x", "day9"),
    "contraction_velocity/day13": ("f", "x", "day13"),
    "contraction_velocity/day19": ("h", "x", "day19"),
    "contraction_velocity/day24": ("f", "x", "day24"),
}


def _runs(flags):
    """Centres of runs of True in a 1-D boolean array."""
    out, start = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            out.append((start + i - 1) / 2)
            start = None
    return out


def _longest_run(col):
    best = cur = 0
    for f in col:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best


def _axes(dark, values_x, values_y):
    """Left (y) axis column, bottom (x) axis row, tick centres along each; calibrations."""
    h, w = dark.shape
    vcols = [_longest_run(dark[:, c]) for c in range(w)]
    lim = 0.6 * max(vcols)
    ax_c = min(c for c in range(w) if vcols[c] >= lim)
    while ax_c + 1 < w and vcols[ax_c + 1] >= lim:
        ax_c += 1  # rightmost column of the (possibly 2-px) axis line
    hrows = [_longest_run(dark[r, :]) for r in range(h)]
    limr = 0.6 * max(hrows)
    ax_r = max(r for r in range(h) if hrows[r] >= limr)
    while ax_r - 1 >= 0 and hrows[ax_r - 1] >= limr:
        ax_r -= 1  # top row of the axis line
    # outward ticks: y ticks left of the axis line, x ticks below it
    ytick = dark[:ax_r + 4, ax_c - 8:ax_c - 3].any(axis=1)
    ys = _runs(ytick)
    xtick = dark[ax_r + 5:ax_r + 9, ax_c - 4:].any(axis=0)
    xs = [x + ax_c - 4 for x in _runs(xtick)]
    if len(ys) != len(values_y) or len(xs) != len(values_x):
        raise ValueError(f"tick count mismatch: y {len(ys)} vs {len(values_y)}, x {len(xs)} vs {len(values_x)}")
    caly = calibrate(list(zip(ys, sorted(values_y, reverse=True))))
    calx = calibrate(list(zip(xs, sorted(values_x))))
    return ax_c, ax_r, calx, caly


def read(fig):
    img, scale = fig.render(DPI)
    unc0 = RASTER_UNCERTAINTY_PX_300DPI * (scale * 72 / DPI)
    panels = {}
    for name, p in PANELS.items():
        x0, y0, x1, y1 = p["box"]
        sub = img[y0:y1, x0:x1]
        ax_c, ax_r, calx, caly = _axes(dark_mask(sub), p["x"], p["y"])
        uncx = unc0 + calx.residual / abs(calx.slope)
        uncy = unc0 + caly.residual / abs(caly.slope)
        days = {}
        for day, rgb in COLOURS.items():
            bl = [b for b in blobs(colour_mask(sub, rgb, 60), min_area=20)
                  if b["x"] > ax_c + 3 and b["y"] < ax_r - 3]
            bl = [b for b in bl if not (b["x"] < ax_c + 60 and b["area"] < SINGLE_AREA[0] and b["box"][2] <= 11)]  # legend
            single = [b for b in bl if SINGLE_AREA[0] <= b["area"] <= SINGLE_AREA[1]
                      and b["box"][2] <= SINGLE_SIDE and b["box"][3] <= SINGLE_SIDE]
            ok = len(single) == len(bl) == N_PER_DAY
            single.sort(key=lambda b: (b["x"], b["y"]))
            days[day] = (ok, single)
        panels[name] = (x0, y0, calx, caly, uncx, uncy, days)

    groups = {}
    for label, (pn, axis, day) in LABELS.items():
        x0, y0, calx, caly, uncx, uncy, days = panels[pn]
        ok, single = days[day]
        pts = []
        if ok:
            for b in single:
                at = fig.to_page(b["x"] + x0, b["y"] + y0, scale)
                if axis == "y":
                    pts.append(point(caly, b["y"], uncy, at))
                else:
                    pts.append(point(calx, b["x"], uncx, at))
        groups[label] = {"points": pts, "countable": ok}
    return {"groups": groups}
