"""Fig. S13a,b: live cells and live cardiomyocytes per filament, control (spheroid) vs aOBB (raster panels).

The figure is one embedded image (no vector objects, no text layer). Panels a and b each have a
y axis with four raster tick marks (labels printed 0, 200000, 400000, 600000, bottom to top); each
panel is calibrated from its own ticks. Markers are black (control squares, aOBB circles, ~21 px at
300 dpi); bars are filled with colour and outlined in black, error bars are black (mean ± SD, legend).
Some markers touch the error-bar line, a cap or the bar's top outline, but no marker touches another,
so the black mask is opened with a disk (radius 4 px) wider than every line (≤5 px) and narrower than
a marker: each marker then stands alone as one blob. A marker whose blob box is taller or wider than
a free marker's widens its interval by half the excess. The mean is the bar's top outline (the black
run just above the bar's colour fill, median over the bar's columns); the error is the upper cap (the
thin black run on both sides of the error line, nearest above the mean). Panel c (hNDFs) is not read:
figures-needed lists only a and b.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate

DPI = 300
TICK_VALUES = [0, 200000, 400000, 600000]  # printed tick labels, bottom to top
OPEN_RADIUS = 4  # px: removes lines (≤5 px wide), keeps markers (~21 px)
PANEL_SPLIT = 640  # px column between panel a (left) and panel b (right) in the crop

# Bars in the crop, left to right: (panel, label).
BARS = [("a", "Live cells, Control"), ("a", "Live cells, aOBB"),
        ("b", "Live CMs, Control"), ("b", "Live CMs, aOBB")]


def _runs(flags, offset=0):
    """Contiguous runs of True as (first, last) indices plus offset."""
    out, st = [], None
    for i, v in enumerate(list(flags) + [False]):
        if v and st is None:
            st = i
        if not v and st is not None:
            out.append((offset + st, offset + i - 1))
            st = None
    return out


def _calibration(fig, blk, scale, c0, c1):
    cols = blk[:, c0:c1].sum(axis=0)
    axis_col = c0 + int(np.argmax(cols))
    while blk[:, axis_col - 1].sum() >= 0.95 * cols[axis_col - c0]:
        axis_col -= 1  # move to the left edge of the axis line
    strip = blk[:, axis_col - 14: axis_col - 1]
    ticks = _runs(strip.sum(axis=1) >= 10)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, found {ticks}")
    centres = sorted(((a + b) / 2 + 0.5 for a, b in ticks), reverse=True)  # bottom first
    marks = [(fig.to_page(0, c, scale)[1], v) for c, v in zip(centres, TICK_VALUES)]
    return calibrate(marks)


def _value(cal, fig, scale, row, extra_px=0.0):
    y = fig.to_page(0, row, scale)[1]
    unc = (RASTER_UNCERTAINTY_PX_300DPI + extra_px) / scale
    v = cal.value(y)
    lo, hi = cal.interval(y, unc)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def _top_outline(blk, fill, c0, c1):
    """Median centre row of the black run just above the first fill pixel, over the bar's columns."""
    rows = []
    for c in range(c0 + 3, c1 - 2):
        f = np.flatnonzero(fill[:, c])
        if not len(f):
            continue
        r = f[0] - 1
        while not blk[r, c] and r > f[0] - 4:  # step over the anti-aliased edge (≤3 px)
            r -= 1
        if not blk[r, c]:
            continue
        b = r
        while blk[r - 1, c]:
            r -= 1
        if b - r <= 5:  # a line, not a marker sitting on the outline
            rows.append((r + b) / 2 + 0.5)
    if len(rows) < 10:
        raise ValueError(f"top outline not found in cols {c0}-{c1}")
    return float(np.median(rows))


def _upper_cap(blk, centre, below):
    """Centre row of the thin black run present on both sides of the error line, nearest above `below`."""
    sides = []
    for d0, d1 in ((-14, -5), (5, 14)):
        full = blk[:, centre + d0: centre + d1 + 1].mean(axis=1) >= 0.9
        sides.append({r for r in _runs(full) if r[1] - r[0] <= 4 and r[1] < below - 3})
    common = sorted(sides[0] & sides[1])
    if not common:
        raise ValueError(f"no upper cap above row {below} at col {centre}")
    a, b = common[-1]
    return (a + b) / 2 + 0.5


def read(fig):
    img, scale = fig.render(DPI)
    blk = img.max(axis=2) < 90  # black: markers, outlines, error bars, axes (not the coloured fills)
    fill = (img.max(axis=2).astype(int) - img.min(axis=2)) > 60  # coloured bar fills
    h, w = blk.shape
    cals = {"a": _calibration(fig, blk, scale, 0, PANEL_SPLIT),
            "b": _calibration(fig, blk, scale, PANEL_SPLIT, w)}
    bars = _runs(fill.sum(axis=0) > 20)
    if len(bars) != len(BARS):
        raise ValueError(f"expected {len(BARS)} bars, found {bars}")
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * OPEN_RADIUS + 1,) * 2)
    opened = cv2.morphologyEx(blk.astype(np.uint8), cv2.MORPH_OPEN, k) > 0
    axis_rows = _runs(blk.sum(axis=1) >= 0.5 * w)
    x_axis_top = axis_rows[0][0]
    found = [b for b in blobs(opened, min_area=250, max_area=900) if b["y"] < x_axis_top - 5]
    free = int(np.median([max(b["box"][2], b["box"][3]) for b in found]))
    out = {}
    for (panel, label), (c0, c1) in zip(BARS, bars):
        cal = cals[panel]
        pts = []
        for b in sorted((b for b in found if c0 - 10 <= b["x"] <= c1 + 10), key=lambda b: b["y"]):
            excess = max(b["box"][2], b["box"][3]) - free
            unc = (RASTER_UNCERTAINTY_PX_300DPI + max(0, excess) / 2) / scale
            y = fig.to_page(0, b["y"] + 0.5, scale)[1]
            v = cal.value(y)
            lo, hi = cal.interval(y, unc)
            pts.append({"value": v, "lo": min(lo, v) - cal.residual, "hi": max(hi, v) + cal.residual,
                        "at": list(fig.to_page(b["x"] + 0.5, b["y"] + 0.5, scale))})
        top_row = _top_outline(blk, fill, c0, c1)
        cap_row = _upper_cap(blk, (c0 + c1) // 2, top_row)
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": _value(cal, fig, scale, top_row),
                              "error": _value(cal, fig, scale, cap_row)}}
    return {"groups": out}
