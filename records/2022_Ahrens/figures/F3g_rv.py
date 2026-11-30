"""Fig. 3g, Day 0 surface: resultant vector length, control spheroids vs aOBB (raster panel).

The panel is one embedded image (no vector objects, no text layer). The y axis is calibrated
from its five raster tick marks (labels printed 0.0, 0.2, 0.4, 0.6, 0.8, bottom to top).
At Day 0 the markers do not stand alone (control circles overlap each other and the mean bar;
aOBB squares overlap in pairs), so no points are returned (countable: false); only the mean
bar (thick line) and the upper end of the error bar (cap) are read. Bars are mean ± SD
(Experimental Section, Statistical Analysis default).
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask

DPI = 300
TICK_VALUES = [0.0, 0.2, 0.4, 0.6, 0.8]  # printed tick labels, bottom to top

# Column bands (px at 300 dpi in the crop) and row windows for each Day 0 group.
# mean: band spanning the thick mean bar; cap: band of the upper cap free of marker outlines.
GROUPS = {
    "Control, Day 0": {"mean_cols": (262, 308), "mean_rows": (620, 642),
                       "cap_cols": (274, 298), "cap_rows": (608, 620)},
    "aOBB, Day 0": {"mean_cols": (334, 382), "mean_rows": (542, 562),
                    "cap_cols": (365, 372), "cap_rows": (509, 518)},
}


def _runs(flags, offset):
    """Contiguous runs of True as (first, last) indices plus offset."""
    out, st = [], None
    for i, v in enumerate(list(flags) + [False]):
        if v and st is None:
            st = i
        if not v and st is not None:
            out.append((offset + st, offset + i - 1))
            st = None
    return out


def _row_centre(dm, cols, rows, frac=0.9):
    """Centre row (px, pixel centres) of the single run of rows whose band is nearly all dark."""
    c0, c1 = cols
    r0, r1 = rows
    band = dm[r0:r1 + 1, c0:c1 + 1]
    full = band.mean(axis=1) >= frac
    runs = _runs(full, r0)
    if len(runs) != 1:
        raise ValueError(f"expected one dark run in rows {rows}, cols {cols}; found {runs}")
    a, b = runs[0]
    return (a + b) / 2 + 0.5


def _calibration(fig, dm, scale):
    h, w = dm.shape
    left = dm[:, : w // 2].sum(axis=0)
    axis_col = int(np.argmax(left))
    while axis_col + 1 < w and dm[:, axis_col + 1].sum() >= 0.95 * left[axis_col]:
        axis_col += 1  # move to the right edge of the axis line
    strip = dm[:, axis_col + 4: axis_col + 22]
    ticks = _runs(strip.sum(axis=1) >= 12, 0)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, found {ticks}")
    centres = sorted(((a + b) / 2 + 0.5 for a, b in ticks), reverse=True)  # bottom first
    marks = [(fig.to_page(0, c, scale)[1], v) for c, v in zip(centres, TICK_VALUES)]
    return calibrate(marks)


def _value(cal, scale, fig, row):
    y = fig.to_page(0, row, scale)[1]
    unc = RASTER_UNCERTAINTY_PX_300DPI / scale
    v = cal.value(y)
    lo, hi = cal.interval(y, unc)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read(fig):
    img, scale = fig.render(DPI)
    dm = dark_mask(img, 90)
    cal = _calibration(fig, dm, scale)
    out = {}
    for label, g in GROUPS.items():
        mean_row = _row_centre(dm, g["mean_cols"], g["mean_rows"])
        cap_row = _row_centre(dm, g["cap_cols"], g["cap_rows"])
        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": _value(cal, scale, fig, mean_row),
                              "error": _value(cal, scale, fig, cap_row)}}
    return {"groups": out}
