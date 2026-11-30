"""Fig. S7a: cell density on Day 0, control (spheroid) vs aOBB macrofilaments (raster panel).

The panel is one embedded image (no vector objects, no text layer). The y axis
("Cell Density (x10^6 cell/mL)") is calibrated from its five raster tick marks (labels
printed 0, 100, 200, 300, 400, bottom to top). Markers are black (control circles, aOBB
squares, ~20 px at 300 dpi); bars are filled light blue / dark blue with black outlines and
black error bars (mean ± SD, legend). Some markers touch the error-bar line or the bar's top
outline but no marker touches another, so the black mask is opened with a disk (radius 4 px)
larger than every line width (≤5 px) and smaller than a marker: each marker then stands alone
as one blob. A marker whose blob box is taller or wider than a free marker's widens its
interval by half the excess. The mean is the bar's top outline; the error is the upper cap.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate

DPI = 300
TICK_VALUES = [0, 100, 200, 300, 400]  # printed tick labels, bottom to top
OPEN_RADIUS = 4  # px: removes lines (≤5 px wide), keeps markers (~20 px)

# Column bands (px at 300 dpi in the crop) for each group: the whole bar (markers),
# a band of the bar's top outline clear of markers and error line, and a band of the
# upper cap clear of the error bar's vertical line.
GROUPS = {
    "Control": {"cols": (228, 394), "top_cols": (240, 262), "cap_cols": (285, 295)},
    "aOBB": {"cols": (476, 644), "top_cols": (608, 632), "cap_cols": (544, 552)},
}


def _runs(flags, offset=0):
    """Contiguous runs of True as (first, last) indices plus offset."""
    out, st = [], None
    for i, v in enumerate(list(flags) + [False]):
        if v and st is None:
            st = i
        if not v and st is not None:
            out.append((offset + st, offset + i - 1))
            st = None
    return out


def _calibration(fig, blk, scale):
    h, w = blk.shape
    cols = blk[:, : w // 2].sum(axis=0)
    axis_col = int(np.argmax(cols))
    while axis_col > 0 and blk[:, axis_col - 1].sum() >= 0.95 * cols[axis_col]:
        axis_col -= 1  # move to the left edge of the axis line
    strip = blk[:, axis_col - 12: axis_col - 2]
    ticks = _runs(strip.sum(axis=1) >= 9)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, found {ticks}")
    centres = sorted(((a + b) / 2 + 0.5 for a, b in ticks), reverse=True)  # bottom first
    marks = [(fig.to_page(0, c, scale)[1], v) for c, v in zip(centres, TICK_VALUES)]
    return calibrate(marks)


def _value(cal, fig, scale, row, extra_px=0.0):
    y = fig.to_page(0, row, scale)[1]
    unc = (RASTER_UNCERTAINTY_PX_300DPI + extra_px) / scale
    v = cal.value(y)
    lo, hi = cal.interval(y, unc)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def _line_row(blk, cols, below=None):
    """Centre row of the topmost horizontal black run spanning a column band (optionally above a row)."""
    c0, c1 = cols
    full = blk[:, c0:c1 + 1].mean(axis=1) >= 0.9
    runs = [r for r in _runs(full) if below is None or r[1] < below]
    runs = [r for r in runs if r[1] - r[0] <= 8]  # a line, not a marker or the axis
    if not runs:
        raise ValueError(f"no horizontal line in cols {cols}")
    a, b = runs[0] if below is None else runs[-1]
    return (a + b) / 2 + 0.5


def read(fig):
    img, scale = fig.render(DPI)
    blk = img.max(axis=2) < 90  # black: markers, outlines, error bars (not the blue fills)
    cal = _calibration(fig, blk, scale)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * OPEN_RADIUS + 1,) * 2)
    opened = cv2.morphologyEx(blk.astype(np.uint8), cv2.MORPH_OPEN, k) > 0
    axis_rows = _runs(blk.sum(axis=1) >= 0.6 * blk.shape[1])
    x_axis_top = axis_rows[0][0]
    found = [b for b in blobs(opened, min_area=150, max_area=900) if b["y"] < x_axis_top - 5]
    free = int(np.median([max(b["box"][2], b["box"][3]) for b in found]))
    out = {}
    for label, g in GROUPS.items():
        c0, c1 = g["cols"]
        pts = []
        for b in sorted((b for b in found if c0 <= b["x"] <= c1), key=lambda b: b["y"]):
            excess = max(b["box"][2], b["box"][3]) - free
            unc = (RASTER_UNCERTAINTY_PX_300DPI + max(0, excess) / 2) / scale
            y = fig.to_page(0, b["y"] + 0.5, scale)[1]
            v = cal.value(y)
            lo, hi = cal.interval(y, unc)
            pts.append({"value": v, "lo": min(lo, v) - cal.residual, "hi": max(hi, v) + cal.residual,
                        "at": list(fig.to_page(b["x"] + 0.5, b["y"] + 0.5, scale))})
        top_row = _line_row(blk, g["top_cols"])
        cap_row = _line_row(blk, g["cap_cols"], below=top_row - 3)
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": _value(cal, fig, scale, top_row),
                              "error": _value(cal, fig, scale, cap_row)}}
    return {"groups": out}
