"""Supplementary Figure 7A and 7B (2020_Saleem): contraction amplitude (% change from baseline) of CO:R-PAT 2D
hiPSC-CMs after 24 h of doxorubicin (A: vehicle, 1, 3, 10, 30, 100 uM) or sunitinib (B: vehicle, 0.1, 0.3, 1, 3,
10 uM). Only the groups the unit's items compare are read: each panel's vehicle (leftmost) and highest concentration
(rightmost, marked 'D 8/8', cell death).

The figure is a raster image embedded in the supplement .docx (word/media/image8.png, 1035 x 795 px, RGBA with a
transparent background; panels C and D in the lower half belong to unit S7CD). PyMuPDF opens the .docx but does not
lay out its images, so this script reads the image from the .docx package itself (fig.pdf is the .docx); the entry's
page and crop are nominal. Page positions returned are image positions in points at a nominal 150 ppi.

Axes: the y axes are the two long dark vertical lines in the upper half; y ticks are the dark rows just left of each
axis, labelled 200, 100, 0, -100. There is no x axis line; groups are found as the clusters of red horizontal mean
lines, left to right (six per panel; pieces within one 40 px span are one line), with the red dashed vertical FTPC line removed (pieces taller than wide).

Points: black dots (about 9 px). Means: a red horizontal line per group, drawn beneath the dots (dots cut it); the
legend does not say mean or median. The line's row is the mean row of its visible red pixels. A group is countable
only if every dark blob within its window is one whole dot (blobs no larger than a zero-line dot are the dotted
zero line and are ignored), no dot touches the red line from above or below, and the mean row of its dots lies within
1 px of the red line's row. The highest-concentration groups are eight dots merged into one row at -100 ('D 8/8'),
so only their red line is returned (countable false); that line is visible only as one-row slivers at its ends, so its
row interval is widened by 1 px.
"""
from __future__ import annotations

import zipfile

import cv2
import numpy as np

from livinglit.figures.source import calibrate, point

IMAGE = "word/media/image8.png"
PPI = 150.0  # nominal; only used to express image positions in points
UNC_PX = 0.6  # raster reading uncertainty in native image pixels
HIDDEN_LINE_PX = 1.0  # extra row uncertainty when the red line is visible only as slivers
Y_LABELS = [200, 100, 0, -100]
N_GROUPS = 6
UPPER = 330  # rows above this hold panels A and B
PANELS = {  # panel (left to right) -> {group index: group label}
    "A": {0: "S7_dox_ca/dox_veh", 5: "S7_dox_ca/dox_100"},
    "B": {0: "S7_sun_ca/sun_veh", 5: "S7_sun_ca/sun_10"},
}


def _r(v):
    """Round to 1e-6 axis units so float noise does not enter the stored readings."""
    return round(float(v), 6) + 0.0


def _runs(m):
    out, i, n = [], 0, len(m)
    while i < n:
        if m[i]:
            j = i
            while j < n and m[j]:
                j += 1
            out.append((i, j))
            i = j
        else:
            i += 1
    return out


def _image(fig):
    with zipfile.ZipFile(fig.pdf) as z:
        a = cv2.imdecode(np.frombuffer(z.read(IMAGE), np.uint8), cv2.IMREAD_UNCHANGED).astype(float)
    alpha = a[..., 3:4] / 255.0
    return a[..., 2::-1] * alpha + 255.0 * (1 - alpha)  # RGB over white


def _components(mask, x_lo, x_hi, y_lo, y_hi):
    m = mask[y_lo:y_hi, x_lo:x_hi].astype(np.uint8)
    n, _, st, c = cv2.connectedComponentsWithStats(m, connectivity=8)
    return [{"x": float(c[i][0]) + x_lo, "y": float(c[i][1]) + y_lo, "area": int(st[i, cv2.CC_STAT_AREA]),
             "w": int(st[i, cv2.CC_STAT_WIDTH]), "h": int(st[i, cv2.CC_STAT_HEIGHT]),
             "left": int(st[i, cv2.CC_STAT_LEFT]) + x_lo, "top": int(st[i, cv2.CC_STAT_TOP]) + y_lo}
            for i in range(1, n)]


def _y_axes(dark):
    """(x0, top, bottom) per y axis in the upper half: columns with a dark run over 150 px, joined within 3 px."""
    cols = []
    for x in range(dark.shape[1]):
        runs = [(a, b) for a, b in _runs(dark[:UPPER, x]) if b - a > 150]
        if runs:
            a, b = max(runs, key=lambda r: r[1] - r[0])
            cols.append((x, a, b))
    axes = []
    for c in cols:
        if axes and c[0] - axes[-1][-1][0] <= 3:
            axes[-1].append(c)
        else:
            axes.append([c])
    return [(min(c[0] for c in ax), min(c[1] for c in ax), max(c[2] for c in ax)) for ax in axes]


def _yticks(gray, x0, top, bottom):
    band = (gray[top - 3:bottom + 3, x0 - 6:x0] < 160).sum(axis=1) >= 2
    return [top - 3 + (a + b - 1) / 2 for a, b in _runs(band)]


