"""Supplementary Figure 6 (2020_Saleem): EHTs pre-treated with 300 nM ivabradine and paced at 0.5-2.5 Hz; % change from
baseline in contraction amplitude (CA), contraction time (CT) and relaxation time (RT) per pacing frequency. The fourth
(leftmost) panel, beat frequency in bpm, carries no item and is not read.

The figure is a raster image embedded in the supplement .docx (word/media/image7.png, 1567 x 460 px, 150 ppi, RGBA with
a transparent background). PyMuPDF opens the .docx but does not lay out its images, so this script reads the image from
the .docx package itself (fig.pdf is the .docx); the entry's page and crop are nominal. Page positions returned are
image positions in points (px * 72 / 150).

Axes: the y axes are the long dark vertical lines starting at the top tick row; the leftmost belongs to the frequency
panel and is skipped. Y ticks are the dark rows just left of each axis. Only the CA panel prints tick labels
(250 ... -50, '% change from baseline'); the CT and RT panels carry seven unlabelled ticks at nearly the same rows and
are read with the same labels. Evidence for this: in every panel the 0.5 Hz group (the baseline frequency, 0 by
construction) lies on the sixth tick from the top, which is 0 on the CA scale. The tick step of the CT and RT panels is
still an assumption (see the figures.yaml note). Group centres are the eight tick marks below each panel's x axis.

Points: grey dots (5 x 5 px). Means: a red horizontal line per group (24 px wide), drawn over the dots; the legend
does not say mean or median (the text's 147% CA increase at 1.5 Hz matches the 1.5 Hz red line). No error bars.
A group is countable only if every grey blob within 14 px of its centre is one whole dot (no merged pair of touching
dots, no fragment of a dot cut by the red line) and no grey edge pixels touch the red line from above or below (a dot
hidden under it), and the mean of its dots' rows lies within 1 px of the red line's row (completeness: at 1.75 and
2 Hz the six dots reproduce the line to 0.3 px; at 1.5 Hz the five visible dots fall 10 px short of it, so a dot is
off scale or coincident). Otherwise only the red line is returned.
"""
from __future__ import annotations

import zipfile

import cv2
import numpy as np

from livinglit.figures.source import calibrate, point

IMAGE = "word/media/image7.png"
PPI = 150.0
UNC_PX = 0.6  # raster reading uncertainty, in native image pixels (coarser than 0.6 px at 300 dpi)
PANELS = ["coa", "cot", "ret"]  # the three panels right of the frequency panel, left to right
Y_LABELS = [250, 200, 150, 100, 50, 0, -50]  # printed on the CA panel only; CT and RT ticks are read with the same
X_GROUPS = ["0p5", "0p75", "1", "1p25", "1p5", "1p75", "2", "2p5"]  # x tick order, left to right (Hz)
ITEMS = {  # item -> (panel, groups read)
    "S6_coa_1": ("coa", ["1", "0p5"]),
    "S6_coa_1p25": ("coa", ["1p25", "0p5"]),
    "S6_coa_1p5": ("coa", ["1p5", "0p5"]),
    "S6_coa_1p75": ("coa", ["1p75", "0p5"]),
    "S6_coa_2": ("coa", ["2", "0p5"]),
    "S6_cot_0p75": ("cot", ["0p75", "0p5"]),
    "S6_cot_1": ("cot", ["1", "0p5"]),
    "S6_cot_1p25": ("cot", ["1p25", "0p5"]),
    "S6_cot_1p5": ("cot", ["1p5", "0p5"]),
    "S6_cot_1p75": ("cot", ["1p75", "0p5"]),
    "S6_cot_2": ("cot", ["2", "0p5"]),
    "S6_cot_2p5": ("cot", ["2p5", "0p5"]),
    "S6_ret_1p75": ("ret", ["1p75", "0p5"]),
    "S6_ret_2p5": ("ret", ["2p5", "0p5"]),
}


def _r(v):
    """Round to 1e-6 axis units so float noise near zero does not enter the stored readings."""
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


def _y_axes(dark):
    """(x0, top, bottom of the tick column) per y axis: columns whose longest dark run exceeds 150 px, joined within
    3 px; the axis's top is the run's top."""
    cols = []
    for x in range(dark.shape[1]):
        runs = [(a, b) for a, b in _runs(dark[:, x]) if b - a > 150]
        if runs:
            cols.append((x, *max(runs, key=lambda r: r[1] - r[0])))
    axes = []
    for x, a, b in cols:
        if axes and x - axes[-1][-1][0] <= 3 and abs(a - axes[-1][-1][1]) <= 3:
            axes[-1].append((x, a, b))
        else:
            axes.append([(x, a, b)])
    return [(min(c[0] for c in ax), min(c[1] for c in ax)) for ax in axes]


def _yticks(gray, x0, top):
    band = (gray[top - 3:top + 220, x0 - 6:x0] < 160).sum(axis=1) >= 2
    return [top - 3 + (a + b - 1) / 2 for a, b in _runs(band)]


