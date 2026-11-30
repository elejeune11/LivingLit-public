"""Supplementary Fig. 4A–B (2019_Acun): beat force magnitude (nN) of F-iCMs (A) and E-iCMs (B) by culture day,
with NRVCMs as a control.

The figure is a raster image embedded in the supplement .docx (word/media/image4.png, 1405 x 912 px, shown at
5.69 in wide, so about 247 px per inch). Each column plots many red points, a blue mean dot and a blue error bar
with caps. The red points overlap into continuous runs in most columns, so no point stands alone and none is
counted (countable: false); only the mean and the upper end of the error bar are read.

Positions (`at`) are pixels of that image, not PDF points.
"""
from __future__ import annotations

import numpy as np

from _util import docx_image, label_rows
from livinglit.figures.source import blobs, calibrate

IMAGE = "word/media/image4.png"
UNC = 1.0  # px: 0.6 px at 300 dpi measured, widened for an image embedded at ~247 ppi and dots under bar lines

# panel: (y-axis label strip x0, x1; label strip y0, y1; tick values top to bottom; x-axis row; plot x range)
PANELS = {
    "A": dict(lab_x=(70, 110), lab_y=(90, 336), values=(800, 600, 400, 200), axis_row=340, xr=(116, 640),
              prefix="F"),
    "B": dict(lab_x=(75, 117), lab_y=(520, 772), values=(800, 600, 400, 200), axis_row=778, xr=(123, 640),
              prefix="E"),
}
COLUMNS = ("NRVCM", "d21", "d35", "d55", "d75", "d100", "d120")  # x-axis labels left to right
# NRVCMs are plotted in both panels (the two columns agree within a pixel); only panel B, where the
# '#' comparisons against NRVCMs are drawn, is read
NRVCM_PANEL = "B"


def _ticks(img, axis_row, xr):
    """Centres of the grey tick stubs drawn just above the x-axis line."""
    sub = img[axis_row - 3:axis_row, xr[0]:xr[1]].astype(int)
    grey = (np.abs(sub - sub.mean(axis=2, keepdims=True)).max(axis=2) < 15) & (sub.mean(axis=2) < 235)
    hit = grey.any(axis=0)
    xs, run = [], []
    for i, h in enumerate(hit):
        if h:
            run.append(i)
        elif run:
            xs.append(xr[0] + (run[0] + run[-1]) / 2)
            run = []
    if run:
        xs.append(xr[0] + (run[0] + run[-1]) / 2)
    return xs


def _columns(img, axis_row, xr):
    """Seven evenly spaced category positions, fitted to the tick stubs that markers do not hide."""
    xs = _ticks(img, axis_row, xr)
    step = np.median(np.diff(xs))
    idx = [round((x - xs[0]) / step) for x in xs]
    if len(set(idx)) != len(idx) or max(idx) > len(COLUMNS) - 1:
        raise ValueError(f"unexpected x tick stubs {xs}")
    s, c = np.polyfit(idx, xs, 1)
    if np.max(np.abs(np.polyval([s, c], idx) - xs)) > 1.0:
        raise ValueError(f"x tick stubs not evenly spaced {xs}")
    return [s * i + c for i in range(len(COLUMNS))]


def _weighted_centre(weights, offset):
    w = np.clip(weights, 0, None)
    return offset + float((w * np.arange(len(w))).sum() / w.sum())


def _caps(img, cx, y0, y1):
    """Error-bar caps: blue tint (B - R) in the two pixel columns just outside the red markers."""
    sig = np.zeros(y1 - y0)
    for x in (int(round(cx - 4.5)), int(round(cx + 4.5))):
        col = img[y0:y1, x].astype(int)
        sig += np.clip(col[:, 2] - col[:, 0], 0, None)
    on = sig > 40
    runs, start = [], None
    for i, h in enumerate(on):
        if h and start is None:
            start = i
        if not h and start is not None:
            runs.append((start, i))
            start = None
    if start is not None:
        runs.append((start, len(on)))
    return [_weighted_centre(sig[a - 1:b + 1], y0 + a - 1) for a, b in runs]


def _mean_dot(img, cx, y0, y1):
    """Centre of the solid blue mean dot (the largest saturated-blue blob near the column)."""
    x0, x1 = int(cx - 7), int(cx + 8)
    sub = img[y0:y1, x0:x1].astype(int)
    mask = (sub[:, :, 2] > 200) & (sub[:, :, 0] < 70) & (sub[:, :, 1] < 70)
    bs = [b for b in blobs(mask, min_area=6) if b["box"][3] >= 4]
    if not bs:
        raise ValueError(f"no mean dot at x={cx:.1f}")
    b = max(bs, key=lambda b: b["area"])
    return x0 + b["x"], y0 + b["y"]


def read(fig):
    img = docx_image(fig, IMAGE)
    groups = {}
    for panel, p in PANELS.items():
        runs = label_rows(img, *p["lab_x"], *p["lab_y"])
        if len(runs) != len(p["values"]):
            raise ValueError(f"panel {panel}: found {len(runs)} y tick labels, expected {len(p['values'])}")
        cal = calibrate([((a + b) / 2, v) for (a, b), v in zip(runs, p["values"])])
        res_px = cal.residual / abs(cal.slope)
        unc = UNC + res_px
        top = p["lab_y"][0] - 40
        for cx, col in zip(_columns(img, p["axis_row"], p["xr"]), COLUMNS):
            if col == "NRVCM" and panel != NRVCM_PANEL:
                continue
            label = "NRVCM_" + panel if col == "NRVCM" else f"{p['prefix']}_{col}"
            caps = _caps(img, cx, top, p["axis_row"])
            if len(caps) != 2:
                raise ValueError(f"{label}: expected two error-bar caps, found {caps}")
            up, low = caps
            # the dot lies between the caps; leave out the cap rows so they do not pull its centre
            _, my = _mean_dot(img, cx, int(up + 2), int(round(low - 1)))
            if not up < my < low:
                raise ValueError(f"{label}: mean {my:.1f} not between caps {caps}")
            mean = [cal.value(my), *cal.interval(my, unc)]
            err = [cal.value(up), *cal.interval(up, unc)]
            groups[label] = {"points": [], "countable": False, "bar": {"mean": mean, "error": err}}
    return {"groups": groups}
