"""Fig. 1b (journal_version.pdf p. 4): relative ROS level (DCFDA mean fluorescence intensity) at days 2, 3 and 4
after 0, 1, 10, 20 or 100 ng/mL TNF-alpha. Raster figure (one embedded image, ~300 dpi native); read at 300 dpi.

Per panel: the y axis is calibrated from its tick marks (dark stubs left of the axis line) against the printed tick
labels. Per bar: the open bar's top stroke gives the mean, the error-bar caps above and below it give mean +/- SEM
(kept only when the two caps are symmetric about the mean). Individual markers are separated from bar outlines,
error bars and asterisks by a morphological opening (disk radius R px); a group's points are returned only when
every marker stands alone (no opened blob is larger than one marker, and no two markers' outlines touch in the
image); otherwise the group is not countable and only the bar is returned. Day 1 is not read (no item uses it).
"""
from __future__ import annotations

import cv2
import numpy as np
from livinglit.figures.source import blobs, calibrate, dark_mask, point, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
R = 4  # opening radius, px: wider than the 3-5 px strokes, narrower than the ~17 px markers

# panel: (x range of the plot, y axis line x, x-axis line y, printed tick labels top to bottom)
PANELS = {
    "d2": ((975, 1500), 966, 357, [8000, 6000, 4000, 2000, 0]),
    "d3": ((185, 700), 177, 792, [20000, 15000, 10000, 5000, 0]),
    "d4": ((975, 1500), 966, 770, [20000, 15000, 10000, 5000, 0]),
}
DOSES = ["c0", "c1", "c10", "c20", "c100"]  # bars left to right
TRIANGLES = {"c10", "c20"}  # up / down triangles: opened-blob box centre may sit up to R/2... R px off the symbol centre
PANEL_TOP = {"d2": 25, "d3": 430, "d4": 420}  # below each panel's title row (title text is removed by opening anyway)


def _bands(rows):
    out = []
    for y in rows:
        if out and y == out[-1][-1] + 1:
            out[-1].append(y)
        else:
            out.append([y])
    return out


def _ticks(m, ax, y0, y1):
    rows = [y for y in range(y0, y1 + 3) if m[y, ax - 14:ax - 3].sum() >= 9]
    return [(b[0] + b[-1]) / 2 for b in _bands(rows)]


def _bars(m, x0, x1, ay):
    y = ay - 6
    xs = [x for x in range(x0, x1) if m[y - 40:y, x].all()]
    strokes = [(b[0], b[-1]) for b in _bands(xs)]
    return [(a[0], b[1], (a[1] + b[0]) / 2) for a, b in zip(strokes[0::2], strokes[1::2])]


def _profile(m, cx, ya, yb):
    """Width of the dark run through the bar centre, per row (0 if the centre pixel is light)."""
    c = int(round(cx))
    out = {}
    for y in range(ya, yb):
        row = m[y, c - 25:c + 26]
        if not row[25]:
            out[y] = 0
            continue
        lft = 25
        while lft > 0 and row[lft - 1]:
            lft -= 1
        rgt = 25
        while rgt < 50 and row[rgt + 1]:
            rgt += 1
        out[y] = rgt - lft + 1
    return out


def _bar_and_caps(m, cx, ay, top):
    prof = _profile(m, cx, top, ay - 2)
    full = _bands([y for y, w in prof.items() if w >= 45])
    full = [b for b in full if 3 <= len(b) <= 6]
    if not full:
        return None, None
    band = full[0]
    ym = (band[0] + band[-1]) / 2
    caps = [b for b in _bands([y for y, w in prof.items() if 28 <= w <= 42]) if 2 <= len(b) <= 4]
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
    n_lab, lab = cv2.connectedComponents(opened, connectivity=8)
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300

    found = {}  # (day, dose) -> list of blobs
    bars = {}
    cals = {}
    for day, ((x0, x1), ax, ay, labels) in PANELS.items():
        ticks = _ticks(m, ax, PANEL_TOP[day], ay)
        if len(ticks) != len(labels):
            raise ValueError(f"{day}: {len(ticks)} tick marks, {len(labels)} labels")
        cal = calibrate(list(zip(ticks, labels)))
        cals[day] = cal
        res_px = cal.residual / abs(cal.slope)
        bs = _bars(m, x0, x1, ay)
        if len(bs) != len(DOSES):
            raise ValueError(f"{day}: {len(bs)} bars")
        for dose, (le, ri, cx) in zip(DOSES, bs):
            bars[(day, dose)] = (_bar_and_caps(m, cx, ay, PANEL_TOP[day]), res_px)
            found[(day, dose)] = [b for b in blobs(opened > 0, min_area=60)
                                  if le - 12 <= b["x"] <= ri + 12 and PANEL_TOP[day] <= b["y"] < ay - 2]

    # one marker's opened size per dose (each dose has its own symbol), median over the three days
    single = {dose: (float(np.median([b["box"][2] for d in PANELS for b in found[(d, dose)]])),
                     float(np.median([b["box"][3] for d in PANELS for b in found[(d, dose)]]))) for dose in DOSES}
    grow = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * R + 3, 2 * R + 3))
    one = np.ones((3, 3), np.uint8)
    mu8 = m.astype(np.uint8)

    groups = {}
    for (day, dose), bl in found.items():
        cal = cals[day]
        (ym, yu), res_px = bars[(day, dose)]
        g = {"countable": True, "points": []}
        # stands alone: (a) no opened blob is larger than one symbol (two merged symbols, or a symbol fused with a
        # bar top or cap stroke), (b) the symbol regrown into the image by R+1 px touches no other symbol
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
LINKS = [(f"ROS_{d}_{c}", f"{d}_{g}") for d in ("d2", "d3", "d4") for c in DOSES[1:] for g in (c, "c0")]
