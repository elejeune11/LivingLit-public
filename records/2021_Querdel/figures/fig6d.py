"""Fig. 6D (2021_Querdel): YAP+ CM nuclei (axis 0-60; Results text gives these means in %), bar chart
(mean±SEM) with one dot per EHT patch or heart, in the page's one embedded raster image (~200 dpi
native). Tick labels are not text, so the axis is calibrated from the tick marks on the axis line
(printed 60, 40, 20, 0).

All four groups are read (EHT, 1 week, 2 weeks, 4 weeks; figures-needed lists all of them). Dots are
blobs of a dark mask opened with a disc (6 px at 300 dpi) smaller than a dot (≈12 px) and wider than
any line (outlines, error-bar lines and caps ≤3 px), so lines running into a dot are removed and the
dot kept; asterisk and bracket remnants open to ≤40 px area and are excluded by area. The opening
leaves 3, 4, 3 and 5 dot-sized blobs (printed N=3-5). Several dots touch lines: EHT's three dots sit
on the bar's top outline and the left one also on the x axis; 1 week's dots sit on the error-bar line;
in 2 weeks the right dot sits on the bar's top corner and the middle one on the lower cap; in 4 weeks
the two lower dots sit on the bar's top corners. Each dot is assigned to the nearest bar centre
(bars found from the shared fill grey). A dot's value is its opened-blob centroid; its interval also
reaches the centres implied by its top and bottom edges (edge ± the median dot radius), since line
ink left over after opening can enlarge a blob on one side.

Bar mean (1, 2, 4 weeks only): the bar's top outline from its side walls. The EHT bar (≈2 units, a
few pixels tall) has its top and caps covered by the dots, so no bar is read for it. The error bar's
upper end is the cap's centre row in the two columns 8 px either side of the bar centre (cap
half-width ≈11 px); the cap is the lowest ink run above the bar top there (brackets lie higher).
"""
from __future__ import annotations

import numpy as np

from _util import DARK, axis_column, bar_top, bars, calibrate_axis, fill_mask, interval_px, runs, tick_rows
from livinglit.figures.source import blobs, point

TICKS = [60.0, 40.0, 20.0, 0.0]
FILL = (230, 230, 229)
LABELS = ["EHT", "1 week", "2 weeks", "4 weeks"]
NO_BAR = {"EHT"}
DOT_AREA = (80, 200)  # opened-blob area of one dot at 300 dpi (remnants open to ≤40)
MAX_DX = 25  # px: a dot lies within this of its bar's centre (bars are ≈71 px apart)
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

    fill = fill_mask(img, FILL)
    found = [(int(a), int(b)) for a, b in bars(fill, min_rows=2) if a > ax]
    if len(found) != len(LABELS):
        raise ValueError(f"found {len(found)} bars, expected {len(LABELS)}")
    centres = [(a + b) / 2 for a, b in found]

    disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (6, 6))
    opened = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, disc)
    all_dots = [b for b in blobs(opened) if DOT_AREA[0] <= b["area"] <= DOT_AREA[1]]
    radius = float(np.median([min(b["box"][2], b["box"][3]) for b in all_dots])) / 2

    by_bar = {i: [] for i in range(len(LABELS))}
    for b in all_dots:
        i = int(np.argmin([abs(b["x"] - c) for c in centres]))
        if abs(b["x"] - centres[i]) > MAX_DX:
            raise ValueError(f"dot at x={b['x']:.0f} is not beside any bar")
        by_bar[i].append(b)

    out = {}
    for i, label in enumerate(LABELS):
        dots = by_bar[i]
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
        group = {"points": pts, "countable": True}

        if label not in NO_BAR:
            c0, c1 = found[i]
            y_bar, _, stroke = bar_top(img, fill, c0, c1)
            mean = [cal.value(y_bar), *sorted((cal.value(y_bar + unc), cal.value(y_bar - unc)))]
            xc = centres[i]
            above = int(np.floor(y_bar - stroke)) - 1
            caps = [_cap_centre(g, dark, int(round(xc + s * CAP_OFFSET)), above) for s in (-1, 1)]
            y_cap = float(np.mean(caps))
            cap_unc = unc + abs(caps[0] - caps[1]) / 2
            err = [cal.value(y_cap), *sorted((cal.value(y_cap + cap_unc), cal.value(y_cap - cap_unc)))]
            group["bar"] = {"mean": mean, "error": err}
        out[label] = group
    return {"groups": out}
