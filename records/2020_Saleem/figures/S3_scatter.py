"""Supplementary Figure 3 (2020_Saleem): training sets; % change in contraction amplitude (row 1), contraction time
(row 2) and relaxation time (row 3) for digoxin (2D TTM, 2D CellOPTIQ), isoprenaline (3D EHT) and nifedipine (2D TTM,
2D CellOPTIQ, 3D EHT): 3 rows x 6 columns of scatter panels, Vehicle then drug in each. Row 4 (average traces) is not read.

The figure is a raster image embedded in the supplement .docx (word/media/image3.tif, 1945 x 1207 px, 150 ppi, RGBA
with a transparent background). PyMuPDF opens the .docx but does not lay out its images, so this script reads the
image from the .docx package itself (fig.pdf is the .docx); the entry's page and crop are nominal (the legend's page in
PyMuPDF's layout). Page positions returned are image positions in points (px * 72 / 150), not page positions.

Axis: each panel's y ticks are 2-px dark rows just left of its y axis; matched top to bottom to the printed labels of
that column. Group centres are the two x tick marks below the x axis (Vehicle left, drug right).
Points: black dots; red pixels lying between black pixels (the red line drawn across a dot) are filled back into the
dot; an opening with a 5 px disc removes the 1-2 px dotted zero line and the thin red line. A group is countable only if
every blob in it is the size of one dot; otherwise only its red line is returned (bar mean; the legend does not say
mean or median).
"""
from __future__ import annotations

import zipfile

import cv2
import numpy as np

from livinglit.figures.source import calibrate

IMAGE = "word/media/image3.tif"
PPI = 150.0
UNC_PX = 0.6  # raster reading uncertainty, in native image pixels (coarser than 0.6 px at 300 dpi)
# printed y tick labels per column, top to bottom (the same in every row of a column)
Y_LABELS = {0: [200, 100, 0, -100], 1: [200, 100, 0, -100], 2: [50, 0, -50],
            3: [100, 50, 0, -50, -100], 4: [200, 100, 0, -100], 5: [50, 0, -50]}
ROWS = ["coa", "cot", "ret"]
# item -> (column, row measure, drug group, vehicle group)
ITEMS = {
    "S3_ttm_dig_ret": (0, "ret", "s3_ttm_dig", "s3_ttm_dig_veh"),
    "S3_co_dig_coa": (1, "coa", "s3_co_dig", "s3_co_dig_veh"),
    "S3_eht_iso_cot": (2, "cot", "s3_eht_iso", "s3_eht_iso_veh"),
    "S3_eht_iso_ret": (2, "ret", "s3_eht_iso", "s3_eht_iso_veh"),
    "S3_co_nif_coa": (4, "coa", "s3_co_nif", "s3_co_nif_veh"),
    "S3_co_nif_ret": (4, "ret", "s3_co_nif", "s3_co_nif_veh"),
    "S3_eht_nif_coa": (5, "coa", "s3_eht_nif", "s3_eht_nif_veh"),
    "S3_eht_nif_ret": (5, "ret", "s3_eht_nif", "s3_eht_nif_veh"),
}


def _r(v):
    """Round to 1e-6 axis units so float noise near zero (e.g. 1e-13) does not enter the stored readings."""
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


def _axes(dark):
    """(x0, top, bottom) of each y axis: vertical dark runs longer than 150 px, adjacent columns merged."""
    found = []
    for x in range(dark.shape[1]):
        for a, b in _runs(dark[:, x]):
            if b - a > 150:
                found.append((x, a, b))
    axes = []
    for x, a, b in found:
        for p in axes:
            if abs(p[3] - x) <= 2 and abs(p[1] - a) < 10:
                p[3] = x
                break
        else:
            axes.append([x, a, b, x])
    return [(p[0], p[1], p[2]) for p in axes]


def _panel(rgb, dark, red, x0, top, bottom, labels, right):
    gray = rgb.max(axis=2)
    band = (gray[top - 6:bottom + 6, x0 - 5:x0] < 160).sum(axis=1) >= 4
    ticks = [top - 6 + (a + b - 1) / 2 for a, b in _runs(band)]
    if len(ticks) != len(labels):
        raise ValueError(f"panel x={x0}, y={top}: {len(ticks)} y ticks, expected {len(labels)}")
    cal = calibrate(list(zip(ticks, labels)))
    misfit_px = cal.residual / abs(cal.slope)
    # x axis: rows below the y axis bottom where the dark run spans most of the panel
    rows = [y for y in range(bottom - 5, bottom + 40) if dark[y, x0 + 20:right].mean() > 0.8]
    if not rows:
        raise ValueError(f"panel x={x0}, y={top}: no x axis")
    xa_top, xa_bot = min(rows), max(rows)
    cols = dark[xa_bot + 1:xa_bot + 4, x0 + 5:right].sum(axis=0) >= 2
    centres = [x0 + 5 + (a + b - 1) / 2 for a, b in _runs(cols)]
    if len(centres) != 2:
        raise ValueError(f"panel x={x0}, y={top}: {len(centres)} x ticks, expected 2")
    half = (centres[1] - centres[0]) / 2
    # dot mask in the plot area
    y_lo, y_hi, x_lo, x_hi = top - 15, xa_top - 1, x0 + 3, right
    blk = dark[y_lo:y_hi, x_lo:x_hi]
    rd = red[y_lo:y_hi, x_lo:x_hi]
    k = 6
    pad = np.pad(blk, k)
    H, W = blk.shape
    above = np.zeros_like(blk); below = np.zeros_like(blk); left = np.zeros_like(blk); rgt = np.zeros_like(blk)
    for s in range(1, k + 1):
        above |= pad[k - s:k - s + H, k:k + W]
        below |= pad[k + s:k + s + H, k:k + W]
        left |= pad[k:k + H, k - s:k - s + W]
        rgt |= pad[k:k + H, k + s:k + s + W]
    m = (blk | (rd & ((above & below) | (left & rgt)))).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    n, lab, stats, cents = cv2.connectedComponentsWithStats(m, connectivity=8)
    found = [(float(cents[i][0]), float(cents[i][1]), int(stats[i, cv2.CC_STAT_AREA]),
              int(stats[i, cv2.CC_STAT_WIDTH]), int(stats[i, cv2.CC_STAT_HEIGHT])) for i in range(1, n)
             if stats[i, cv2.CC_STAT_AREA] >= 20]
    return {"cal": cal, "misfit_px": misfit_px, "centres": centres, "half": half, "blobs": found,
            "origin": (x_lo, y_lo), "y_range": (y_lo, y_hi)}


