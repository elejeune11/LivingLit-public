"""SI Fig. S5D: normalized maximal velocity of contraction (VC) and relaxation (VR), per aspect ratio.

The panel is one embedded raster image (about 149 dpi), tick labels included, so everything is read from a
300-dpi render of the crop. The y axis is calibrated from the nine tick marks on the left axis (0 to 4 in steps
of 0.5, as printed beside them). The bottom-axis tick marks split the plot into six columns, in printed order:
3:1 VC, 3:1 VR, 5:1 VC, 5:1 VR, 7:1 VC, 7:1 VR. Markers: green filled diamonds (3:1), black open squares (5:1),
magenta open squares with an X (7:1). Each column's marker mask is filled, opened to remove the 1-native-pixel
mean line, bracket lines and the X, and split into connected components, one per marker; a component much
larger than the others would be markers merged and is refused (countable False). The mean is the one thin
horizontal line of the marker colour, spanning most of the column, between the column's highest and lowest marker.
"""
import numpy as np
from scipy import ndimage

from livinglit.figures.source import calibrate, colour_mask, dark_mask, point

DPI = 300
# axis values of the left-axis tick marks, bottom to top, as printed beside them
TICK_VALUES = [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4]
COLUMNS = ["3:1 VC", "3:1 VR", "5:1 VC", "5:1 VR", "7:1 VC", "7:1 VR"]
GREEN, MAGENTA = (16, 96, 48), (224, 0, 128)
NATIVE_PX_PER_PT = 319 / 154.14  # embedded image width in px over its width on the page in pt


def _runs(idx):
    """Centres of runs of consecutive indices."""
    out, start = [], None
    for i, v in enumerate(idx):
        if start is None:
            start = v
        if i == len(idx) - 1 or idx[i + 1] != v + 1:
            out.append((start + v) / 2)
            start = None
    return out


def _frame(dark):
    h, w = dark.shape
    cols = dark.sum(0)
    rows = dark.sum(1)
    left = int(np.argmax(cols[: w // 3]))
    right = int(w // 3 * 2 + np.argmax(cols[w // 3 * 2:]))
    top = int(np.argmax(rows[: h // 3]))
    bottom = int(h // 3 * 2 + np.argmax(rows[h // 3 * 2:]))
    return left, right, top, bottom


def _marker_mask(img, label):
    if label.startswith("3:1"):
        m = colour_mask(img, GREEN, 60)
    elif label.startswith("7:1"):
        m = colour_mask(img, MAGENTA, 70)
    else:
        m = dark_mask(img, 100)
    return m


def read(fig):
    img, scale = fig.render(DPI)
    dark = dark_mask(img, 100)
    left, right, top, bottom = _frame(dark)
    # y ticks: short dark segments just inside the left axis
    band = dark[:, left + 3:left + 10].sum(1)
    ticks = _runs([i for i in range(len(band)) if band[i] >= 6])
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    ticks = sorted(ticks, reverse=True)  # bottom (0) first
    cal = calibrate([(fig.to_page(0, y, scale)[1], v) for y, v in zip(ticks, TICK_VALUES)])
    # x ticks on the bottom axis divide the six columns
    xb = dark[bottom - 12:bottom - 2, :].sum(0)
    xt = [x for x in _runs([i for i in range(len(xb)) if xb[i] >= 8]) if left + 5 < x < right - 5]
    if len(xt) != len(COLUMNS) - 1:
        raise ValueError(f"expected {len(COLUMNS) - 1} x ticks, found {len(xt)}")
    edges = [left + 2] + xt + [right - 1]
    # interval: 0.6 px at 300 dpi, plus half a native pixel of the embedded image, plus the calibration misfit
    unc_px = 0.6 + 0.5 * scale / NATIVE_PX_PER_PT
    unc_pt = unc_px / scale + cal.residual / abs(cal.slope)

    groups = {}
    for label, x0, x1 in zip(COLUMNS, edges[:-1], edges[1:]):
        x0, x1 = int(round(x0)) + 2, int(round(x1)) - 1
        sub = _marker_mask(img, label)[top + 3:bottom - 2, x0:x1]
        solid = ndimage.binary_fill_holes(sub)
        opened = ndimage.binary_opening(solid, structure=np.ones((9, 9)))
        lab, n = ndimage.label(opened)
        comps = []
        for i in range(1, n + 1):
            ys, xs = np.nonzero(lab == i)
            comps.append((len(ys), xs.mean() + x0, ys.mean() + top + 3))
        areas = [a for a, _, _ in comps]
        med = float(np.median(areas)) if areas else 0
        alone = all(0.6 * med <= a <= 1.4 * med for a in areas)
        pts = []
        for a, cx, cy in sorted(comps, key=lambda c: c[2]):
            px, py = fig.to_page(cx, cy, scale)
            pts.append(point(cal, py, unc_pt, (px, py)))
        # mean line: thin rows of the column's colour spanning a third or more of the column width outside the markers
        # (in 3:1 VC three diamonds sit on the line)
        raw = sub & ~opened
        widths = raw.sum(1)
        ylo = min(c[2] for c in comps) - top - 3 if comps else 0
        yhi = max(c[2] for c in comps) - top - 3 if comps else 0
        cand = [i for i in range(len(widths)) if ylo <= i <= yhi and widths[i] >= 0.35 * (x1 - x0)]
        runs = _runs(cand)
        g = {"points": pts if alone else [], "countable": alone}
        if len(runs) == 1:  # one line among the markers: the mean
            yrow = runs[0] + top + 3
            py = fig.to_page(0, yrow, scale)[1]
            v = cal.value(py)
            lo, hi = cal.interval(py, unc_pt)
            g["bar"] = {"mean": [v, min(lo, v), max(hi, v)]}
        groups[label] = g
    return {"groups": groups}
