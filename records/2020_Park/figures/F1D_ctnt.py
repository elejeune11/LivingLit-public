"""Fig. 1D (right): cTnT+ cells (%) before and after lactate selection; raster scatter with mean ± error bar.

The panel is part of one embedded raster image (~300 dpi). Individual markers are drawn, but several
touch or overlap the mean line, the error-bar caps or the vertical error-bar line (Before: one marker on
the mean line, one on the lower cap; After: three markers touching the upper cap / mean line / lower cap),
so not every marker stands alone and the raster count is not readable (02-audit, Reading figures).
This script therefore returns the mean line and the upper error-bar cap only, with countable: false.

Axis: y calibrated from the six tick marks drawn left of the y axis (labels 0, 20, ..., 100, bottom to top).
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask

DPI = 300
TICK_VALUES = [0, 20, 40, 60, 80, 100]  # printed tick labels, bottom to top
GROUPS = ["Before selection", "After selection"]  # left to right, as printed under the x axis
MIN_LINE_PX = 30  # a horizontal error-bar cap or mean line is far wider than a marker (~8 px)


def _runs(idx):
    """Contiguous runs of sorted integer indices -> list of (start, end) inclusive."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def read(fig):
    img, scale = fig.render(DPI)
    dark = dark_mask(img, threshold=128)
    h, w = dark.shape

    # y axis: the column with the longest vertical dark run
    best = (0, None, None)
    for c in range(w):
        for a, b in _runs(np.flatnonzero(dark[:, c])):
            if b - a > best[0]:
                best = (b - a, c, (a, b))
    _, axis_c, (ax_top, ax_bot) = best
    # the axis line may be several px thick: take its right-most column
    while axis_c + 1 < w and dark[ax_top:ax_bot, axis_c + 1].mean() > 0.9:
        axis_c += 1
    axis_left = axis_c
    while axis_left - 1 >= 0 and dark[ax_top:ax_bot, axis_left - 1].mean() > 0.9:
        axis_left -= 1

    # tick marks: dark rows immediately left of the axis line (1-3 px), within the axis extent
    tick_zone = dark[:, axis_left - 3:axis_left].all(axis=1)
    rows = [r for r in np.flatnonzero(tick_zone) if ax_top - 2 <= r <= ax_bot + 2]
    ticks = [(a + b) / 2 for a, b in _runs(rows)]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, found {len(ticks)}: {ticks}")
    ticks = sorted(ticks, reverse=True)  # bottom (0) first
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    misfit_px = cal.residual / abs(cal.slope)
    unc = 0.6 * scale / (300 / 72) + misfit_px  # 0.6 px at 300 dpi, plus calibration misfit

    y_top, y_bot = min(ticks) - 2, max(ticks) - 3  # inside the plot, above the x axis line, below 100
    # horizontal lines (mean lines and error-bar caps) right of the axis
    segs = []  # (row, c0, c1)
    for r in range(int(y_top), int(y_bot)):
        cols = np.flatnonzero(dark[r, axis_c + 3:]) + axis_c + 3
        for a, b in _runs(cols):
            if b - a + 1 >= MIN_LINE_PX:
                segs.append((r, a, b))
    # merge rows of one line (consecutive rows whose spans overlap)
    lines = []  # [r0, r1, c0, c1]
    for r, a, b in segs:
        for L in lines:
            if r == L[1] + 1 and a <= L[3] and b >= L[2]:
                L[1], L[2], L[3] = r, min(L[2], a), max(L[3], b)
                break
        else:
            lines.append([r, r, a, b])
    # two groups: split lines by horizontal centre at the widest gap
    lines.sort(key=lambda L: (L[2] + L[3]) / 2)
    centres = [(L[2] + L[3]) / 2 for L in lines]
    gaps = [centres[i + 1] - centres[i] for i in range(len(centres) - 1)]
    cut = int(np.argmax(gaps)) + 1
    clusters = [lines[:cut], lines[cut:]]
    if any(len(c) != 3 for c in clusters):
        raise ValueError(f"expected 3 horizontal lines (cap, mean, cap) per group, found {[len(c) for c in clusters]}")

    out = {}
    for label, cl in zip(GROUPS, clusters):
        widest = max(cl, key=lambda L: L[3] - L[2])  # the mean line is wider than the caps
        caps = [L for L in cl if L is not widest]
        upper = min(caps, key=lambda L: L[0])
        ym = (widest[0] + widest[1]) / 2
        yu = (upper[0] + upper[1]) / 2
        m, mlo, mhi = cal.value(ym), *cal.interval(ym, unc)
        e, elo, ehi = cal.value(yu), *cal.interval(yu, unc)
        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": [m, min(mlo, m), max(mhi, m)], "error": [e, min(elo, e), max(ehi, e)]}}
    return {"groups": out}
