"""Fig. S4e: aOBB force on Day 3 (µN) before ROCK inhibitor, with it, and after washing (supplement p. 5).

Raster panel: the whole supplementary figure is one embedded image (~200 dpi native; no vector
objects, no text layer). The y axis is calibrated from the inward tick marks at the printed
labels 20, 40 and 60 plus the x-axis line, which carries the 0 tick (the frame's top edge is
unlabelled and dropped). Three groups, each an open bar (top = mean) with an error bar
(mean ± SD, legend) and its individual markers: aOBB open circles, +ROCKi filled squares,
+Wash filled triangles.

No group's markers all stand alone: the circles overlap one another and the bar top, the
triangles overlap one another and the bar top, and the ten squares fuse into one black block
on the x-axis line. So no points are returned (countable: false).

aOBB and +Wash: bar top (mean) and upper cap. +ROCKi: the bar top is hidden inside the block of
squares, so no mean; the error bar is a short vertical line above the block with no visible cap,
so its upper end is the line's top edge, with the interval widened by one stroke width.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask

DPI = 300
TICK_VALUES = [0, 20, 40, 60]  # printed labels, bottom to top (0 on the x-axis line)
LABELS = ["aOBB", "+ROCKi", "+Wash"]  # left to right
STROKE_PX = 3  # line width at 300 dpi (bar outlines, caps, ticks are 3 px)
CAP_HALF_BAND = 15  # central columns (± px) searched for a cap
CAP_SEARCH = 120  # rows above the bar top searched for the upper cap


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


def _axis_col(dm):
    w = dm.shape[1]
    left = dm[:, : w // 2].sum(axis=0)
    col = int(np.argmax(left))
    while col + 1 < w and dm[:, col + 1].sum() >= 0.95 * left[col]:
        col += 1  # right edge of the y-axis line
    return col


def _calibration(fig, dm, scale):
    ax = _axis_col(dm)
    ticks = _runs(dm[:, ax + 2: ax + 14].mean(axis=1) >= 0.9)
    if len(ticks) != len(TICK_VALUES) + 1:
        raise ValueError(f"expected frame top + {len(TICK_VALUES)} ticks, found {ticks}")
    centres = sorted(((a + b) / 2 + 0.5 for a, b in ticks[1:]), reverse=True)  # drop frame top; bottom first
    marks = [(fig.to_page(0, c, scale)[1], v) for c, v in zip(centres, TICK_VALUES)]
    return calibrate(marks), ax, ticks[-1]


def _bar_edges(dm, ax, xaxis):
    """Vertical bar outlines: columns right of the axis dark over more than a third of the plot height."""
    cols = dm[: xaxis[0], ax + 3:].sum(axis=0)
    tall = _runs(cols >= 0.35 * xaxis[0], ax + 3)
    if len(tall) != 4:
        raise ValueError(f"expected 4 bar outlines (2 bars), found {tall}")
    return [(tall[0][0], tall[1][1]), (tall[2][0], tall[3][1])]


def _value(cal, fig, scale, row, extra_px=0.0):
    y = fig.to_page(0, row, scale)[1]
    unc = (RASTER_UNCERTAINTY_PX_300DPI + extra_px) / scale
    v = cal.value(y)
    lo, hi = cal.interval(y, unc)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def _one_run(flags, offset, what):
    runs = _runs(flags, offset)
    if len(runs) != 1:
        raise ValueError(f"expected one {what}, found {runs}")
    return runs[0]


def _open_bar(dm, c0, c1):
    """Mean = centre of the bar's top edge; error = centre of the first cap above it."""
    interior = dm[:, c0:c1 + 1].mean(axis=1) >= 0.9
    full = [r for r in _runs(interior) if r[1] - r[0] < 2 * STROKE_PX]
    if len(full) < 2:
        raise ValueError(f"bar {c0}-{c1}: top edge not found in {full}")
    t0, t1 = full[1]  # full[0] is the frame top
    mid = (c0 + c1) // 2
    band = dm[t0 - CAP_SEARCH:t0, mid - CAP_HALF_BAND: mid + CAP_HALF_BAND + 1].mean(axis=1) >= 0.9
    caps = _runs(band, t0 - CAP_SEARCH)
    if not caps:
        raise ValueError(f"bar {c0}-{c1}: no cap above the bar top")
    k0, k1 = caps[-1]  # nearest above the bar top
    return (t0 + t1) / 2 + 0.5, (k0 + k1) / 2 + 0.5


def _rocki_line_top(dm, c0, c1, xaxis):
    """Top edge of the error line rising from the block of squares between the two bars."""
    block = dm[:xaxis[0], c0:c1 + 1].mean(axis=1) >= 0.4
    b0, _ = _runs(block)[-1]  # the block of squares sitting on the x-axis line
    line = dm[:b0, c0:c1 + 1].any(axis=1)
    l0, l1 = _runs(line)[-1]
    if l1 != b0 - 1:
        raise ValueError(f"error line {l0}-{l1} does not meet the block at {b0}")
    return float(l0)


def read(fig):
    img, scale = fig.render(DPI)
    dm = dark_mask(img, 128)
    cal, ax, xaxis = _calibration(fig, dm, scale)
    (a0, a1), (w0, w1) = _bar_edges(dm, ax, xaxis)
    groups = {}
    for label, (c0, c1) in (("aOBB", (a0, a1)), ("+Wash", (w0, w1))):
        mean_row, cap_row = _open_bar(dm, c0, c1)
        groups[label] = {"points": [], "countable": False,
                         "bar": {"mean": _value(cal, fig, scale, mean_row),
                                 "error": _value(cal, fig, scale, cap_row)}}
    top = _rocki_line_top(dm, a1 + STROKE_PX + 1, w0 - STROKE_PX - 1, xaxis)
    groups["+ROCKi"] = {"points": [], "countable": False,
                        "bar": {"error": _value(cal, fig, scale, top, extra_px=STROKE_PX)}}
    return {"groups": groups}
