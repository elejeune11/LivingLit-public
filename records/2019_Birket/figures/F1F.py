"""Fig. 1F (main.pdf p. 3): single-CM 2D area per line, log2 y axis, raster dot plot with a mean line.

The panel is part of a JPEG image (no vector objects, no text layer). The open circles are packed
side by side and many touch or sit under the mean line, so they do not each stand alone: no points
are returned (countable: false). Only the horizontal mean line of each line's column is read.

Axis: the seven y tick marks are found as short dark runs left of the y-axis line; their values
(256, 512, ..., 16384, top label 16384) are taken from the printed tick labels, which are raster text.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask

LABELS = ["Con1", "Con2", "Con3", "Fabry1", "Fabry2"]  # x-axis labels, left to right
TICK_VALUES = [16384, 8192, 4096, 2048, 1024, 512, 256]  # printed y tick labels, top to bottom
MIN_LINE_PX = 40  # mean lines are ~64 px long; circles are ~9 px wide and never give a dark run this long


def _clusters(idx, gap=1):
    out, cur = [], []
    for i in idx:
        if cur and i - cur[-1] > gap:
            out.append(cur)
            cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return out


def _runs(row):
    runs, start = [], None
    for i, v in enumerate(list(row) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            runs.append((start, i - 1))
            start = None
    return runs


def read(fig):
    img, scale = fig.render(300)
    m = dark_mask(img, 110)
    h, w = m.shape
    cols = m.sum(axis=0)
    ax = int(np.argmax(cols[: w // 3]))  # y-axis line: the longest dark column in the left third
    while ax > 0 and cols[ax - 1] >= 0.9 * cols[ax]:
        ax -= 1  # left edge of the axis line
    rows = m.sum(axis=1)
    xaxis = int(np.argmax(rows))  # x-axis line: the longest dark row

    # y tick marks: rows with a dark run of >= 6 px ending at the axis line's left edge
    tick_rows = [y for y in range(h) if m[y, ax - 6:ax].all()]
    ticks = [float(np.mean(c)) for c in _clusters(tick_rows)]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    cal = calibrate(list(zip(ticks, TICK_VALUES)), log=True)

    # mean lines: dark runs >= MIN_LINE_PX inside the plot (right of the y axis, above the x axis)
    segs = []
    for y in range(h):
        if abs(y - xaxis) <= 3:
            continue
        for a, b in _runs(m[y, ax + 6:]):
            if b - a + 1 >= MIN_LINE_PX:
                segs.append((y, ax + 6 + a, ax + 6 + b))
    lines = []
    for y, a, b in sorted(segs, key=lambda s: (s[1] + s[2]) / 2):
        c = (a + b) / 2
        if lines and abs(lines[-1]["c"] - c) < 20:
            lines[-1]["rows"].append(y)
        else:
            lines.append({"c": c, "rows": [y]})
    if len(lines) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} mean lines, found {len(lines)}")

    resid_px = cal.residual / abs(cal.slope)  # calibration misfit (log10 units) as pixels
    groups = {}
    for label, ln in zip(LABELS, lines):
        ys = sorted(set(ln["rows"]))
        y = float(np.mean(ys))
        unc = RASTER_UNCERTAINTY_PX_300DPI + (ys[-1] - ys[0]) / 2 + resid_px
        lo, hi = cal.interval(y, unc)
        v = cal.value(y)
        groups[label] = {"points": [], "countable": False, "bar": {"mean": [v, min(lo, v), max(hi, v)]}}
    return {"groups": groups}
