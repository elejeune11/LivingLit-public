"""Helpers for 2018_Archer Fig. 1d (raster panels: individual points over a median bar, broken y axis).

The unstimulated markers overlap (the cTnI and CK-MB markers merge into one band on the zero line; the FABP-3
panel shows about 15 markers for n > 34), so no points are returned: each group gives its median bar only,
read as the band of rows where a horizontal line spans the bar's inside.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
DARK = 140  # grey level below which a pixel is ink (the cTnI bars are blue, CK-MB teal, FABP-3 black)
FAINT = 200  # tick strokes are thin and anti-aliased


def _clusters(rows):
    out = []
    for r in rows:
        if out and r - out[-1][-1] <= 1:
            out[-1].append(r)
        else:
            out.append([r])
    return out


def _axis_ticks(ink, faint):
    """Rows (px) of labelled y ticks: a short stroke left of the axis line with label digits further left."""
    left = ink[:, : ink.shape[1] // 4]
    ax = int(np.argmax(left.sum(0)))  # the y axis is the longest vertical stroke in the left quarter
    while ax > 0 and left[:, ax - 1].sum() > 0.5 * left[:, ax].sum():
        ax -= 1  # left edge of the (thick) axis line
    tick_rows = [y for y in range(ink.shape[0]) if faint[y, ax - 2:ax].all() and not faint[y - 6:y + 7, ax - 2:ax].all()]
    ticks = []
    for c in _clusters(tick_rows):
        yc = (c[0] + c[-1]) / 2
        y0, y1 = int(yc) - 3, int(yc) + 4
        if ink[y0:y1, max(ax - 45, 0):ax - 6].any():  # a label beside it, not a dotted LLOQ/ULOQ line or minor tick
            ticks.append(yc)
    return ticks


def read_median_bars(fig, lower_tick_values, bars):
    """lower_tick_values: labels of the axis segment below the break, top to bottom (as printed).
    bars: {label: (x0_pt, x1_pt)} inside each bar, page coordinates. Returns read() output, bar medians only."""
    img, scale = fig.render(DPI)
    grey = img.astype(int).mean(axis=2)
    ink = grey < DARK
    ticks = _axis_ticks(ink, grey < FAINT)[-len(lower_tick_values):]
    cal = calibrate(list(zip(ticks, lower_tick_values)))
    misfit = cal.residual
    u = RASTER_UNCERTAINTY_PX_300DPI  # px at 300 dpi; the embedded image is about 300 dpi (1601 px over 384 pt)
    groups = {}
    for label, (x0, x1) in bars.items():
        c0, c1 = int(round((x0 - fig.crop[0]) * scale)), int(round((x1 - fig.crop[0]) * scale))
        start = int(ticks[-2]) + 2  # below the second-lowest labelled tick: clear of the significance brackets
        full = [y for y in range(start, ink.shape[0]) if ink[y, c0:c1].mean() >= 0.9]
        if not full or full[0] <= start:
            raise ValueError(f"{label}: no bar top found below the second-lowest tick")
        top = _clusters(full)[0]  # the topmost line spanning the bar: its median (on the zero line, the marker band)
        yc = (top[0] + top[-1]) / 2
        v = cal.value(yc)
        a, b = cal.value(top[-1] + u), cal.value(top[0] - u)
        lo, hi = min(a, b, v) - misfit, max(a, b, v) + misfit
        groups[label] = {"points": [], "countable": False, "bar": {"median": [v, lo, hi]}}
    return {"groups": groups}
