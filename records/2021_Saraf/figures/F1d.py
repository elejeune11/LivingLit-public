"""Fig. 1d (journal_version.pdf p. 4): caspase 3/7 activity (CellEvent mean fluorescence intensity) at days 2, 3 and 4
after 0, 1, 10, 20 or 100 ng/mL TNF-alpha. Raster figure (one embedded image, ~300 dpi native); read at 300 dpi.

Per panel: the y axis is calibrated from its tick marks (dark stubs left of the axis line) against the printed tick
labels. Per bar: the topmost dark band spanning the whole bar between its two side strokes gives the mean; the
error-bar caps above and below it give mean +/- SEM (kept only when the two caps are symmetric about the mean).
Individual markers are separated from bar outlines, error bars and asterisks by a morphological opening (disk radius
R px); a group's points are returned only when every marker stands alone (no opened blob larger than one marker, and
no two markers' outlines touching in the image); otherwise the group is not countable and only the bar is returned.
Day 1 is not read (no item uses it).
"""
from __future__ import annotations

import cv2
import numpy as np
from livinglit.figures.source import blobs, calibrate, dark_mask, point, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
R = 4  # opening radius, px: wider than the 3-5 px strokes, narrower than the ~16 px markers

# panel: (x range of the plot, y axis line x, x-axis line y, printed tick labels top to bottom, top of the plot area
# below the panel title)
PANELS = {
    "d2": ((1006, 1500), 1001, 367, [5000, 4000, 3000, 2000, 1000, 0], 48),
    "d3": ((216, 720), 212, 787, [10000, 8000, 6000, 4000, 2000, 0], 510),
    "d4": ((1014, 1500), 1009, 775, [10000, 8000, 6000, 4000, 2000, 0], 505),
}
DOSES = ["c0", "c1", "c10", "c20", "c100"]  # bars left to right
TRIANGLES = {"c10", "c20"}  # up / down triangles: the opened blob loses its tips, its box centre may sit up to R px off


def _bands(rows):
    out = []
    for y in rows:
        if out and y == out[-1][-1] + 1:
            out[-1].append(y)
        else:
            out.append([y])
    return out


def _ticks(m, ax, y0, y1):
    rows = [y for y in range(y0, y1 + 3) if m[y, ax - 16:ax - 3].sum() >= 9]
    return [(b[0] + b[-1]) / 2 for b in _bands(rows)]


def _bars(m, x0, x1, ay):
    y = ay - 6
    xs = [x for x in range(x0, x1) if m[y - 40:y, x].all()]
    strokes = [(b[0], b[-1]) for b in _bands(xs)]
    return [(a[0], b[1], (a[1] + b[0]) / 2) for a, b in zip(strokes[0::2], strokes[1::2])]


def _run_width(m, c, y):
    """Width of the dark run through column c in row y (0 if the pixel is light), capped at 40 px each side."""
    if not m[y, c]:
        return 0
    lft = c
    while lft > c - 40 and m[y, lft - 1]:
        lft -= 1
    rgt = c
    while rgt < c + 40 and m[y, rgt + 1]:
        rgt += 1
    return rgt - lft + 1


