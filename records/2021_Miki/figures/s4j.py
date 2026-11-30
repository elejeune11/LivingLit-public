"""Supplementary Fig. 4j of 2021_Miki: minimum derivative value of AP traces in hiPSC (#8-5-3)-CMs treated with DMSO
(blue, n = 21) or T112 (red, n = 18) over 3 independent experiments. A dot plot: one marker per cell, the x position is
only the cell's place in the list (no axis), the y axis runs from 0 (top) to -45 (bottom).

The supplementary page is one embedded raster image (≈ 224 dpi), so the panel is read from a 300-dpi render.
The plot frame is the box of long dark lines; its top edge is the 0 line and its bottom edge the -45 line (the first
and last tick labels sit level with them; no tick marks are drawn), and the y calibration is fitted to these two edges.
The ten tick labels left of the frame (dark glyph rows grouped into text lines, read top to bottom as 0, -5, ..., -45,
the printed sequence) check it: their largest offset from the frame calibration (≈ 2 px, glyph centres are not exact
tick positions) is added to the interval as the calibration misfit.

Markers are filled discs, red for T112 and blue for DMSO; the legend lies right of the crop. T112 markers are drawn on
top: every red disc stands alone and complete (equal areas), so the 18 red markers are read as points. DMSO markers
are drawn underneath: three lie fully under red markers at 0 and one is partly covered, so only 18 of the 21 DMSO
cells are visible and the DMSO group is returned as not countable with no points (and there is no bar to read).
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
RED, BLUE = (255, 0, 0), (0, 0, 255)
TICK_VALUES = [0, -5, -10, -15, -20, -25, -30, -35, -40, -45]


def _frame(dark):
    h, w = dark.shape
    rows = np.where(dark.sum(1) > 0.3 * w)[0]
    cols = np.where(dark.sum(0) > 0.3 * h)[0]
    if len(rows) < 2 or len(cols) < 2:
        raise ValueError(f"frame not found: rows {rows}, cols {cols}")
    return rows.min(), rows.max(), cols.min(), cols.max()


def _label_rows(dark, top, bottom, left):
    """Vertical centres of the text lines just left of the frame (the tick labels); the rotated axis title lies
    further left (beyond 9 pt from the frame) and is excluded."""
    band = dark[:, max(0, left - 40): left - 2]
    on = band.sum(1) > 0
    lines, start = [], None
    for y, v in enumerate(on):
        if v and start is None:
            start = y
        if not v and start is not None:
            lines.append((start, y - 1))
            start = None
    if start is not None:
        lines.append((start, len(on) - 1))
    lines = [(a, b) for a, b in lines if top - 15 <= (a + b) / 2 <= bottom + 15 and b - a >= 3]
    return [(a + b) / 2 for a, b in lines]


def read(fig):
    img, scale = fig.render(DPI)
    dark = dark_mask(img, 100)
    top, bottom, left, right = _frame(dark)
    centres = _label_rows(dark, top, bottom, left)
    if len(centres) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick labels, got {len(centres)}: {centres}")
    cal = calibrate([(float(top), TICK_VALUES[0]), (float(bottom), TICK_VALUES[-1])])
    misfit_px = max(abs(c - (v - cal.intercept) / cal.slope) for c, v in zip(centres, TICK_VALUES))
    if misfit_px > 4.0:
        raise ValueError(f"tick labels disagree with the frame by {misfit_px:.1f} px")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit_px

    def inside(b):
        return left < b["x"] < right and top - 10 < b["y"] < bottom

    red = sorted((b for b in blobs(colour_mask(img, RED, 90), 20) if inside(b)), key=lambda b: b["x"])
    blue = [b for b in blobs(colour_mask(img, BLUE, 90), 20) if inside(b)]
    areas = [b["area"] for b in red]
    if not red or max(areas) > 1.15 * min(areas):
        raise ValueError(f"red markers are not all complete discs: areas {areas}")
    points = []
    for b in red:  # left to right; the x position is only list order and is not returned as x
        px, py = fig.to_page(b["x"], b["y"], scale)
        points.append(point(cal, b["y"], unc, (px, py)))
    if len(blue) == 0:
        raise ValueError("no DMSO markers found")
    return {"groups": {
        "minderiv: T112": {"points": points, "countable": True},
        "minderiv: DMSO": {"points": [], "countable": False},
    }}