def _red_groups(red, x0, x1, y_lo, y_hi):
    """Clusters of horizontal red pieces (the group lines), left to right, as (left, right) column spans."""
    pieces = [c for c in _components(red, x0, x1, y_lo, y_hi) if c["w"] >= c["h"]]
    pieces.sort(key=lambda c: c["left"])
    spans = []
    for c in pieces:
        lo, hi = c["left"], c["left"] + c["w"]
        # pieces of one line are cut apart by the dots drawn over it; a whole line is 35 px wide and groups are
        # 53 px apart, so pieces whose joint span stays within 40 px are one line
        if spans and hi - spans[-1][0] <= 40:
            spans[-1][1] = max(spans[-1][1], hi)
        else:
            spans.append([lo, hi])
    return spans


def panels(fig):
    rgb = _image(fig)
    gray = rgb.max(axis=2)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    neutral = (np.abs(r - g) < 25) & (np.abs(g - b) < 25)
    red = (r > 180) & (g < 120) & (b < 120)
    tall_red = np.zeros_like(red)
    for c in _components(red, 0, red.shape[1], 0, UPPER):
        if c["h"] > c["w"]:
            tall_red[c["top"]:c["top"] + c["h"], c["left"]:c["left"] + c["w"]] = True
    line_red = red & ~tall_red
    dots = neutral & (gray < 140)
    edge = neutral & (gray < 200)
    axes = _y_axes(gray < 120)
    if len(axes) != len(PANELS):
        raise ValueError(f"{len(axes)} y axes in the upper half, expected {len(PANELS)}")
    out = {}
    for i, (name, (x0, top, bottom)) in enumerate(zip(PANELS, axes)):
        x1 = axes[i + 1][0] - 40 if i + 1 < len(axes) else gray.shape[1]
        ticks = _yticks(gray, x0, top, bottom)
        if len(ticks) != len(Y_LABELS):
            raise ValueError(f"{name}: {len(ticks)} y ticks, expected {len(Y_LABELS)}")
        cal = calibrate(list(zip(ticks, Y_LABELS)))
        y_lo, y_hi = int(top) + 12, int(bottom) + 4  # below the significance stars, down to the -100 tick
        spans = _red_groups(line_red, x0 + 3, x1, y_lo, y_hi)
        if len(spans) != N_GROUPS:
            raise ValueError(f"{name}: {len(spans)} red group lines, expected {N_GROUPS}")
        out[name] = {"cal": cal, "misfit_px": cal.residual / abs(cal.slope), "spans": spans, "line_red": line_red,
                     "blobs": _components(dots, x0 + 3, x1, y_lo, y_hi), "edge": edge, "y_lo": y_lo, "y_hi": y_hi}
    return out


def _group(p, gi, single):
    left, right = p["spans"][gi]
    cx = (left + right - 1) / 2
    cal = p["cal"]
    sub = p["line_red"][p["y_lo"]:p["y_hi"], left:right]
    ys, xs = np.nonzero(sub)
    rows = ys + p["y_lo"]
    line_y = float(rows.mean())
    top, bot = int(rows.min()), int(rows.max())
    # visible line thinner than 2 rows: the line is mostly hidden under dots
    slivers = bot - top + 1 < 2
    u = UNC_PX + p["misfit_px"] + (HIDDEN_LINE_PX if slivers else 0.0)
    half = max(14.0, (right - left) / 2 + 2)
    mine = [bl for bl in p["blobs"] if abs(bl["x"] - cx) <= half]
    zero_line = [bl for bl in mine if bl["area"] <= 0.3 * single and bl["h"] <= 3]
    markers = [bl for bl in mine if bl not in zero_line]
    whole = [bl for bl in markers if 0.8 * single <= bl["area"] <= 1.25 * single and bl["w"] <= 11 and bl["h"] <= 11]
    span = slice(left, right)
    hidden = bool(p["edge"][top - 1, span].any() or p["edge"][bot + 1, span].any())
    complete = bool(markers) and abs(float(np.mean([bl["y"] for bl in markers])) - line_y) <= 1.0
    countable = bool(markers) and len(whole) == len(markers) and not hidden and complete and not slivers
    v = cal.value(line_y)
    lo, hi = cal.interval(line_y, u)
    entry = {"points": [], "countable": countable, "bar": {"mean": [_r(v), _r(min(lo, v)), _r(max(hi, v))]}}
    if countable:
        for bl in sorted(markers, key=lambda bl: (bl["y"], bl["x"])):
            pt = point(cal, bl["y"], UNC_PX + p["misfit_px"], (bl["x"] * 72 / PPI, bl["y"] * 72 / PPI))
            entry["points"].append({**pt, "value": _r(pt["value"]), "lo": _r(pt["lo"]), "hi": _r(pt["hi"])})
    return entry, {"markers": len(markers), "whole": len(whole), "hidden": hidden, "complete": complete,
                   "slivers": slivers, "line_y": line_y}


def read(fig):
    ps = panels(fig)
    single = float(np.median([bl["area"] for p in ps.values() for bl in p["blobs"] if bl["area"] > 30]))
    out = {}
    for name, groups in PANELS.items():
        for gi, label in groups.items():
            out[label] = _group(ps[name], gi, single)[0]
    return {"groups": out}
