"""Extended Data Fig. 2f: surrogate conduction velocity, individual tissues with mean ± s.e.m. lines (raster, 600 dpi).

The y axis is calibrated on its tick marks (0, 10, 20, 30 cm/s). Markers are filled shapes much thicker than the
mean and s.e.m. lines, so a morphological opening of the dark mask removes the lines and keeps each marker whole;
markers that touch a line are then separated from it. Each remaining blob is one tissue; its centroid row is read.
The mean is the row with most line ink in the group's column, the upper error end the cap row above it.
Only Control (early-stage) and Late-stage intensity are read: the early-stage intensity triangles overlap each other
(and their mean is printed in the text).
"""
import cv2
import numpy as np

import _util as U
from livinglit.figures.source import blobs, point

# page-x ranges (pt) of each category's column, and the item/group each feeds
COLUMNS = {"ED2f_cv/e_ctrl": (96, 132), "ED2f_cv/l_int": (142, 184)}
OPEN_PT = 1.6          # opening size: lines are ~0.45 pt thick, markers ~4 pt across


def _rows_of(mask_rows):
    return [(a + b) / 2.0 for a, b in U.runs(mask_rows)]


def read(fig):
    img, s = U.load(fig)
    ax, _ = U.axis_x(img, int((78 - fig.crop[0]) * s), int((92 - fig.crop[0]) * s))
    rows = U.find_ticks(img, ax, 110, (8, 60), "marks")
    cal = U.calib_rows(fig, s, rows, [30, 20, 10, 0])
    base = U.row_of(cal, fig, s, 0.0)
    d = U.dark(img).astype(np.uint8)
    d[int(base) - 6:, :] = 0                 # x axis and labels
    d[:, :int(ax) + 15] = 0                  # y axis, ticks, labels
    k = int(round(OPEN_PT * s)) | 1
    se = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    marks = cv2.morphologyEx(d, cv2.MORPH_OPEN, se)
    near = cv2.dilate(marks, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    lines = (d > 0) & (near == 0)
    unc = U.UNC_PT + U.resid_pt(cal)
    out = {}
    for label, (x0p, x1p) in COLUMNS.items():
        x0, x1 = int((x0p - fig.crop[0]) * s), int((x1p - fig.crop[0]) * s)
        sub = np.zeros_like(marks)
        sub[:, x0:x1] = marks[:, x0:x1]
        bl = blobs(sub, min_area=200)
        areas = [b["area"] for b in bl]
        if not bl or max(areas) > 1.6 * min(areas):
            raise ValueError(f"{label}: marker areas {areas} are not one marker each")
        pts = []
        for b in sorted(bl, key=lambda b: b["x"]):
            px, py = fig.to_page(b["x"], b["y"], s)
            pts.append(point(cal, py, unc, (px, py)))
        # mean and upper s.e.m. cap: rows of horizontal line ink in this column
        cnt = lines[:, x0:x1].sum(axis=1)
        mrow = int(np.argmax(cnt))
        L = cnt[mrow]
        mean_rows = [r for r in range(mrow - 8, mrow + 9) if cnt[r] >= 0.6 * L]
        mean_px = (min(mean_rows) + max(mean_rows)) / 2.0
        capmask = (cnt >= 0.25 * L) & (cnt < 0.8 * L)
        caps = [r for r in _rows_of(capmask) if r < mean_px - 4]
        if not caps:
            raise ValueError(f"{label}: no upper s.e.m. cap found")
        cap_px = max(caps)                   # the nearest cap above the mean line
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": U.reading(cal, mean_px, s, fig), "error": U.reading(cal, cap_px, s, fig)}}
    return {"groups": out}