def _x_axis(gray, x0):
    """The panel's x axis: the lowest dark row (>80% dark over 300 px right of x0) between 290 and 330 px, and the
    tick mark centres just below it."""
    rows = [y for y in range(280, 330) if (gray[y, x0 + 5:x0 + 305] < 120).mean() > 0.8]
    if not rows:
        raise ValueError(f"panel x={x0}: no x axis")
    yb = max(rows)
    # the x axis is offset from the y axis: take the longest dark run of its row starting right of x0
    a, b = max(_runs(gray[yb, x0 + 3:x0 + 330] < 120), key=lambda r: r[1] - r[0])  # panels are ~337 px apart
    left, right = x0 + 3 + a, x0 + 3 + b
    cols = (gray[yb + 1:yb + 5, left:right] < 160).sum(axis=0) >= 2
    return [left + (a + b - 1) / 2 for a, b in _runs(cols)], right


def _components(mask, x_lo, x_hi, y_lo, y_hi):
    m = mask[y_lo:y_hi, x_lo:x_hi].astype(np.uint8)
    n, _, st, c = cv2.connectedComponentsWithStats(m, connectivity=8)
    return [{"x": float(c[i][0]) + x_lo, "y": float(c[i][1]) + y_lo, "area": int(st[i, cv2.CC_STAT_AREA]),
             "w": int(st[i, cv2.CC_STAT_WIDTH]), "h": int(st[i, cv2.CC_STAT_HEIGHT]),
             "left": int(st[i, cv2.CC_STAT_LEFT]) + x_lo, "top": int(st[i, cv2.CC_STAT_TOP]) + y_lo}
            for i in range(1, n)]


def panels(fig):
    rgb = _image(fig)
    gray = rgb.max(axis=2)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    neutral = (np.abs(r - g) < 25) & (np.abs(g - b) < 25)
    red = (r > 180) & (g < 120) & (b < 120)
    dots = neutral & (gray < 180)
    edge = neutral & (gray < 235)
    axes = _y_axes(gray < 120)
    if len(axes) != 4:
        raise ValueError(f"{len(axes)} y axes, expected 4")
    out = {}
    for name, (x0, top) in zip(PANELS, axes[1:]):
        ticks = _yticks(gray, x0, top)
        if len(ticks) != len(Y_LABELS):
            raise ValueError(f"{name}: {len(ticks)} y ticks, expected {len(Y_LABELS)}")
        cal = calibrate(list(zip(ticks, Y_LABELS)))
        centres, right = _x_axis(gray, x0)
        if len(centres) != len(X_GROUPS):
            raise ValueError(f"{name}: {len(centres)} x ticks, expected {len(X_GROUPS)}")
        y_lo, y_hi = int(top) + 3, int(ticks[-1]) + 12  # below the significance bars, above the x axis
        lines = [c for c in _components(red, x0 + 3, right, y_lo, y_hi) if c["w"] >= 15]
        blobs = [c for c in _components(dots, x0 + 3, right, y_lo, y_hi) if c["w"] < 15]
        out[name] = {"cal": cal, "misfit_px": cal.residual / abs(cal.slope), "centres": centres, "lines": lines,
                     "blobs": blobs, "edge": edge}
    return out


def _group(p, gi, single):
    cx = p["centres"][gi]
    cal, u = p["cal"], UNC_PX + p["misfit_px"]
    line = [c for c in p["lines"] if abs(c["x"] - cx) <= 6]
    if len(line) != 1:
        raise ValueError(f"group {X_GROUPS[gi]}: {len(line)} red lines")
    ln = line[0]
    mine = [bl for bl in p["blobs"] if abs(bl["x"] - cx) <= 14]
    whole = [bl for bl in mine if 0.8 * single <= bl["area"] <= 1.3 * single and bl["w"] <= 6 and bl["h"] <= 6]
    xs = slice(ln["left"], ln["left"] + ln["w"])
    hidden = bool(p["edge"][ln["top"] - 1, xs].any() or p["edge"][ln["top"] + ln["h"], xs].any())
    # completeness: the dots seen must reproduce the red (mean) line within 1 px; otherwise some dot is off scale,
    # coincident with another or hidden, and the group is not countable
    complete = bool(mine) and abs(float(np.mean([bl["y"] for bl in mine])) - ln["y"]) <= 1.0
    countable = len(whole) == len(mine) and not hidden and complete
    v = cal.value(ln["y"])
    lo, hi = cal.interval(ln["y"], u)
    entry = {"points": [], "countable": countable, "bar": {"mean": [_r(v), _r(min(lo, v)), _r(max(hi, v))]}}
    if countable:
        for bl in sorted(mine, key=lambda bl: (bl["y"], bl["x"])):
            pt = point(cal, bl["y"], u, (bl["x"] * 72 / PPI, bl["y"] * 72 / PPI))
            entry["points"].append({**pt, "value": _r(pt["value"]), "lo": _r(pt["lo"]), "hi": _r(pt["hi"])})
    return entry


def read(fig):
    ps = panels(fig)
    single = float(np.median([bl["area"] for p in ps.values() for bl in p["blobs"]]))
    out = {}
    for item, (panel, groups) in ITEMS.items():
        for g in groups:
            out[f"{item}/s6_{g}"] = _group(ps[panel], X_GROUPS.index(g), single)
    return {"groups": out}
