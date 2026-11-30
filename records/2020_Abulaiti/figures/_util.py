"""Helpers for 2020_Abulaiti's raster scatter panels (Fig. 6c, Supplementary Fig. 4).

Each panel is an Excel scatter chart embedded as an image: light-grey gridlines at every
major tick, three filled blue dots (one per dose) and a dotted blue trend line. Tick labels
are part of the image (no PDF words), so each script states the tick values and this helper
finds the gridlines they sit on.
"""
from __future__ import annotations

import cv2
import numpy as np
from livinglit.figures.source import blobs, calibrate, point


def _clusters(idx):
    out, cur = [], []
    for i in idx:
        if cur and i - cur[-1] > 2:
            out.append(cur)
            cur = []
        cur.append(int(i))
    if cur:
        out.append(cur)
    return [float(np.mean(c)) for c in out]


def gridlines(img: np.ndarray, axis: str, min_frac: float = 0.6) -> list[float]:
    """Pixel centres of grey lines spanning at least min_frac of the plot (rows for y, columns for x)."""
    g = img.astype(int)
    grey = ((np.abs(g[:, :, 0] - g[:, :, 1]) < 8) & (np.abs(g[:, :, 1] - g[:, :, 2]) < 8)
            & (g[:, :, 0] > 150) & (g[:, :, 0] < 240))
    if axis == "y":
        prof, span = grey.sum(1), img.shape[1]
    else:
        prof, span = grey.sum(0), img.shape[0]
    return _clusters(np.where(prof > min_frac * span)[0])


def vertical_gridlines(img: np.ndarray, top: float, bottom: float, min_frac: float = 0.5) -> list[float]:
    """Columns that are a thin neutral-grey local minimum in at least min_frac of the rows between
    the top and bottom gridlines (upsampled ~200 dpi images blur the vertical lines; text and the
    black axis arrow are not thin grey minima along the whole plot)."""
    band = img[int(top) + 3:int(bottom) - 3].astype(int)
    m = band.mean(2)
    neutral = (band.max(2) - band.min(2)) < 10
    left, right = np.roll(m, 2, axis=1), np.roll(m, -2, axis=1)
    loc = (m > 150) & (m < 238) & neutral & (m < left - 5) & (m < right - 5)
    return _clusters(np.where(loc.mean(0) > min_frac)[0])


def axis_cal(img, axis: str, ticks: list[float], min_frac: float = 0.6):
    """Calibration from the gridlines matched, in order, to the stated tick values."""
    if axis == "x":
        ys = gridlines(img, "y", min_frac)
        lines = vertical_gridlines(img, ys[0], ys[-1])
    else:
        lines = gridlines(img, axis, min_frac)
    if len(lines) != len(ticks):
        raise ValueError(f"{axis}: found {len(lines)} gridlines at {lines}, expected {len(ticks)} for {ticks}")
    vals = list(reversed(ticks)) if axis == "y" else list(ticks)  # image rows grow downward
    return calibrate(list(zip(lines, vals)))


def dots(img) -> list[dict]:
    """Filled blue dots; a 7-px opening removes the thin dotted trend line touching a dot."""
    g = img.astype(int)
    blue = (g[:, :, 2] - g[:, :, 0] > 80).astype(np.uint8)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    return sorted(blobs(cv2.morphologyEx(blue, cv2.MORPH_OPEN, k), min_area=80), key=lambda b: b["x"])


def read_panel(fig, yticks, xticks, labels, unc_px_300):
    """Three dots, assigned to labels in order of beating rate (x); y is the displacement distance.

    The beating rate (x) is read for the report only: it is a second measure of the same HMD,
    not a dose, so it is not stored as the point's x.
    """
    img, scale = fig.render(300)
    ycal = axis_cal(img, "y", yticks)
    xcal = axis_cal(img, "x", xticks)
    ds = dots(img)
    if len(ds) != len(labels):
        raise ValueError(f"found {len(ds)} dots, expected {len(labels)}")
    groups = {}
    for lab, d in zip(labels, ds):
        p = point(ycal, d["y"], unc_px_300, fig.to_page(d["x"], d["y"], scale))
        p["lo"] -= ycal.residual
        p["hi"] += ycal.residual
        groups[lab] = {"points": [p], "countable": True}
        groups[lab]["_rate_bpm"] = xcal.value(d["x"])
    return {"groups": groups}
