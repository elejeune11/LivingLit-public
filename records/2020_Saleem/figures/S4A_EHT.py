"""Supplementary Figure 4A (2020_Saleem), EHT: ERC rows only: % change (relative to baseline) in calcium amplitude,
calcium time to peak and calcium decay time, for epinephrine (left column) and verapamil (right column), Vehicle and
0.01-1 uM. Each measure is two stacked panels sharing one x axis: EHT: ERC (blue, upper) and TTM: Pluricyte (orange,
lower); only the blue EHT panels are read here.

The figure is a raster image embedded in the supplement .docx (word/media/image4.png, 1097 x 1246 px, 150 ppi, RGBA
with a transparent background). PyMuPDF opens the .docx but does not lay out its images, so this script reads the
image from the .docx package itself (fig.pdf is the .docx); the entry's page and crop are nominal (the legend's page in
PyMuPDF's layout). Page positions returned are image positions in points (px * 72 / 150), not page positions.

Axis: each panel's y ticks are 2-3 px dark rows just left of its y axis, matched top to bottom to the printed labels.
Group centres are the six x tick marks below the shared x axis of the lower (TTM) panel (Vehicle, 0.01 ... 1 uM).
Points: blue dots (about 5 px); an opening with a 4 px disc removes the thinner blue line joining the groups; blue
asterisks lose their thin arms in the opening (one touching a dot can enlarge that dot's blob). Blobs within 8 px of a
group's x tick belong to it. A group is countable only if every blob in it is the size of one dot (median blob, 4 x 4
px); otherwise only its line vertex is returned (bar mean; the legend does not say mean or median).
Line vertex: each line segment between neighbouring groups is traced as the longest chain of thin blue runs (columns
6 px or more from either group centre), fitted straight and evaluated at the group centre; the left and right
segments' values are averaged where both exist, and their half difference plus the fit residual widen the interval.
"""
from __future__ import annotations

import zipfile

import cv2
import numpy as np

from livinglit.figures.source import calibrate

IMAGE = "word/media/image4.png"
PPI = 150.0
UNC_PX = 0.6  # raster reading uncertainty, in native image pixels (coarser than 0.6 px at 300 dpi)
MEASURES = ["tra", "tim", "dec"]  # panel rows, top to bottom
SIDES = ["Epi", "Ver"]  # panel columns, left to right
# printed y tick labels of each EHT panel, top to bottom
Y_LABELS = {("Epi", "tra"): [200, 150, 100, 50, 0, -50], ("Epi", "tim"): [0, -10, -20], ("Epi", "dec"): [10, 0, -10],
            ("Ver", "tra"): [25, 0, -25, -50], ("Ver", "tim"): [5, 0, -5, -10],
            ("Ver", "dec"): [10, 0, -10, -20, -30]}
