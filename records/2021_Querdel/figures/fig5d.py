"""Fig. 5D (2021_Querdel): BrdU+ / PCM1+ nuclei (%), bar chart (mean, error bar) with one dot per heart,
in the page's one embedded raster image (~190 dpi native). Tick labels are not text, so the axis is
calibrated from the tick marks on the axis line (printed 25, 20, 15, 10, 5, 0).

Groups read: 2nd, 3rd and 4th week (the groups figures-needed lists; 1st week is given by the text).
Each bar is found from its own fill grey. Dots are blobs of a dark mask opened with a disc (6 px at
300 dpi) smaller than a dot (≈12 px) and wider than any line (outlines, error-bar lines and caps ≤4 px),
so lines running into a dot are removed and the dot is kept; asterisks open to ≈29 px and are excluded
by area. Several dots sit on an error-bar cap, the bar's top outline or the error-bar line (2nd week:
middle and bottom dot; 3rd week: middle dot; 4th week: both dots, which for n=2 lie on the caps by
construction). Each still opens to one dot-sized blob, so all are counted. A dot's value is its
opened-blob centroid; its interval also reaches the centres implied by its top and bottom edges
(edge ± the median dot radius), since line ink left over after opening can enlarge a blob on one side.

The bar mean is the bar's top outline (from its side walls). The error bar's upper end is the cap's
centre row, measured in the two columns 8 px either side of the bar centre, which lie inside the cap
(half-width ≈12 px) and outside any dot centred on the error line (radius ≈6 px); the cap is the
lowest ink run above the bar top in those columns (the significance brackets lie higher).
"""
from __future__ import annotations

import numpy as np

from _util import DARK, axis_column, bar_top, calibrate_axis, fill_mask, interval_px, runs, tick_rows, bars
from livinglit.figures.source import blobs, point

TICKS = [25.0, 20.0, 15.0, 10.0, 5.0, 0.0]
FILLS = {"2nd week": (232, 232, 231), "3rd week": (182, 182, 180), "4th week": (128, 127, 127)}
DOT_AREA = (80, 200)  # opened-blob area of one dot at 300 dpi (asterisks open to ≈29)
CAP_OFFSET = 8  # px from the bar centre to the columns where the cap is read


def _coverage_centre(g, rows, col):
    """Ink-weighted centre (pixel edges) of the rows of one column."""
    w = np.clip(255 - g[rows, col], 0, None).astype(float)
    return float((w * (np.asarray(rows) + 0.5)).sum() / w.sum())


def _cap_centre(g, dark, col, above):
    """Centre of the lowest ink run in one column that lies wholly above row `above`."""
    rs = [r for r in runs(np.where(dark[:above, col])[0]) if r[1] < above]
    if not rs:
        raise ValueError(f"no cap ink in column {col}")
    a, b = rs[-1]
    return _coverage_centre(g, list(range(a - 2, b + 3)), col)


def read(fig):
    import cv2

    img, scale = fig.render(300)
    g = img.astype(int).mean(axis=2)
    dark = g < DARK
    ax = axis_column(dark, 60)
    cal = calibrate_axis(tick_rows(dark, ax), TICKS)
    unc = interval_px(cal, scale)

    disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (6, 6))
    opened = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, disc)
    all_dots = [b for b in blobs(opened) if DOT_AREA[0] <= b["area"] <= DOT_AREA[1]]
    radius = float(np.median([min(b["box"][2], b["box"][3]) for b in all_dots])) / 2

    out = {}
    for label, rgb in FILLS.items():
        fill = fill_mask(img, rgb)
        found = [b for b in bars(fill) if b[0] > ax]
        if len(found) != 1:
            raise ValueError(f"{label}: found {len(found)} bars of its fill, expected 1")
        c0, c1 = (int(c) for c in found[0])
        dots = [b for b in all_dots if c0 <= b["x"] <= c1]
        if not dots:
            raise ValueError(f"{label}: no dots found")

        pts = []
        for b in sorted(dots, key=lambda d: d["y"]):
            y = b["y"] + 0.5  # pixel-index centroid to pixel-edge coordinates
            top, bottom = b["box"][1], b["box"][1] + b["box"][3]
            cands = (y, top + radius, bottom - radius)
            lo_px, hi_px = min(cands) - unc, max(cands) + unc
            p = point(cal, y, unc, fig.to_page(b["x"] + 0.5, y, scale))
            p["lo"], p["hi"] = min(cal.value(hi_px), p["value"]), max(cal.value(lo_px), p["value"])
            pts.append(p)

        y_bar, _, stroke = bar_top(img, fill, c0, c1)
        mean = [cal.value(y_bar), *sorted((cal.value(y_bar + unc), cal.value(y_bar - unc)))]

        xc = (c0 + c1) / 2
        above = int(np.floor(y_bar - stroke)) - 1
        caps = [_cap_centre(g, dark, int(round(xc + s * CAP_OFFSET)), above) for s in (-1, 1)]
        y_cap = float(np.mean(caps))
        cap_unc = unc + abs(caps[0] - caps[1]) / 2
        err = [cal.value(y_cap), *sorted((cal.value(y_cap + cap_unc), cal.value(y_cap - cap_unc)))]

        out[label] = {"points": pts, "countable": True, "bar": {"mean": mean, "error": err}}
    return {"groups": out}
