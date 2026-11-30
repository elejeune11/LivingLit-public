"""Helpers for 2021_Querdel's raster bar charts (this paper only).

The figure is one embedded raster image; tick labels are not text, so the axis is
calibrated from the tick marks drawn on the axis line, with the printed values
supplied by the script.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DARK = 110  # grey level below which a pixel is ink


def runs(idx):
    """Contiguous runs of sorted integer indices: list of (first, last)."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def axis_column(dark, x_max):
    """The y-axis line: the column (left of x_max) with the longest unbroken run of ink."""
    best = [max((b - a + 1 for a, b in runs(np.where(dark[:, c])[0])), default=0) for c in range(x_max)]
    return int(np.argmax(best))


def tick_rows(dark, ax):
    """Centres (pixel-edge coordinates) of tick marks drawn just left of the axis line."""
    rows = np.where(dark[:, ax - 6:ax - 2].sum(axis=1) >= 3)[0]
    return [(a + b + 1) / 2 for a, b in runs(rows)]


def fill_mask(img, rgb, tol=6):
    """The bar fill: a slightly tinted grey (R > B), unlike neutral anti-aliasing grey."""
    d = np.abs(img.astype(int) - np.array(rgb, int)).max(axis=2)
    return (d <= tol) & (img[:, :, 0].astype(int) > img[:, :, 2].astype(int))


def bars(fill, min_rows=20):
    """Column ranges of filled bars, left to right."""
    cols = np.where(fill.sum(axis=0) >= min_rows)[0]
    return [r for r in runs(cols) if r[1] - r[0] >= 5]


def _coverage(v, full):
    """Fraction of a pixel covered by ink, from its grey level and the grey of solid ink."""
    return float(np.clip((255 - v) / (255 - full), 0, 1))


def bar_top(img, fill, c0, c1, half=128):
    """Centre (pixel edges) of a bar's top outline, found from the bar's two side walls (dots pile on
    and under the top line, but not along the walls' full height). Each wall is the darkest column just
    outside the fill; from inside the bar it is followed up while ink (grey < half); its top edge is the
    last ink row less the ink coverage of the row above. The lower of the two edges is used (a dot
    touching a wall can only raise it), plus half the stroke width, measured across the walls.
    Returns (centre, (left edge, right edge), stroke)."""
    g = img.astype(int).mean(axis=2)
    rows_in = np.where(fill[:, c0:c1 + 1].any(axis=1))[0]
    lo, hi = int(rows_in.min()), int(rows_in.max())
    mid = range(lo + (hi - lo) // 2, hi - 2)
    edges, widths = [], []
    for cols in (range(c0 - 6, c0), range(c1 + 1, c1 + 7)):
        cols = list(cols)
        wc = cols[int(np.argmin([g[mid, c].mean() for c in cols]))]
        full = float(g[mid, wc].min())
        r = hi - 2
        while r > 0 and g[r - 1, wc] < half:
            r -= 1
        edges.append(r - _coverage(g[r - 1, wc], full))
        widths.append(float(np.median([sum(_coverage(g[rr, c], full) for c in cols) for rr in mid])))
    stroke = float(np.median(widths))
    return max(edges) + stroke / 2, tuple(edges), stroke



def calibrate_axis(ticks, values):
    """Calibration from tick centres (top to bottom) and their printed values (top to bottom)."""
    if len(ticks) != len(values):
        raise ValueError(f"found {len(ticks)} ticks, expected {len(values)}")
    return calibrate(list(zip(ticks, values)))


def interval_px(cal, scale):
    """Raster interval in pixels: 0.6 px at 300 dpi plus the calibration misfit."""
    return RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72) + abs(cal.residual / cal.slope)
