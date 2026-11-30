"""Fig. 3a–c (left column) of 2019_Hoang: normalized beat rate per drug dose, individual points with mean and bar.

Raster (embedded image, ~300 dpi native). Each panel plots, per dose, filled circles (one per sample) over a
long horizontal mean line and a vertical bar with two shorter caps, all in the dose's colour (blue baseline,
red second column, green third column). The bar type is not stated in the legend or Methods.

Markers share their colour with the mean line and caps, so the colour mask is opened with an 11 px disk (the
lines are 3–5 px thick, the markers ~14 px across): what remains is the markers alone. A dose is countable only
when exactly three blobs remain and each has the area and size of one whole marker. The mean is the middle of
the three horizontal line segments (cap, mean, cap) of that colour; "error" is the top cap.
Axes are calibrated from the outward y tick marks found in the raster (values as printed beside them).
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
# panel regions in render px of the crop (x0, y0, x1, y1) and printed y tick values
PANELS = {
    "a": {"box": (0, 0, 613, 420), "y": [0, 0.5, 1, 1.5, 2]},
    "b": {"box": (0, 516, 613, 900), "y": [0, 0.5, 1, 1.5]},
    "c": {"box": (0, 935, 613, 1334), "y": [0, 0.5, 1, 1.5, 2]},
}
COLOURS = {"blue": (0, 0, 240), "red": (240, 0, 0), "green": (0, 185, 0)}
COLOUR_TOL = 90
N_PER_DOSE = 3
SINGLE_AREA = (110, 170)   # one whole marker after opening, px at 300 dpi
SINGLE_SIDE = (12, 16)
MIN_LINE = 35              # a cap or mean line is at least this many px long; a marker is ~14

# label (item/group) -> (panel, colour)
LABELS = {
    "F3a_beat_rate_1nM/alf_1": ("a", "red"),
    "F3a_beat_rate_1nM/alf_0": ("a", "blue"),
    "F3b_beat_rate_300nM/fle_300": ("b", "green"),
    "F3b_beat_rate_300nM/fle_0": ("b", "blue"),
    "F3c_beat_rate_10nM/iso_10": ("c", "red"),
    "F3c_beat_rate_10nM/iso_0": ("c", "blue"),
    "F3c_beat_rate_300nM/iso_300": ("c", "green"),
    "F3c_beat_rate_300nM/iso_0": ("c", "blue"),
}


def _runs(flags):
    """(start, end) of runs of True in a 1-D boolean array."""
    out, start = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def _longest_run(col):
    best = cur = 0
    for f in col:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best


def _y_axis(dark, values_y):
    """Column of the left axis line and the y calibration from its outward ticks."""
    h, w = dark.shape
    vcols = [_longest_run(dark[:, c]) for c in range(w)]
    lim = 0.6 * max(vcols)
    ax_c = min(c for c in range(w) if vcols[c] >= lim)
    while ax_c + 1 < w and vcols[ax_c + 1] >= lim:
        ax_c += 1
    rows = np.where(dark[:, ax_c])[0]
    top, bottom = rows.min(), rows.max()
    ytick = dark[top - 2:bottom + 3, ax_c - 9:ax_c - 4].any(axis=1)
    ys = [(a + b) / 2 + top - 2 for a, b in _runs(ytick)]
    if len(ys) != len(values_y):
        raise ValueError(f"y tick count mismatch: {len(ys)} vs {len(values_y)}")
    return ax_c, calibrate(list(zip(ys, sorted(values_y, reverse=True))))


def _hlines(mask):
    """Centre rows of horizontal line segments (rows whose longest run is ≥ MIN_LINE), top to bottom."""
    long = np.array([_longest_run(r) >= MIN_LINE for r in mask])
    return [(a + b) / 2 for a, b in _runs(long)]


def read(fig):
    img, scale = fig.render(DPI)
    unc0 = RASTER_UNCERTAINTY_PX_300DPI * (scale * 72 / DPI)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
    found = {}
    for name, p in PANELS.items():
        x0, y0, x1, y1 = p["box"]
        sub = img[y0:y1, x0:x1]
        ax_c, cal = _y_axis(dark_mask(sub), p["y"])
        unc = unc0 + cal.residual / abs(cal.slope)
        for col, rgb in COLOURS.items():
            m = colour_mask(sub, rgb, COLOUR_TOL)
            m[:, :ax_c + 3] = False
            opened = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, kernel)
            bl = blobs(opened, min_area=20)
            single = [b for b in bl if SINGLE_AREA[0] <= b["area"] <= SINGLE_AREA[1]
                      and SINGLE_SIDE[0] <= b["box"][2] <= SINGLE_SIDE[1]
                      and SINGLE_SIDE[0] <= b["box"][3] <= SINGLE_SIDE[1]]
            ok = len(single) == len(bl) == N_PER_DOSE
            single.sort(key=lambda b: (b["y"], b["x"]))
            pts = [point(cal, b["y"], unc, fig.to_page(b["x"] + x0, b["y"] + y0, scale)) for b in single] if ok else []
            lines = _hlines(m)
            bar = {}
            if len(lines) == 3:
                bar["mean"] = list(_val(cal, lines[1], unc))
                bar["error"] = list(_val(cal, lines[0], unc))
            found[(name, col)] = {"points": pts, "countable": ok, "bar": bar}
    groups = {}
    for label, key in LABELS.items():
        g = found[key]
        groups[label] = {"points": list(g["points"]), "countable": g["countable"], "bar": dict(g["bar"])}
    return {"groups": groups}


def _val(cal, pos, unc):
    v = cal.value(pos)
    lo, hi = cal.interval(pos, unc)
    return v, min(lo, v), max(hi, v)
