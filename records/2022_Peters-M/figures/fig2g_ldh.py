"""Fig. 2G (p. 6 of szac061.pdf): lactate dehydrogenase in media (U/L) of MM iPSC-CMs, 0h / 4h / 24h of 1% O2.

Raster scatter (whole figure is one embedded image). Only the 4h group is read for its points: its five yellow
markers are drawn on top of the black mean line and SEM whiskers, so each is a whole, separate blob of the same
area (02-audit, Limits of reading: markers stand alone). In 0h the five red markers touch each other, and in 24h
black markers lie on the black whisker, so those groups are not read here.

Axis: y ticks 0..80 step 20 (labels drawn as raster; values taken from the printed labels in order, top = 80).
The tick marks are located in the render. Columns: x tick marks left to right = 0h, 4h, 24h.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
TICK_VALUES = [80, 60, 40, 20, 0]   # printed y tick labels, top to bottom
COLUMNS = ["0h", "4h", "24h"]       # printed x tick labels, left to right
READ = "4h"                         # the group whose markers stand alone
DARK = 128                          # grey level below which a pixel is ink
HALF = 11                           # half-width (px) of the SEM cap around the whisker at 300 dpi
LINE_MAX = 8                        # thickest (px) a mean line or cap may be at 300 dpi


def _runs(col: np.ndarray):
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
    rows = np.arange(max(a - 1, 0), min(b + 2, grey.shape[0]))
    w = 255.0 - grey[rows, x]
    return float((rows * w).sum() / w.sum())


def _line_row(grey, ink, xs, near, max_len):
    """Median centre of a horizontal black line near row `near`, over columns xs where its run is clean."""
    cs = []
    for x in xs:
        for a, b in _runs(ink[:, x]):
            if a <= near <= b and (b - a + 1) <= max_len:
                cs.append(_centre(grey, x, a, b))
    if len(cs) < 3:
        raise ValueError("line not found in enough clean columns")
    return float(np.median(cs))


def read(fig):
    img, s = fig.render(DPI)
    grey = img.astype(float).mean(axis=2)
    ink = grey < DARK
    rgb = img.astype(int)
    yellow = (rgb[:, :, 0] > 200) & (rgb[:, :, 1] > 150) & (rgb[:, :, 2] < 120)

    # axes: y axis = most inked column; x axis = most inked row
    ax_x = int(np.argmax(ink.sum(axis=0)))
    ax_y = int(np.argmax(ink.sum(axis=1)))
    top = int(np.where(ink[:, ax_x])[0].min())

    # y tick marks: rows where a short segment left of the axis is inked
    tick = ink[:, ax_x - 7:ax_x - 1].all(axis=1)
    bands = [(a, b) for a, b in _runs(tick) if a >= top - 2]
    if len(bands) != len(TICK_VALUES):
        raise ValueError(f"found {len(bands)} y ticks, expected {len(TICK_VALUES)}")
    marks = []
    for (a, b), v in zip(bands, TICK_VALUES):
        cy = float(np.median([_centre(grey, x, a, b) for x in range(ax_x - 7, ax_x - 1)]))
        marks.append((fig.to_page(0, cy, s)[1], v))
    cal = calibrate(marks)
    unc = RASTER_UNCERTAINTY_PX_300DPI / s + cal.residual / abs(cal.slope)

    # x tick marks: columns inked just below the x axis, right of the y axis
    below = ink[ax_y + 3:ax_y + 7, :].all(axis=0)
    xt = [(a + b) / 2 for a, b in _runs(below) if a > ax_x + 3]
    if len(xt) != len(COLUMNS):
        raise ValueError(f"found {len(xt)} x ticks, expected {len(COLUMNS)}")
    cx = int(round(xt[COLUMNS.index(READ)]))
    gap = min(abs(b - a) for a, b in zip(xt, xt[1:])) / 2

    # markers: yellow blobs in this column; each must be a whole marker (same area as the rest)
    bs = [b for b in blobs(yellow, min_area=20) if abs(b["x"] - cx) < gap]
    areas = np.array([b["area"] for b in bs], float)
    if not len(bs) or areas.max() > 1.3 * np.median(areas) or areas.min() < 0.7 * np.median(areas):
        raise ValueError(f"markers do not each stand alone: areas {areas.tolist()}")
    pts = []
    for b in sorted(bs, key=lambda b: b["y"]):
        px, py = fig.to_page(b["x"], b["y"], s)
        pts.append(point(cal, py, unc, (px, py)))

    # mean line and upper SEM cap (black), read in columns free of markers
    mk = np.zeros_like(ink)
    for b in bs:
        x0, y0, w, h = b["box"]
        mk[:, max(x0 - 1, 0):x0 + w + 1] = True
    def run_len(y):  # length of the horizontal ink run through the whisker column in row y
        if not ink[y, cx]:
            return 0
        a = cx
        while a > 0 and ink[y, a - 1]:
            a -= 1
        b = cx
        while b < ink.shape[1] - 1 and ink[y, b + 1]:
            b += 1
        return b - a + 1

    # caps and mean line are short horizontal runs; the significance bracket spans several columns
    line = np.array([2 * HALF - 1 <= run_len(y) <= 2 * gap for y in range(ax_y - 3)])
    rows = _runs(line)
    if len(rows) < 2:
        raise ValueError("cap and mean line not found")
    cap_mid = (rows[0][0] + rows[0][1]) // 2
    mean_mid = (rows[1][0] + rows[1][1]) // 2
    wide = [x for x in range(cx - 4 * HALF, cx + 4 * HALF + 1) if not mk[mean_mid, x] and ink[mean_mid, x]
            and abs(x - cx) > 1]
    mean_row = _line_row(grey, ink, wide, mean_mid, LINE_MAX)
    capx = [x for x in range(cx - HALF + 1, cx + HALF) if abs(x - cx) > 2]
    cap_row = _line_row(grey, ink, capx, cap_mid, LINE_MAX)

    def val(row):
        y = fig.to_page(cx, row, s)[1]
        v = cal.value(y)
        lo, hi = cal.interval(y, unc)
        return [v, min(lo, v), max(hi, v)]

    return {"groups": {READ: {"points": pts, "countable": True,
                              "bar": {"mean": val(mean_row), "error": val(cap_row)}}}}
