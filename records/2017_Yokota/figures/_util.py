"""Helpers for 2017_Yokota's raster figure panels (this paper's alone)."""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, colour_mask, dark_mask, blobs


def runs(flags) -> list[tuple[int, int]]:
    """Consecutive True runs as (first, last) indices."""
    out, start = [], None
    for i, v in enumerate(list(flags) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def axis_line(dm: np.ndarray, axis: str, lo: int, hi: int, min_len: int) -> float:
    """Centre (px) of the dark axis line: columns (axis 'y') or rows (axis 'x') between lo and hi whose dark count
    reaches min_len."""
    counts = dm[:, lo:hi].sum(axis=0) if axis == "y" else dm[lo:hi, :].sum(axis=1)
    idx = [lo + i for i, c in enumerate(counts) if c >= min_len]
    if not idx:
        raise ValueError(f"no {axis}-axis line between {lo} and {hi}")
    return float(np.mean(idx))


def major_ticks(dm: np.ndarray, axis: str, line: float, span: tuple[int, int], major_len: int) -> list[float]:
    """Centres (px) of tick marks at least major_len px long, drawn outside the axis line (left of a y axis, below
    an x axis), within span along the axis."""
    a, b = span
    if axis == "y":
        c = int(round(line))
        lens = dm[a:b, c - 25:c - 3].sum(axis=1)
    else:
        r = int(round(line))
        lens = dm[r + 4:r + 26, a:b].sum(axis=0)
    return [a + (s + e) / 2 for s, e in runs(lens > 3) if lens[s:e + 1].max() >= major_len]


def calibration(fig, ticks_px: list[float], labels: list[float], axis: str, scale: float):
    """Calibrate page position (pt) to axis value from major ticks matched in order to the printed labels."""
    if len(ticks_px) != len(labels):
        raise ValueError(f"{axis}: found {len(ticks_px)} major ticks for {len(labels)} printed labels")
    if axis == "y":
        marks = [(fig.to_page(0, p, scale)[1], v) for p, v in zip(ticks_px, labels)]
    else:
        marks = [(fig.to_page(p, 0, scale)[0], v) for p, v in zip(ticks_px, labels)]
    return calibrate(marks)


def interval(cal, pos: float, scale: float) -> tuple[float, float, float]:
    """Value at a page position with its interval: 0.6 px at 300 dpi plus the calibration misfit."""
    unc = RASTER_UNCERTAINTY_PX_300DPI * (300 / 72.0) / scale
    v = cal.value(pos)
    lo, hi = cal.interval(pos, unc)
    return v, min(lo, v) - cal.residual, max(hi, v) + cal.residual


def markers(img: np.ndarray, rgb, tol: int, area: tuple[int, int], xspan: tuple[int, int]) -> list[dict]:
    """Colour blobs of one marker's size within a horizontal span (px)."""
    return sorted((b for b in blobs(colour_mask(img, rgb, tol), area[0], area[1]) if xspan[0] <= b["x"] < xspan[1]),
                  key=lambda b: b["x"])


__all__ = ["runs", "axis_line", "major_ticks", "calibration", "interval", "markers", "dark_mask"]
