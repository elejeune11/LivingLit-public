"""SI Fig. S6A: force (μN) of LifeAct-labeled and not-labeled cells (5:1), one marker per cell, line at the mean.

The plot is one embedded raster image (about 130 dpi: 224 px over 124.3 pt); the y tick labels are vector text
laid over it, and the axis has no tick marks. The y axis is calibrated from the five tick labels (0 to 0.2): each
label's position is the vertical centre of its rendered ink, taken inside the word box the PDF gives for it
(digit ink, not the font box). The plot frame (the dark lines spanning the crop) bounds the search. Markers:
red filled circles (LifeAct labeled, left half of the frame) and blue filled squares (not labeled, right half).
Each colour's mask is opened with a square larger than the mean line's thickness and smaller than a marker, which
removes the mean line, and split into connected components, one per marker; a component far from the median
marker area would be markers merged and is refused (countable False). The mean is the thin row band of the
marker colour wider than a third of the half-frame that the opening removed.
"""
import numpy as np
from scipy import ndimage

from livinglit.figures.source import calibrate, colour_mask, dark_mask, point

DPI = 300
RED, BLUE = (220, 30, 40), (50, 70, 150)
GROUPS = [("LifeAct labeled", RED), ("not labeled", BLUE)]
TICK_VALUES = {"0", "0.05", "0.1", "0.15", "0.2"}
NATIVE_PX_PER_PT = 224 / 124.26  # embedded image width in px over its width on the page in pt


def _runs(idx):
    """(start, end) of runs of consecutive indices."""
    out, start = [], None
    for i, v in enumerate(idx):
        if start is None:
            start = v
        if i == len(idx) - 1 or idx[i + 1] != v + 1:
            out.append((start, v))
            start = None
    return out


def read(fig):
    img, scale = fig.render(DPI)
    dark = dark_mask(img, 120)
    h, w = dark.shape
    cx0, cy0 = fig.crop[0], fig.crop[1]

    # y calibration from the ink centre of each tick label
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        if t not in TICK_VALUES:
            continue
        a, b = int((x0 - cx0) * scale), int(np.ceil((x1 - cx0) * scale))
        r0, r1 = int((y0 - cy0) * scale), int(np.ceil((y1 - cy0) * scale))
        rows = np.nonzero(dark[r0:r1, a:b].any(1))[0]
        if len(rows) == 0:
            raise ValueError(f"no ink for tick label {t}")
        centre = r0 + (rows[0] + rows[-1]) / 2
        marks.append((fig.to_page(0, centre, scale)[1], float(t)))
    if len(marks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick labels, found {len(marks)}")
    cal = calibrate(marks)

    # plot frame: dark columns and rows spanning most of the crop
    cols = np.nonzero(dark.sum(0) > 0.6 * h)[0]
    left, right = int(cols.min()), int(cols.max())
    rows = np.nonzero(dark[:, left:right].sum(1) > 0.8 * (right - left))[0]
    top, bottom = int(rows.min()), int(rows.max())
    mid = (left + right) // 2

    # interval: 0.6 px at 300 dpi, plus half a native pixel of the embedded image, plus the calibration misfit
    unc_px = 0.6 + 0.5 * scale / NATIVE_PX_PER_PT
    unc_pt = unc_px / scale + cal.residual / abs(cal.slope)

    groups = {}
    for (label, rgb), (x0, x1) in zip(GROUPS, [(left + 3, mid), (mid, right - 2)]):
        y0, y1 = top + 3, bottom - 2
        sub = colour_mask(img, rgb, 70)[y0:y1, x0:x1]
        size = int(round(2.5 * scale))  # 2.5 pt: line about 1 pt thick, markers about 4-5 pt across
        opened = ndimage.binary_opening(sub, structure=np.ones((size, size)))
        lab, n = ndimage.label(opened)
        comps = []
        for i in range(1, n + 1):
            ys, xs = np.nonzero(lab == i)
            comps.append((len(ys), xs.mean() + x0, ys.mean() + y0))
        areas = [c[0] for c in comps]
        med = float(np.median(areas)) if areas else 0
        alone = bool(areas) and all(0.6 * med <= a <= 1.4 * med for a in areas)
        pts = []
        for _, px_, py_ in sorted(comps, key=lambda c: c[2]):
            px, py = fig.to_page(px_, py_, scale)
            pts.append(point(cal, py, unc_pt, (px, py)))
        g = {"points": pts if alone else [], "countable": alone}
        # mean line: rows of removed colour wider than a third of the half-frame
        line = sub & ~opened
        wide = [i for i, v in enumerate(line.sum(1)) if v >= (x1 - x0) / 3]
        runs = _runs(wide)
        if len(runs) == 1:
            yrow = (runs[0][0] + runs[0][1]) / 2 + y0
            py = fig.to_page(0, yrow, scale)[1]
            v = cal.value(py)
            lo, hi = cal.interval(py, unc_pt)
            g["bar"] = {"mean": [v, min(lo, v), max(hi, v)]}
        groups[label] = g
    return {"groups": groups}
