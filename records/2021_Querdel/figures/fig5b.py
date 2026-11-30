"""Fig. 5B (2021_Querdel): % Ki67+ of PCM1+ nuclei, bar chart (mean, error bar) with one dot per EHT
patch or heart, in the page's one embedded raster image (~200 dpi native). Tick labels are not text, so
the axis is calibrated from the tick marks on the axis line (printed 25, 20, 15, 10, 5, 0).

Only the 2 Weeks group is read (the one group figures-needed lists). Its three dots (printed N=3 hearts)
are found as blobs of a dark mask opened with a disc smaller than a dot (≈9 px at 300 dpi) and larger
than any line (≤4 px), which removes outlines, the error-bar line and its caps but keeps each dot.
Two dots stand alone inside the bar. The top dot sits on the upper error-bar cap, with the
error-bar line running into it from below; it is the only ink of dot size there, so it is counted, and
its centre is taken from its free top edge plus the median radius of the free dots, with the interval
reaching to the opened blob's centroid (which cap ink left over after opening can pull down).
The bar mean is the bar's top outline (from the side walls); the error bar's upper end is the cap's
centre row, measured in the two columns just beyond the top dot, where only cap ink lies.
"""
from __future__ import annotations

import numpy as np

from _util import DARK, axis_column, bar_top, bars, calibrate_axis, fill_mask, interval_px, tick_rows
from livinglit.figures.source import blobs, point

FILL = (205, 203, 203)
TICKS = [25.0, 20.0, 15.0, 10.0, 5.0, 0.0]
BARS = ["Baseline", "2 Weeks", "4 Weeks"]
WANTED = "2 Weeks"
DOT_AREA = (45, 120)  # opened-blob area of one dot at 300 dpi (asterisks open to ≈30)


def _coverage_centre(g, rows, col):
    """Ink-weighted centre (pixel edges) of the rows of one column."""
    w = np.clip(255 - g[rows, col], 0, None).astype(float)
    return float((w * (np.asarray(rows) + 0.5)).sum() / w.sum())


def read(fig):
    import cv2

    img, scale = fig.render(300)
    g = img.astype(int).mean(axis=2)
    dark = g < DARK
    ax = axis_column(dark, 60)
    cal = calibrate_axis(tick_rows(dark, ax), TICKS)
    unc = interval_px(cal, scale)
    fill = fill_mask(img, FILL)
    found = [b for b in bars(fill) if b[0] > ax]
    if len(found) != len(BARS):
        raise ValueError(f"found {len(found)} bars, expected {len(BARS)}")
    c0, c1 = found[BARS.index(WANTED)]

    disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (6, 6))
    opened = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, disc)
    dots = [b for b in blobs(opened) if DOT_AREA[0] <= b["area"] <= DOT_AREA[1] and c0 <= b["x"] <= c1]
    if not dots:
        raise ValueError("no dots found")
    radius = float(np.median([b["box"][3] for b in dots])) / 2

    y_bar, _, _ = bar_top(img, fill, c0, c1)
    pts = []
    for b in sorted(dots, key=lambda d: d["y"]):
        centroid = b["y"] + 0.5  # pixel-index centroid to pixel-edge coordinates
        from_top = b["box"][1] + radius
        y = from_top if b["y"] < y_bar else centroid  # above the bar: the dot on the cap
        lo_px, hi_px = min(y, centroid) - unc, max(y, centroid) + unc
        p = point(cal, y, unc, fig.to_page(b["x"] + 0.5, y, scale))
        p["lo"], p["hi"] = min(cal.value(hi_px), p["value"]), max(cal.value(lo_px), p["value"])
        pts.append(p)

    # upper error-bar cap: the dot above the bar sits on it; read the cap beside the dot
    top = min(dots, key=lambda d: d["y"])
    if top["y"] >= y_bar:
        raise ValueError("expected one dot on the upper cap above the bar")
    xc = int(top["x"])
    bottom = top["box"][1] + top["box"][3]
    rows = list(range(bottom - 4, bottom + 6))
    caps = [_coverage_centre(g, rows, c) for c in (xc - 7, xc + 6)]
    y_cap = float(np.mean(caps))
    cap_unc = unc + abs(caps[0] - caps[1]) / 2
    err = [cal.value(y_cap), *sorted((cal.value(y_cap + cap_unc), cal.value(y_cap - cap_unc)))]

    mean = [cal.value(y_bar), *sorted((cal.value(y_bar + unc), cal.value(y_bar - unc)))]
    return {"groups": {WANTED: {"points": pts, "countable": True, "bar": {"mean": mean, "error": err}}}}
