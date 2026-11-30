"""Helpers for 2022_Floy's raster bar-and-point panels (this paper's alone)."""
from __future__ import annotations

import numpy as np
import cv2

from livinglit.figures.source import calibrate, point, RASTER_UNCERTAINTY_PX_300DPI


def runs(v: np.ndarray) -> list[tuple[int, int]]:
    """Half-open runs of True in a 1-d boolean array."""
    r = np.diff(np.concatenate([[0], v.astype(int), [0]]))
    return list(zip(np.where(r == 1)[0].tolist(), np.where(r == -1)[0].tolist()))


def ticks(grey: np.ndarray, frame: tuple[int, int, int, int], first: float, step: float, count: int):
    """Tick marks left of the frame's y axis, centred on their darkness, matched bottom-up to tick label values
    (first, first+step, ...); the number found must equal the number of labels printed."""
    x0, y0, x1, y1 = frame
    win = 255 - grey[:, x0 - 10:x0 - 2]  # the light-grey tick marks, between the tick labels and the axis line
    dark = (grey[:, x0 - 10:x0 - 2] < 215).sum(1) >= 6
    found = []
    for s, e in runs(dark[y0 - 10:y1 + 10]):
        s, e = s + y0 - 10 - 1, e + y0 - 10 + 1  # one row either side for the anti-aliased edges
        w = win[s:e].sum(1).astype(float)
        found.append(float((np.arange(s, e) * w).sum() / w.sum()))
    if len(found) != count:
        raise ValueError(f"expected {count} y ticks, found {len(found)}: {found}")
    found.sort(reverse=True)  # bottom first
    return [(y, round(first + i * step, 9)) for i, y in enumerate(found)]


def axis(fig, scale, grey, frame, first, step, count):
    """Calibration in page points, and the per-reading interval (0.6 px at 300 dpi plus the calibration misfit)."""
    marks = [(fig.to_page(0, y, scale)[1], v) for y, v in ticks(grey, frame, first, step, count)]
    cal = calibrate(marks)
    unc = RASTER_UNCERTAINTY_PX_300DPI / scale + cal.residual / abs(cal.slope)
    return cal, unc


def blobs_in(mask: np.ndarray, box: tuple[int, int, int, int], kernel: int):
    """Connected components of the mask inside box after an opening that removes lines thinner than the kernel."""
    bx0, by0, bx1, by1 = box
    m = mask[by0:by1, bx0:bx1].astype(np.uint8)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel, kernel))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)
    n, _, st, ce = cv2.connectedComponentsWithStats(m, connectivity=8)
    return [{"x": ce[i][0] + bx0, "y": ce[i][1] + by0, "w": int(st[i, 2]), "h": int(st[i, 3]), "area": int(st[i, 4])}
            for i in range(1, n)]


def markers(blobs, single: tuple[int, int, int], pair: tuple[int, int, int, int] | None):
    """Marker centres. A blob within one marker's size (w, h, max area) is one marker. A blob one marker high and
    two wide (pair = w_min, w_max, area_min, area_max: two dots side by side at one height, as the plotting software
    spreads tied values) is two markers at that height. Anything else means markers overlap: None (not countable)."""
    sw, sh, sa = single
    out = []
    for b in sorted(blobs, key=lambda b: (b["y"], b["x"])):
        if b["w"] <= sw and b["h"] <= sh and b["area"] <= sa:
            out.append((b["x"], b["y"]))
        elif pair and b["h"] <= sh and pair[0] <= b["w"] <= pair[1] and pair[2] <= b["area"] <= pair[3]:
            out += [(b["x"] - b["w"] / 4, b["y"]), (b["x"] + b["w"] / 4, b["y"])]
        else:
            return None
    return out or None


def bar_top(mask: np.ndarray, xc: int, offset: int, bottom: int, top: int) -> float:
    """Centre of the first line met scanning up from the axis at xc + offset (the bar's top edge)."""
    col = mask[top:bottom, xc + offset]
    rs = runs(col)
    if not rs:
        raise ValueError(f"no bar top at x={xc + offset}")
    s, e = rs[-1]
    return top + (s + e - 1) / 2


def upper_cap(mask: np.ndarray, xc: int, width: tuple[int, int], top: int, bottom: int) -> float | None:
    """Centre of the topmost horizontal run through xc whose length is a cap's (between width[0] and width[1]);
    None when no such run (an error bar of zero length, or a cap hidden under markers)."""
    rows = []
    for y in range(top, bottom):
        for s, e in runs(mask[y]):
            if s <= xc < e and width[0] <= e - s <= width[1]:
                rows.append(y)
    if not rows:
        return None
    first = [rows[0]]
    for y in rows[1:]:
        if y - first[-1] > 1:
            break
        first.append(y)
    return float(np.mean(first))


def to_points(fig, scale, cal, unc, centres):
    pts = []
    for px, py in sorted(centres, key=lambda c: c[1]):
        x, y = fig.to_page(px, py, scale)
        pts.append(point(cal, y, unc, (x, y)))
    return pts


def bar(fig, scale, cal, unc, mean_y_px, err_y_px):
    def one(py):
        y = fig.to_page(0, py, scale)[1]
        p = point(cal, y, unc, (0, y))
        return [p["value"], p["lo"], p["hi"]]
    out = {"mean": one(mean_y_px)}
    if err_y_px is not None:
        out["error"] = one(err_y_px)
    return out
