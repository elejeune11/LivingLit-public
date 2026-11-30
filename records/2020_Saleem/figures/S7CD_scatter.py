"""Supplementary Figure 7C and 7D (2020_Saleem): contraction amplitude (% change from baseline) of EHT:ERC 3D
hiPSC-CMs. C: 100 uM doxorubicin over hours (Vehicle, 0.5, 0.7, 1.7, 2.7, 3.7, 17.5 h); D: 1 uM sunitinib over days
(Vehicle, 1 to 8). Only the groups the unit's items compare are read: C vehicle and 17.5 h; D vehicle and days 1, 3-8.

The figure is the raster image embedded in the supplement .docx (word/media/image8.png, 1035 x 795 px, RGBA with a
transparent background; panels A and B in the upper half are unit S7AB). PyMuPDF does not lay out .docx images, so
this script reads the image from the .docx package itself (fig.pdf is the .docx); the entry's page and crop are
nominal. Page positions returned are image positions in points at a nominal 150 ppi.

Axes: the y axes are the two long dark vertical lines in the lower half; y ticks are the dark rows just left of each
axis, labelled 50, 0, -50, -100. Group positions are the x tick marks: the short dark vertical marks just below the
x axis line (7 in C, 9 in D, left to right).

Points: black dots (about 8 px). Means: a red horizontal line per group drawn beneath the dots; the legend does not
say mean or median. The line's row is the mean row of its visible red pixels within 17 px of the group's tick (half
the D tick spacing). A group is countable only if every dark blob in its window is one whole dot (blobs no larger than
a zero-line dot are the dotted zero line and are ignored), no dot touches the red line from above or below, and the
mean row of its dots lies within 1 px of the red line's row. Groups with touching dots return the red line only
(countable false). A red line visible over fewer than 2 rows gets 1 px more row uncertainty.
"""
from __future__ import annotations

import zipfile

import cv2
import numpy as np

from livinglit.figures.source import calibrate, point

IMAGE = "word/media/image8.png"
PPI = 150.0  # nominal; only used to express image positions in points
UNC_PX = 0.6  # raster reading uncertainty in native image pixels
HIDDEN_LINE_PX = 1.0
Y_LABELS = [50, 0, -50, -100]
LOWER = 330  # rows below this hold panels C and D
HALF = 17  # group window half width (px): under half the closest tick spacing (34.5 px in D)
PANELS = {  # panel -> (number of x ticks, {group index: [group labels]})
    "C": (7, {0: ["S7_dox_eht/c_veh"], 6: ["S7_dox_eht/c_17p5"]}),
    "D": (9, {0: [f"S7_sun_d{d}/d_veh" for d in (1, 3, 4, 5, 6, 7, 8)],
              **{d: [f"S7_sun_d{d}/d_{d}"] for d in (1, 3, 4, 5, 6, 7, 8)}}),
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
    """(x0, top, bottom) per y axis in the lower half: columns with a dark run over 150 px, joined within 3 px."""
    cols = []
    for x in range(dark.shape[1]):
        runs = [(a, b) for a, b in _runs(dark[LOWER:, x]) if b - a > 150]
        if runs:
            a, b = max(runs, key=lambda r: r[1] - r[0])
            cols.append((x, a + LOWER, b + LOWER))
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


def _x_axis_row(dark, x0, x1, bottom):
    """The x axis line: the first row below the y axis's lowest point that is dark over most of [x0, x1)."""
    for y in range(bottom, dark.shape[0]):
        if dark[y, x0:x1].mean() > 0.8:
            return y
    raise ValueError("no x axis line")


def _xticks(dark, x0, x1, axis_row):
    """Centres of the short marks hanging below the x axis line (the row 3 px below the line's last dark row)."""
    y = axis_row
    while dark[y, x0:x1].mean() > 0.8:
        y += 1
    return [x0 + (a + b - 1) / 2 for a, b in _runs(dark[y + 2, x0:x1])]


def panels(fig):
    rgb = _image(fig)
    gray = rgb.max(axis=2)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    neutral = (np.abs(r - g) < 25) & (np.abs(g - b) < 25)
    red = (r > 180) & (g < 120) & (b < 120)
    dots = neutral & (gray < 140)
    edge = neutral & (gray < 200)
    dark = gray < 160
    axes = _y_axes(gray < 120)
    if len(axes) != len(PANELS):
        raise ValueError(f"{len(axes)} y axes in the lower half, expected {len(PANELS)}")
    out = {}
    for i, (name, (n_ticks, _)) in enumerate(PANELS.items()):
        x0, top, bottom = axes[i]
        x1 = axes[i + 1][0] - 40 if i + 1 < len(axes) else gray.shape[1]
        ticks = _yticks(gray, x0, top, bottom)
        if len(ticks) != len(Y_LABELS):
            raise ValueError(f"{name}: {len(ticks)} y ticks, expected {len(Y_LABELS)}")
        cal = calibrate(list(zip(ticks, Y_LABELS)))
        axis_row = _x_axis_row(dark, x0 + 25, min(x1, x0 + 300), bottom)
        xt = _xticks(dark, x0 + 3, x1, axis_row)
        if len(xt) != n_ticks:
            raise ValueError(f"{name}: {len(xt)} x ticks, expected {n_ticks}")
        # from below the significance stars and bar (15 px under the top tick) to above the x axis
        y_lo, y_hi = int(top) + 15, axis_row - 4
        out[name] = {"cal": cal, "misfit_px": cal.residual / abs(cal.slope), "xticks": xt, "red": red,
                     "blobs": _components(dots, x0 + 3, x1, y_lo, y_hi), "edge": edge, "y_lo": y_lo, "y_hi": y_hi}
    return out


def _group(p, gi, single):
    cx = p["xticks"][gi]
    left, right = int(round(cx - HALF)), int(round(cx + HALF)) + 1
    cal = p["cal"]
    sub = p["red"][p["y_lo"]:p["y_hi"], left:right]
    ys, xs = np.nonzero(sub)
    if len(ys) == 0:
        raise ValueError(f"no red line near x={cx}")
    rows = ys + p["y_lo"]
    line_y = float(rows.mean())
    top, bot = int(rows.min()), int(rows.max())
    if bot - top > 3:
        raise ValueError(f"red pixels near x={cx} span rows {top}-{bot}; not one line")
    slivers = bot - top + 1 < 2
    u = UNC_PX + p["misfit_px"] + (HIDDEN_LINE_PX if slivers else 0.0)
    span = slice(left + int(xs.min()), left + int(xs.max()) + 1)
    mine = [bl for bl in p["blobs"] if abs(bl["x"] - cx) <= HALF]
    zero_line = [bl for bl in mine if bl["area"] <= 0.3 * single and bl["h"] <= 3]
    markers = [bl for bl in mine if bl not in zero_line]
    whole = [bl for bl in markers if 0.8 * single <= bl["area"] <= 1.25 * single and bl["w"] <= 10 and bl["h"] <= 10]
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
    for name, (_, groups) in PANELS.items():
        for gi, labels in groups.items():
            entry = _group(ps[name], gi, single)[0]
            for label in labels:
                out[label] = entry
    return {"groups": out}
