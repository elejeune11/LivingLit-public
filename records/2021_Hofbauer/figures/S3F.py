"""Fig. S3F: cells per cardioid at day 3.5, HAND1 KO vs WT.

The panel is part of a raster page image (300 dpi native). The y axis is calibrated
from its four major tick marks (0.0, 5.0x10^4, 1.0x10^5, 1.5x10^5, labels as printed
beside them); the shorter minor ticks between them are skipped by their length. Dots
are the dark round blobs left after a morphological opening that removes the 1-3 px
lines of the axes, bar outlines and error bars; every blob is checked to be one dot.
Bar means are the top edges of the bars; error ends are the upper caps.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask, point

DPI = 300
TICK_VALUES = [150000, 100000, 50000, 0]  # top to bottom, as printed (1.5x10^5 ... 0.0)
LABELS = ["KO", "WT"]  # x labels left to right, as printed


def _runs(idx):
    """Group consecutive integers into (start, end) runs."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [(a, b) for a, b in out]


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128)
    h, w = m.shape

    # y axis: the darkest column in the left third; ticks are runs just left of it
    ax = int(np.argmax(m[:, : w // 3].sum(0)))
    while m[:, ax - 1].sum() > 0.8 * m[:, ax].sum():
        ax -= 1
    left = m[:, ax - 8:ax - 1].sum(1)
    # major ticks reach at least 3 px into the window; minor ticks reach at most 2
    ticks = [(a + b) / 2 for a, b in _runs([i for i in range(h) if left[i] >= 3])]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} major y ticks, found {len(ticks)}: {ticks}")
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    unc = RASTER_UNCERTAINTY_PX_300DPI * scale / (DPI / 72) + abs(cal.residual / cal.slope)
    x_axis = max(ticks)

    # dots: open away thin lines, then connected components right of the axis and above the x axis
    plot = m.copy()
    plot[:, : ax + 4] = False
    plot[int(x_axis) - 3:, :] = False
    plot[: int(min(ticks)) - 4, :] = False  # title above the top tick
    # dots are 7-8 px across at 300 dpi; a 5 px opening keeps every dot and removes the 1-3 px lines
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    dots = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_OPEN, k)
    n, lab, stats, cents = cv2.connectedComponentsWithStats(dots, connectivity=8)
    found = []
    for i in range(1, n):
        a = stats[i, cv2.CC_STAT_AREA]
        bw, bh = stats[i, cv2.CC_STAT_WIDTH], stats[i, cv2.CC_STAT_HEIGHT]
        if a < 20:
            continue
        if a > 70 or bw > 10 or bh > 10:
            raise ValueError(f"blob {i} (area {a}, {bw}x{bh}) is not a single dot")
        found.append((float(cents[i][0]), float(cents[i][1])))

    # bars: long vertical runs of dark columns (bar outlines) just above the x axis
    base = int(x_axis) - 6
    edges = _runs([x for x in range(ax + 4, w) if m[base - 20:base, x].all()])
    centres = [(a + b) / 2 for a, b in edges]
    bars = [(centres[i], centres[i + 1]) for i in range(0, len(centres) - 1, 2)]
    if len(bars) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} bars, found edges {edges}")

    dotmask = cv2.dilate(dots, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))).astype(bool)
    lines = m & ~dotmask
    out = {}
    for label, (x0, x1) in zip(LABELS, bars):
        pts = sorted((d for d in found if x0 - 20 < d[0] < x1 + 20), key=lambda d: d[1])
        cx = (x0 + x1) / 2
        inner = lines[:, int(x0) + 3:int(x1) - 2]
        top = min(y for y in range(h) if inner[y].mean() > 0.6)
        top_rows = [y for y in range(top, top + 6) if inner[y].mean() > 0.6]
        ytop = (top_rows[0] + top_rows[-1]) / 2
        c = int(round(cx))

        def is_cap(y):
            return m[y, c - 15:c - 8].mean() > 0.8 and m[y, c + 9:c + 16].mean() > 0.8

        crow = min(y for y in range(int(min(ticks)) - 2, int(ytop) - 2) if is_cap(y))
        crows = [y for y in range(crow, crow + 6) if is_cap(y)]
        ycap = (crows[0] + crows[-1]) / 2
        mv = point(cal, ytop, unc, fig.to_page(cx, ytop, scale))
        ev = point(cal, ycap, unc, fig.to_page(cx, ycap, scale))
        out[label] = {
            "points": [point(cal, y, unc, fig.to_page(x, y, scale)) for x, y in pts],
            "countable": True,
            "bar": {"mean": [mv["value"], mv["lo"], mv["hi"]], "error": [ev["value"], ev["lo"], ev["hi"]]},
        }
    return {"groups": out}