X_GROUPS = ["veh", "0p01", "0p03", "0p1", "0p3", "1"]  # x tick order, left to right
# item -> (column, measure, groups read); groups are <drug>_<x group>
ITEMS = {
    "S4A_EHT_Epi_tra_0p1": ("Epi", "tra", ["0p1", "veh"]),
    "S4A_EHT_Epi_tra_1": ("Epi", "tra", ["1", "veh"]),
    "S4A_EHT_Epi_tim_0p01": ("Epi", "tim", ["0p01", "veh"]),
    "S4A_EHT_Epi_tim_0p1": ("Epi", "tim", ["0p1", "veh"]),
    "S4A_EHT_Epi_tim_1": ("Epi", "tim", ["1", "veh"]),
    "S4A_EHT_Epi_dec_1": ("Epi", "dec", ["1", "veh"]),
    "S4A_EHT_Ver_tra_0p01": ("Ver", "tra", ["0p01", "veh"]),
    "S4A_EHT_Ver_tra_0p03": ("Ver", "tra", ["0p03", "veh"]),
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


def _long_runs(dark, min_len=100):
    """(x, top, bottom) of vertical dark runs longer than min_len px."""
    found = []
    for x in range(dark.shape[1]):
        for a, b in _runs(dark[:, x]):
            if b - a > min_len:
                found.append((x, a, b))
    return found


def _layout(dark):
    """Per image half: the y axis runs (long dark lines within 8 px of the leftmost one), grouped by top into panels
    (x0 = leftmost column of the panel's axis, top, bottom), top to bottom; and the frame line right of the plots
    (the leftmost long line more than 100 px right of the axes)."""
    W = dark.shape[1]
    runs = _long_runs(dark)
    out = []
    for lo, hi in [(0, W // 2), (W // 2, W)]:
        xmin = min(x for x, _, _ in runs if lo <= x < hi)
        right = min(x for x, _, _ in runs if xmin + 100 < x < hi)
        groups = []
        for x, a, b in sorted((r for r in runs if xmin <= r[0] < xmin + 8), key=lambda r: r[1]):
            for gp in groups:
                if abs(gp[1] - a) < 10:
                    gp[0], gp[1], gp[2] = min(gp[0], x), min(gp[1], a), max(gp[2], b)
                    break
            else:
                groups.append([x, a, b])
        out.append((right, [tuple(gp) for gp in sorted(groups, key=lambda gp: gp[1])]))
    return out


def _yticks(gray, x0, top, bottom, n):
    band = (gray[top - 6:bottom + 6, x0 - 5:x0] < 160).sum(axis=1) >= 2
    ticks = [top - 6 + (a + b - 1) / 2 for a, b in _runs(band)]
    if len(ticks) != n:
        raise ValueError(f"panel x={x0}, y={top}: {len(ticks)} y ticks, expected {n}")
    return ticks


def _xticks(gray, x0, right, axis_bottom):
    """Tick marks under the lower panel's x axis: the axis rows are the dark rows from axis_bottom-3 down."""
    rows = [y for y in range(axis_bottom - 4, axis_bottom + 4) if (gray[y, x0 + 5:right - 5] < 160).mean() > 0.8]
    yb = max(rows)
    cols = (gray[yb + 1:yb + 4, x0 + 5:right - 5] < 160).sum(axis=0) >= 2
    centres = [x0 + 5 + (a + b - 1) / 2 for a, b in _runs(cols)]
    if len(centres) != len(X_GROUPS):
        raise ValueError(f"x axis x={x0}: {len(centres)} x ticks, expected {len(X_GROUPS)}")
    return centres


def _blobs(blue, x0, right, top, bottom):
    y_lo, y_hi, x_lo, x_hi = top - 2, bottom - 1, x0 + 3, right - 3
    m = blue[y_lo:y_hi, x_lo:x_hi].astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (4, 4)))
    n, lab, stats, cents = cv2.connectedComponentsWithStats(m, connectivity=8)
    return [(float(cents[i][0]) + x_lo, float(cents[i][1]) + y_lo, int(stats[i, cv2.CC_STAT_AREA]),
             int(stats[i, cv2.CC_STAT_WIDTH]), int(stats[i, cv2.CC_STAT_HEIGHT])) for i in range(1, n)
            if stats[i, cv2.CC_STAT_AREA] >= 8]


def panels(fig):
    rgb = _image(fig)
    gray = rgb.max(axis=2)
    dark = gray < 120
    r, b = rgb[..., 0], rgb[..., 2]
    blue = (b - r > 40) & (gray < 250)
    out = {}
    for side, (right, pans) in zip(SIDES, _layout(dark)):
        if len(pans) != 6:
            raise ValueError(f"{side}: {len(pans)} panels, expected 6")
        for k, meas in enumerate(MEASURES):
            (x0, top, bottom), (_, _, low_bottom) = pans[2 * k], pans[2 * k + 1]
            labels = Y_LABELS[(side, meas)]
            ticks = _yticks(gray, x0, top, bottom, len(labels))
            cal = calibrate(list(zip(ticks, labels)))
            centres = _xticks(gray, x0, right, low_bottom)
            out[(side, meas)] = {"cal": cal, "misfit_px": cal.residual / abs(cal.slope), "centres": centres,
                                 "blobs": _blobs(blue, x0, right, top, bottom), "box": (x0, right, top, bottom)}
    return out, blue


def _segment(blue, xa, xb, top, bottom):
    """The blue line between two group centres xa < xb: thin (<= 4 px) blue runs in every column from xa+6 to xb-6,
    chained column to column (centre within 2 px, gaps up to 3 columns); the longest chain is the line (asterisks and
    dots span only a few columns). Returns (slope, intercept, max residual px) of a straight fit, or None."""
    chains = []
    for x in range(int(np.ceil(xa + 6)), int(np.floor(xb - 6)) + 1):
        for a, bb in _runs(blue[top:bottom, x]):
            if bb - a > 4:
                continue
            y = top + (a + bb - 1) / 2
            best = min((ch for ch in chains if x - ch[-1][0] <= 4 and abs(ch[-1][1] - y) <= 2),
                       key=lambda ch: abs(ch[-1][1] - y), default=None)
            if best is not None and best[-1][0] < x:
                best.append((x, y))
            else:
                chains.append([(x, y)])
    if not chains:
        return None
    ch = max(chains, key=len)
    if len(ch) < 0.6 * (xb - xa - 12):
        return None
    xs, ys = np.array(ch).T
    k, c = np.polyfit(xs, ys, 1)
    return float(k), float(c), float(np.abs(ys - (k * xs + c)).max())


def _line_y(blue, cs, gi, top, bottom, side):
    """The line's row at group centre cs[gi], from the segment on one side (-1 left, +1 right)."""
    j = gi + side
    if not 0 <= j < len(cs):
        return None
    seg = _segment(blue, min(cs[gi], cs[j]), max(cs[gi], cs[j]), top, bottom)
    if seg is None:
        return None
    k, c, res = seg
    return k * cs[gi] + c, res


def _group(p, blue, gi, single, diam):
    cs = p["centres"]
    cx = cs[gi]
    half = min(abs(cs[j] - cx) for j in range(len(cs)) if j != gi) / 2
    x0, right, top, bottom = p["box"]
    cal, u = p["cal"], UNC_PX + p["misfit_px"]
    mine = [b for b in p["blobs"] if abs(b[0] - cx) <= min(half, 8)]
    # strict: a 4 x 5 px blob may be two nearly coincident dots, so anything taller or wider than one dot is merged
    merged = [b for b in mine if b[2] > 1.2 * single or max(b[3], b[4]) > diam]
    ends = [e for e in (_line_y(blue, cs, gi, top, bottom, -1), _line_y(blue, cs, gi, top, bottom, +1))
            if e is not None]
    entry = {"points": [], "countable": not merged}
    if ends:
        ym = float(np.mean([e[0] for e in ends]))
        spread = (max(e[0] for e in ends) - min(e[0] for e in ends)) / 2 + max(e[1] for e in ends)
        v = cal.value(ym)
        lo, hi = cal.interval(ym, u + spread)
        entry["bar"] = {"mean": [_r(v), _r(min(lo, v)), _r(max(hi, v))]}
    if not merged:
        for bx, by, *_ in sorted(mine, key=lambda b: (b[1], b[0])):
            v = cal.value(by)
            lo, hi = cal.interval(by, u)
            entry["points"].append({"value": _r(v), "lo": _r(min(lo, v)), "hi": _r(max(hi, v)),
                                    "at": [bx * 72 / PPI, by * 72 / PPI]})
    return entry


def _dot_size(ps):
    allb = [b for p in ps.values() for b in p["blobs"]]
    return float(np.median([b[2] for b in allb])), float(np.median([max(b[3], b[4]) for b in allb]))


def read(fig):
    ps, blue = panels(fig)
    single, diam = _dot_size(ps)
    out = {}
    for item, (side, meas, groups) in ITEMS.items():
        p = ps[(side, meas)]
        for g in groups:
            out[f"{item}/{side}_{g}"] = _group(p, blue, X_GROUPS.index(g), single, diam)
    return {"groups": out}