def _group(p, red, dark, gi, single, diam):
    cx, half = p["centres"][gi], p["half"]
    x_lo, y_lo = p["origin"]
    mine = [b for b in p["blobs"] if abs(b[0] + x_lo - cx) <= half]
    merged = [b for b in mine if b[2] > 1.45 * single or max(b[3], b[4]) > 1.35 * diam]
    cal, u = p["cal"], UNC_PX + p["misfit_px"]
    # red line: rows where red or dot pixels cover the whole central 50 px of the group (asterisks do not) and
    # at least 8 are red; the row with most red pixels and adjacent qualifying rows
    xs0, xs1 = int(round(cx)) - 25, int(round(cx)) + 25
    ya, yb = p["y_range"]
    counts = red[ya:yb, xs0:xs1].sum(axis=1)
    cover = (red | dark)[ya:yb, xs0:xs1].mean(axis=1)
    ok = (cover >= 0.9) & (counts >= 8)
    mean = None
    if ok.any():
        r0 = int(np.argmax(np.where(ok, counts, -1)))
        rr = [r for r in range(max(r0 - 3, 0), min(r0 + 4, len(counts))) if ok[r]]
        w = counts[rr].astype(float)
        ym = ya + float((np.array(rr) * w).sum() / w.sum())
        uu = u + (max(rr) - min(rr)) / 2
        v = cal.value(ym)
        lo, hi = cal.interval(ym, uu)
        mean = [_r(v), _r(min(lo, v)), _r(max(hi, v))]
    pts = []
    if not merged:
        for bx, by, *_ in sorted(mine, key=lambda b: (b[1], b[0])):
            px, py = bx + x_lo, by + y_lo
            v = cal.value(py)
            lo, hi = cal.interval(py, u)
            pts.append({"value": _r(v), "lo": _r(min(lo, v)), "hi": _r(max(hi, v)),
                        "at": [px * 72 / PPI, py * 72 / PPI]})
    entry = {"points": pts, "countable": not merged}
    if mean is not None:
        entry["bar"] = {"mean": mean}
    return entry


def panels(fig):
    rgb = _image(fig)
    gray = rgb.max(axis=2)
    dark = gray < 120
    r, g, b = (rgb[..., i] for i in range(3))
    red = (r > 150) & (g < 120) & (b < 120)
    axes = _axes(dark)
    if len(axes) != 18:
        raise ValueError(f"{len(axes)} panels found, expected 18")
    xs = sorted({x for x, _, _ in axes})
    colx = []
    for x in xs:
        if not colx or x - colx[-1] > 50:
            colx.append(x)
    tops = sorted({t for _, t, _ in axes})
    rowt = []
    for t in tops:
        if not rowt or t - rowt[-1] > 50:
            rowt.append(t)
    W = rgb.shape[1]
    out = {}
    for x0, top, bottom in axes:
        ci = min(range(6), key=lambda i: abs(colx[i] - x0))
        ri = min(range(3), key=lambda i: abs(rowt[i] - top))
        right = colx[ci + 1] - 60 if ci < 5 else W - 30
        out[(ci, ROWS[ri])] = _panel(rgb, dark, red, x0, top, bottom, Y_LABELS[ci], right)
    return out, red, dark


def read(fig):
    ps, red, dark = panels(fig)
    allb = [b for p in ps.values() for b in p["blobs"] if b[2] >= 40]
    single = float(np.median([b[2] for b in allb]))
    diam = float(np.median([max(b[3], b[4]) for b in allb]))
    out = {}
    for item, (ci, meas, drug, veh) in ITEMS.items():
        p = ps[(ci, meas)]
        out[f"{item}/{veh}"] = _group(p, red, dark, 0, single, diam)
        out[f"{item}/{drug}"] = _group(p, red, dark, 1, single, diam)
    return {"groups": out}
