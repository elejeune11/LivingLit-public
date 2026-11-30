"""Helpers for 2021_Melby's raster box plots (this paper's alone).

The journal's Fig. 2 is one embedded image (300 dpi). Tick labels are pixels, so each
axis is calibrated from its tick marks (short dark runs left of the y-axis line) matched
top-down to the printed label values the script lists. Markers are black; box fills are
orange and blue, box edges, medians, whiskers and caps are black lines 2-3 px thick.
A morphological opening with a disk wider than those lines removes the lines and keeps
the markers (~9-11 px across), so a marker sitting on a line becomes a blob of its own.
A blob larger than one marker (two markers touching) makes the whole group not countable.
"""
from __future__ import annotations

import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

BLACK = 90          # max channel below this is black ink (the blue fill is (60-80, 90+, 170+)-ish, excluded)
TICK_INK = 180      # tick marks are anti-aliased, 2-3 px long
OPEN_PX = 6         # opening disk: wider than any line (≤3 px), narrower than a marker (≥8 px)
MAX_MARKER_PX = 12  # a blob wider or taller than this after opening is more than one marker
MAX_MARKER_AREA = 100
BOX_ROW_MIN = 80    # a box edge or median spans the ~87 px box; caps and brackets are shorter


def black(img):
    return img.max(axis=2) < BLACK


def y_axis(img, x0, x1, y0, y1):
    """Column of the y-axis line (darkest column in the left part of the panel) and its left edge."""
    b = black(img)
    cols = b[y0:y1, x0:x1].sum(axis=0)
    ax = x0 + int(np.argmax(cols[: min(120, x1 - x0)]))
    g = img.astype(int).mean(axis=2)
    mid = (y0 + y1) // 2
    left = ax
    while g[mid, left - 1] < TICK_INK:
        left -= 1
    return ax, left


def y_ticks(img, left, y0, y1):
    """Centres (px) of tick marks just left of the axis line, top to bottom."""
    g = img.astype(int).mean(axis=2)
    ink = 255 - g[y0:y1, left - 3:left].mean(axis=1)
    rows = [y0 + i for i in range(len(ink)) if ink[i] > 40]
    runs, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            runs.append(cur)
            cur = []
        cur.append(r)
    if cur:
        runs.append(cur)
    out = []
    for run in runs:  # ink-weighted centre of each run
        w = np.array([ink[r - y0] for r in run], float)
        out.append(float((np.array(run, float) * w).sum() / w.sum()))
    return out


def x_axis_row(img, ax, y0, y1):
    """Bottom row of the x-axis line (longest black row of the panel, right of the y axis)."""
    b = black(img)
    rows = b[y0:y1, ax + 30: ax + 280].sum(axis=1)
    r = y0 + int(np.argmax(rows))
    while b[r + 1, ax + 50]:
        r += 1
    return r


def group_centres(img, ax, xrow):
    """x (px) of the category ticks hanging below the x-axis line, left to right."""
    b = img.max(axis=2) < 120
    cols = [x for x in range(ax + 5, min(ax + 300, img.shape[1])) if b[xrow + 2, x] and b[xrow + 3, x]]
    groups, cur = [], []
    for c in cols:
        if cur and c != cur[-1] + 1:
            groups.append(cur)
            cur = []
        cur.append(c)
    if cur:
        groups.append(cur)
    return [float(np.mean(gp)) for gp in groups]


def markers(img, cx, y0, y1, half=25, max_px=MAX_MARKER_PX, max_area=MAX_MARKER_AREA):
    """Marker blobs (after removing lines) in a column centred on cx, between rows y0 and y1."""
    x0 = int(round(cx - half))
    sub = black(img)[y0:y1, x0:x0 + 2 * half + 1].astype(np.uint8)
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (OPEN_PX, OPEN_PX))
    opened = cv2.morphologyEx(sub, cv2.MORPH_OPEN, ker)
    found = blobs(opened, min_area=20)
    for f in found:
        f["x"] += x0
        f["y"] += y0
        f["single"] = f["box"][2] <= max_px and f["box"][3] <= max_px and f["area"] <= max_area
    return sorted(found, key=lambda f: f["y"])


def box_lines(img, cx, y0, y1, half=50):
    """Centres (px) of the long black rows (box top, median, box bottom) in the group's box column."""
    b = black(img)
    x0 = int(round(cx - half))
    cnt = b[y0:y1, x0:x0 + 2 * half + 1].sum(axis=1)
    rows = [y0 + i for i in range(len(cnt)) if cnt[i] >= BOX_ROW_MIN]
    runs, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            runs.append(cur)
            cur = []
        cur.append(r)
    if cur:
        runs.append(cur)
    return [float(np.mean(r)) for r in runs]


def read_box_panel(fig, img, scale, window, tick_values, labels, max_px=MAX_MARKER_PX, max_area=MAX_MARKER_AREA):
    """Read one box-and-points panel: points where every marker stands alone, and the box quartiles."""
    x0, y0, x1, y1 = window
    ax, left = y_axis(img, x0, x1, y0, y1)
    ticks = y_ticks(img, left, y0, y1)
    if len(ticks) != len(tick_values):
        raise ValueError(f"found {len(ticks)} y ticks, labels list {len(tick_values)}")
    cal = calibrate(list(zip(ticks, tick_values)))
    unc = RASTER_UNCERTAINTY_PX_300DPI + abs(cal.residual / cal.slope)  # px at 300 dpi + calibration misfit
    xrow = x_axis_row(img, ax, y0, y1)
    centres = group_centres(img, ax, xrow)
    if len(centres) != len(labels):
        raise ValueError(f"found {len(centres)} category ticks for {len(labels)} groups")
    out = {}
    top = int(round(ticks[0])) - 15
    for label, cx in zip(labels, centres):
        ms = markers(img, cx, top, xrow - 3, max_px=max_px, max_area=max_area)
        countable = bool(ms) and all(m["single"] for m in ms)
        pts = [point(cal, m["y"], unc, fig.to_page(m["x"], m["y"], scale)) for m in ms] if countable else []
        g = {"points": pts, "countable": countable}
        lines = box_lines(img, cx, top, xrow - 3)
        if len(lines) == 3:  # top edge (q3), median, bottom edge (q1); a collapsed box gives fewer
            q3, med, q1 = (point(cal, y, unc, (0, 0)) for y in lines)
            g["bar"] = {k: [p["value"], p["lo"], p["hi"]] for k, p in (("median", med), ("q1", q1), ("q3", q3))}
        out[label] = g
    return out
