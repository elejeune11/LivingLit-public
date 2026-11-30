"""Supplementary Fig. 7 (mmc1.docx): ratio of PI-positive nuclei per aggregate, CTL vs I/R injury at three times.

The panel is a PNG embedded in mmc1.docx (word/media/image7.png, 1056 x 610 px, 150 dpi), not a PDF page, so the
script reads the image bytes from the .docx itself; `fig` is used only for the source path. All positions ("at")
are image pixels. The y axis is calibrated on its five tick marks (0, 5, 10, 15, 20 as printed).

I/R groups: red markers. Black error-bar stems, caps and mean lines cut through some markers; the cut is bridged
(black pixels with red on both sides within 3 px), then markers are connected components of the red mask.
A group gives points only if every one of its components is a single marker (area < 1.5 x a lone marker);
otherwise it gives the bar only (countable: false). Markers partly hidden under a line (bounding box shorter
than a whole marker) get extra uncertainty of half the hidden height.
CTL groups: black markers on black mean lines and error bars, never separable: bar only.
Bars: mean line and upper cap located per column (intensity-weighted row of black ink), median over columns.
"""
from __future__ import annotations

import zipfile

import numpy as np
import pymupdf

from livinglit.figures.source import blobs, calibrate

IMAGE = "word/media/image7.png"
UNC_PX = 0.6
MARKER_PX = 8          # a lone marker's bounding box (px)
LONE_AREA = 54         # a lone marker's area in the repaired red mask (px)
CENTRES = {            # x centre of each group's column (px), left to right as printed
    "CTL, Post Ischemia": 225, "I/R Injury, Post Ischemia": 360,
    "CTL, 1h Post Reperfusion": 496, "I/R Injury, 1h Post Reperfusion": 631,
    "CTL, 16h Post Reperfusion": 767, "I/R Injury, 16h Post Reperfusion": 902,
}
MEAN_HALF, CAP_HALF = 44, 21   # half widths of mean lines (90 px) and caps (45 px)


def _image(path):
    pm = pymupdf.Pixmap(zipfile.ZipFile(path).read(IMAGE))
    raw = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n).astype(float)
    if pm.alpha:
        al = raw[:, :, -1:] / 255.0
        raw = raw[:, :, :3] * al + 255 * (1 - al)
    return raw[:, :, :3].round().astype(int)


def _ink(a):
    """Darkness of black/grey ink only (red is not ink here)."""
    return 255 - a.max(axis=2)


def _ticks(a):
    """(row, value) for the y-axis tick marks, from the ink just left of the axis line."""
    dark = a.max(axis=2) < 110
    ax = int(np.argmax(dark[:, :300].sum(0)))
    w = _ink(a)[:, ax - 12:ax - 3].sum(1).astype(float)
    rows = np.where(w > 300)[0]
    clusters = []
    for r in rows:
        if clusters and r - clusters[-1][-1] <= 1:
            clusters[-1].append(r)
        else:
            clusters.append([r])
    centres = []
    for c in clusters:
        rr = np.arange(c[0] - 1, c[-1] + 2)
        centres.append(float((rr * w[rr]).sum() / w[rr].sum()))
    centres = [c for c in centres if c < a.shape[0] * 0.8][:5]  # the five ticks above the x-axis labels
    if len(centres) != 5:
        raise ValueError(f"expected 5 y ticks, found {len(centres)}")
    values = [20, 15, 10, 5, 0]
    return list(zip(sorted(centres), values))


def _line_row(a, cx, half, guess, win=3):
    """Row of a horizontal black line spanning cx-half..cx+half near row `guess`: per-column weighted centre, median."""
    ink = _ink(a).astype(float)
    rows = np.arange(guess - win, guess + win + 1)
    out = []
    for x in range(cx - half, cx + half + 1):
        col = ink[rows, x]
        if col.max() < 150:
            continue
        pk = rows[int(np.argmax(col))]
        rr = np.arange(pk - 1, pk + 2)
        wv = ink[rr, x]
        out.append(float((rr * wv).sum() / wv.sum()))
    return float(np.median(out)), len(out)


def _lines(a, cx):
    """Rows of the mean line and the upper cap in one group's column, found as full-width ink runs."""
    dark = a.max(axis=2) < 110
    def runs(half, minrun):
        found = []
        for r in range(50, 462):
            seg = dark[r, cx - half:cx + half + 1]
            if seg.mean() > 0.95 and seg.size >= minrun:
                found.append(r)
        return found
    mean_rows = runs(MEAN_HALF, 80)
    cap_rows = [r for r in runs(CAP_HALF, 40) if r not in mean_rows and r < min(mean_rows)]
    mean_row, _ = _line_row(a, cx, MEAN_HALF, mean_rows[0])
    cap_row, _ = _line_row(a, cx, CAP_HALF, cap_rows[0])
    return mean_row, cap_row


def _red_markers(a, x0, x1):
    red = (a[:, :, 0] > 150) & (a[:, :, 1] < 105) & (a[:, :, 2] < 105)
    dark = a.max(axis=2) < 110
    fill = red.copy()
    for k in range(1, 4):
        for j in range(1, 4):
            l = np.zeros_like(red); r = np.zeros_like(red)
            l[:, k:] = red[:, :-k]; r[:, :-j] = red[:, j:]
            fill |= dark & l & r
            u = np.zeros_like(red); d = np.zeros_like(red)
            u[k:, :] = red[:-k, :]; d[:-j, :] = red[j:, :]
            fill |= dark & u & d
    sub = np.zeros_like(fill)
    sub[:, x0:x1] = fill[:, x0:x1]
    return [b for b in blobs(sub, min_area=20)]  # fragments under 20 px are bridge artefacts between markers


def _bar(cal, mean_row, cap_row):
    unc = UNC_PX + cal.residual / abs(cal.slope)
    m, e = cal.value(mean_row), cal.value(cap_row)
    return {"mean": [m, *cal.interval(mean_row, unc)], "error": [e, *cal.interval(cap_row, unc)]}


def read(fig):
    a = _image(fig.pdf)
    cal = calibrate(_ticks(a))
    base = UNC_PX + cal.residual / abs(cal.slope)
    groups = {}
    for label, cx in CENTRES.items():
        mean_row, cap_row = _lines(a, cx)
        g = {"points": [], "countable": False, "bar": _bar(cal, mean_row, cap_row)}
        if label.startswith("I/R"):
            ms = _red_markers(a, cx - 60, cx + 60)
            if ms and all(m["area"] < 1.5 * LONE_AREA for m in ms):
                pts = []
                for m in sorted(ms, key=lambda m: m["y"]):
                    hidden = max(0, MARKER_PX - m["box"][3])
                    pts.append(_point(cal, m, base + hidden / 2))
                g["points"], g["countable"] = pts, True
        groups[label] = g
    return {"groups": groups}


def _point(cal, m, unc):
    v = cal.value(m["y"])
    lo, hi = cal.interval(m["y"], unc)
    return {"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": [m["x"], m["y"]]}
