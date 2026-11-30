"""Fig. S4d: aOBB force on Day 3 (µN), raster panel (supplement p. 5).

The whole supplementary figure is one embedded image (~200 dpi native; no vector objects, no
text layer). The y axis is calibrated from the inward tick marks at the printed labels 20, 40
and 60 plus the x-axis line, which carries the 0 tick (the frame's top edge is unlabelled and
dropped). One open bar (top = mean) with an upper error cap (mean ± SD, legend) and five open
circles. The circles do not touch one another; two touch the error-bar line and one touches
the x-axis line, so they are located by matching a ring template (dark ring, light interior)
rather than by connected components, and each centre is refined to sub-pixel by a parabola
through the score peak.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask, point

DPI = 300
TICK_VALUES = [0, 20, 40, 60]  # printed labels, bottom to top (0 on the x-axis line)
# Ring template radii (px at 300 dpi), from the free-standing top circle (outer diameter ~22 px, stroke ~3 px).
R_OUT, R_IN, R_HOLE = 11.0, 7.5, 6.0
MIN_SCORE = 0.75
# Column bands and row windows (px at 300 dpi in the crop) for the bar top (mean) and the upper cap.
MEAN_COLS, MEAN_ROWS = (150, 200), (325, 345)
CAP_COLS, CAP_ROWS = (205, 255), (270, 290)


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


def _axis_col(dm):
    w = dm.shape[1]
    left = dm[:, : w // 2].sum(axis=0)
    col = int(np.argmax(left))
    while col + 1 < w and dm[:, col + 1].sum() >= 0.95 * left[col]:
        col += 1  # right edge of the y-axis line
    return col


def _calibration(fig, dm, scale):
    ax = _axis_col(dm)
    strip = dm[:, ax + 2: ax + 16]
    ticks = _runs(strip.mean(axis=1) >= 0.9, 0)
    if len(ticks) != len(TICK_VALUES) + 1:
        raise ValueError(f"expected frame top + {len(TICK_VALUES)} ticks, found {ticks}")
    centres = sorted(((a + b) / 2 + 0.5 for a, b in ticks[1:]), reverse=True)  # drop frame top; bottom first
    marks = [(fig.to_page(0, c, scale)[1], v) for c, v in zip(centres, TICK_VALUES)]
    return calibrate(marks), ax, ticks[-1][0]


def _row_centre(dm, cols, rows, frac=0.9):
    c0, c1 = cols
    r0, r1 = rows
    full = dm[r0:r1 + 1, c0:c1 + 1].mean(axis=1) >= frac
    runs = _runs(full, r0)
    if len(runs) != 1:
        raise ValueError(f"expected one dark run in rows {rows}, cols {cols}; found {runs}")
    a, b = runs[0]
    return (a + b) / 2 + 0.5


def _ring_score(dm):
    """Per pixel: fraction of the ring that is dark minus fraction of the hole that is dark."""
    import cv2
    k = int(np.ceil(R_OUT)) + 1
    yy, xx = np.mgrid[-k:k + 1, -k:k + 1]
    d = np.hypot(yy, xx)
    ring = ((d >= R_IN) & (d <= R_OUT)).astype(np.float32)
    hole = (d <= R_HOLE).astype(np.float32)
    m = dm.astype(np.float32)
    s_ring = cv2.filter2D(m, -1, ring / ring.sum(), borderType=cv2.BORDER_CONSTANT)
    s_hole = cv2.filter2D(m, -1, hole / hole.sum(), borderType=cv2.BORDER_CONSTANT)
    return s_ring - s_hole


def _peak_offset(a, b, c):
    den = a - 2 * b + c
    return 0.0 if den == 0 else 0.5 * (a - c) / den


def _circles(dm, ax, xaxis_row):
    sc = _ring_score(dm)
    k = int(np.ceil(R_OUT)) + 1
    sc[:, : ax + k] = -1  # inside the plot area only
    sc[xaxis_row:, :] = -1
    found = []
    while True:
        r, c = np.unravel_index(int(np.argmax(sc)), sc.shape)
        if sc[r, c] < MIN_SCORE:
            break
        dy = _peak_offset(sc[r - 1, c], sc[r, c], sc[r + 1, c])
        dx = _peak_offset(sc[r, c - 1], sc[r, c], sc[r, c + 1])
        found.append((c + dx + 0.5, r + dy + 0.5))
        yy, xx = np.ogrid[: sc.shape[0], : sc.shape[1]]
        sc[np.hypot(yy - r, xx - c) <= R_OUT + 3] = -1  # suppress this circle (centres of touching circles are ≥ 2·R_OUT apart)
    return found


def _value(cal, fig, scale, row):
    y = fig.to_page(0, row, scale)[1]
    unc = RASTER_UNCERTAINTY_PX_300DPI / scale
    v = cal.value(y)
    lo, hi = cal.interval(y, unc)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read(fig):
    img, scale = fig.render(DPI)
    dm = dark_mask(img, 128)
    cal, ax, xaxis_row = _calibration(fig, dm, scale)
    unc = RASTER_UNCERTAINTY_PX_300DPI / scale
    pts = []
    for cx, cy in sorted(_circles(dm, ax, xaxis_row), key=lambda p: p[1]):
        px, py = fig.to_page(cx, cy, scale)
        p = point(cal, py, unc, (px, py))
        p["lo"] -= cal.residual
        p["hi"] += cal.residual
        pts.append(p)
    return {"groups": {"aOBB, d3": {
        "points": pts, "countable": True,
        "bar": {"mean": _value(cal, fig, scale, _row_centre(dm, MEAN_COLS, MEAN_ROWS)),
                "error": _value(cal, fig, scale, _row_centre(dm, CAP_COLS, CAP_ROWS))},
    }}}
