"""Fig. 1C (p. 5 of szac061.pdf): ACTN1- and cTnT-positive iPSC-CMs by flow cytometry, % of cells.

Raster scatter (dots + mean line + SEM whiskers). In both columns some dots lie under the mean line and the SEM
caps, so the markers do not each stand alone: per 02-audit (Limits of reading) only the mean line and the upper
SEM cap are read, and no points (countable: false).

Axis: y ticks 40..100 step 10 (labels drawn as raster; values taken from the printed labels in order, top = 100).
The tick marks themselves are located in the render. Columns: left = ACTN1, right = cTnT (x-axis labels).
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
TICK_VALUES = [100, 90, 80, 70, 60, 50, 40]  # printed y tick labels, top to bottom
GROUPS = ["ACTN1", "cTnT"]                   # printed x tick labels, left to right
DARK = 128     # grey level below which a pixel is ink
HALF = 14      # half-width (px) of the SEM cap around the whisker


def _runs(col: np.ndarray):
    """(start, end) of consecutive True runs in a boolean column."""
    out, start = [], None
    for i, v in enumerate(col):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(col) - 1))
    return out


def _centre(grey: np.ndarray, x: int, a: int, b: int) -> float:
    """Ink-weighted row centre of rows a..b (one pixel either side) in column x."""
    rows = np.arange(max(a - 1, 0), min(b + 2, grey.shape[0]))
    w = 255.0 - grey[rows, x]
    return float((rows * w).sum() / w.sum())


def _band_centre(grey, ink, xs, lo_row, hi_row, max_len):
    """Median centre of a horizontal line over columns xs, using only columns where the line's run lies within
    rows lo_row..hi_row and is no longer than max_len (columns where a dot touches the line are skipped)."""
    cs = []
    for x in xs:
        for a, b in _runs(ink[:, x]):
            if a >= lo_row and b <= hi_row and (b - a + 1) <= max_len:
                cs.append(_centre(grey, x, a, b))
    if len(cs) < 3:
        raise ValueError("line not found in enough clean columns")
    return float(np.median(cs)), float(np.max(np.abs(np.array(cs) - np.median(cs))))


def read(fig):
    img, s = fig.render(DPI)
    grey = img.astype(float).mean(axis=2)
    ink = grey < DARK
    h, w = ink.shape

    # axes: y axis = the most inked column; x axis = the most inked row
    ax_x = int(np.argmax(ink.sum(axis=0)))
    ax_y = int(np.argmax(ink.sum(axis=1)))
    ys = np.where(ink[:, ax_x])[0]
    top = int(ys.min())

    # y tick marks: rows where the short segment left of the axis is inked
    tick = ink[:, ax_x - 7:ax_x - 1].all(axis=1)
    bands = [(a, b) for a, b in _runs(tick) if a >= top - 2]
    if len(bands) != len(TICK_VALUES):
        raise ValueError(f"found {len(bands)} y ticks, expected {len(TICK_VALUES)}")
    marks = []
    for (a, b), v in zip(bands, TICK_VALUES):
        cy = float(np.median([_centre(grey, x, a, b) for x in range(ax_x - 7, ax_x - 1)]))
        marks.append((fig.to_page(0, cy, s)[1], v))
    cal = calibrate(marks)
    misfit_pt = cal.residual / abs(cal.slope)
    unc = RASTER_UNCERTAINTY_PX_300DPI / s + misfit_pt

    # x tick marks: columns inked just below the x axis, right of the y axis
    below = ink[ax_y + 3:ax_y + 8, :].all(axis=0)
    xt = [(a + b) / 2 for a, b in _runs(below) if a > ax_x + 3]
    if len(xt) != len(GROUPS):
        raise ValueError(f"found {len(xt)} x ticks, expected {len(GROUPS)}")

    out = {}
    for label, cx in zip(GROUPS, xt):
        cx = int(round(cx))
        # rows whose ink spans most of the cap width around the whisker: SEM caps and the mean line
        span = ink[:ax_y - 3, cx - HALF:cx + HALF + 1].sum(axis=1)
        lines = _runs(span >= 2 * HALF - 3)
        if len(lines) != 3:
            raise ValueError(f"{label}: found {len(lines)} horizontal lines, expected cap, mean, cap")
        (ua, ub), (ma, mb), (la, lb) = lines
        # mean line: wider than the caps; read it beyond the caps, on both sides
        mxs = [x for x in range(cx - 3 * HALF, cx + 3 * HALF + 1) if abs(x - cx) > HALF + 2 and 0 <= x < w
               and ink[(ma + mb) // 2, x]]
        mean_row, _ = _band_centre(grey, ink, mxs, ma - 1, mb + 1, (mb - ma + 1) + 1)
        # upper SEM cap: read between the whisker and the cap ends
        cxs = [x for x in range(cx - HALF + 1, cx + HALF) if abs(x - cx) > 3]
        cap_row, _ = _band_centre(grey, ink, cxs, ua - 2, ub + 2, 4)

        def val(row):
            y = fig.to_page(cx, row, s)[1]
            v = cal.value(y)
            lo, hi = cal.interval(y, unc)
            return [v, min(lo, v), max(hi, v)]

        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": val(mean_row), "error": val(cap_row)}}
    return {"groups": out}