def _bar_and_caps(m, le, ri, cx, ay, top):
    full = _bands([y for y in range(top, ay - 8) if m[y, le:ri + 1].all()])
    full = [b for b in full if 3 <= len(b) <= 6]
    if not full:
        return None, None
    band = full[0]
    ym = (band[0] + band[-1]) / 2
    c = int(round(cx))
    caps = [b for b in _bands([y for y in range(top, ay - 8) if 25 <= _run_width(m, c, y) <= 42])
            if 2 <= len(b) <= 4]
    up = [(b[0] + b[-1]) / 2 for b in caps if b[-1] < band[0]]
    dn = [(b[0] + b[-1]) / 2 for b in caps if b[0] > band[-1]]
    if not up or not dn:
        return ym, None
    yu, yd = max(up), min(dn)
    if abs((ym - yu) - (yd - ym)) > 3:
        return ym, None
    return ym, yu


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * R + 1, 2 * R + 1))
    opened = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k)
    _, lab = cv2.connectedComponents(opened, connectivity=8)
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300

    found = {}  # (day, dose) -> list of blobs
    bars = {}
    cals = {}
    for day, ((x0, x1), ax, ay, labels, top) in PANELS.items():
        ticks = _ticks(m, ax, top - 10 if day == "d2" else top - 60, ay)
        if len(ticks) != len(labels):
            raise ValueError(f"{day}: {len(ticks)} tick marks, {len(labels)} labels")
        cal = calibrate(list(zip(ticks, labels)))
        cals[day] = cal
        res_px = cal.residual / abs(cal.slope)
        bs = _bars(m, x0, x1, ay)
        if len(bs) != len(DOSES):
            raise ValueError(f"{day}: {len(bs)} bars")
        for dose, (le, ri, cx) in zip(DOSES, bs):
            bars[(day, dose)] = (_bar_and_caps(m, le, ri, cx, ay, top), res_px)
            found[(day, dose)] = [b for b in blobs(opened > 0, min_area=60)
                                  if le - 12 <= b["x"] <= ri + 12 and top <= b["y"] < ay - 2]

    # one marker's opened size per dose (each dose has its own symbol): the 25th percentile over the three days, since
    # most opened blobs in these crowded groups are two or more merged symbols
    single = {dose: (float(np.percentile([b["box"][2] for d in PANELS for b in found[(d, dose)]], 25)),
                     float(np.percentile([b["box"][3] for d in PANELS for b in found[(d, dose)]], 25)))
              for dose in DOSES}
    grow = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * R + 3, 2 * R + 3))
    one = np.ones((3, 3), np.uint8)
    mu8 = m.astype(np.uint8)

    groups = {}
    for (day, dose), bl in found.items():
        cal = cals[day]
        (ym, yu), res_px = bars[(day, dose)]
        g = {"countable": True, "points": []}
        regrown = []
        for b in bl:
            sw, sh = single[dose]
            if b["box"][2] > 1.3 * sw or b["box"][3] > 1.3 * sh:
                g["countable"] = False
            x, y, w, h = b["box"]
            lab_id = int(np.bincount(lab[y:y + h, x:x + w][opened[y:y + h, x:x + w] > 0]).argmax())
            regrown.append(cv2.dilate((lab == lab_id).astype(np.uint8), grow) & mu8)
        for i in range(len(bl)):
            for j in range(i + 1, len(bl)):
                if (cv2.dilate(regrown[i], one) & regrown[j]).any():
                    g["countable"] = False
        if g["countable"]:
            for b in sorted(bl, key=lambda b: b["y"]):
                x, y, w, h = b["box"]
                py = y + (h - 1) / 2  # box centre
                u = unc + res_px + (R if dose in TRIANGLES else 0)
                px = x + (w - 1) / 2
                g["points"].append(point(cal, py, u, fig.to_page(px, py, scale)))
        if ym is not None:
            u = unc + res_px + 2.5  # stroke centre vs outer edge of a ~5 px stroke
            bar = {"mean": [cal.value(ym), *cal.interval(ym, u)]}
            if yu is not None:
                bar["error"] = [cal.value(yu), *cal.interval(yu, u)]
            g["bar"] = bar
        groups[(day, dose)] = g
    return {"groups": {f"{iid}:{grp}": groups[(grp.split("_")[0], grp.split("_")[1])]
                       for iid, grp in LINKS}}


# item -> its two groups (a control group is returned once per item that compares with it)
ITEMS = [("d2", "c10"), ("d2", "c20"), ("d2", "c100"), ("d3", "c1"), ("d3", "c10"), ("d3", "c20"), ("d3", "c100"),
         ("d4", "c10"), ("d4", "c20"), ("d4", "c100")]
LINKS = [(f"CASP_{d}_{c}", f"{d}_{g}") for d, c in ITEMS for g in (c, "c0")]
