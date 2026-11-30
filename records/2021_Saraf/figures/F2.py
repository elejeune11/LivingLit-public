"""Fig. 2b (journal_version.pdf p. 5): Viability and Dead cells (mean fluorescence intensity) after 4 days of
0, 1, 10, 20 or 100 ng/mL TNF-alpha. Raster figure (one embedded image, ~300 dpi native); read at 300 dpi.

Per panel the y axis is calibrated from its tick marks (dark stubs left of the axis line) against the printed tick
labels. Per bar: the upper edge of the top stroke (rows dark across >= 90% of the bar's width, so markers sitting
on the bar top are not taken for it) gives the mean; the error-bar caps through the bar centre give mean +/- SEM (kept only
when the two caps are symmetric about the mean). Markers are separated from strokes by a morphological opening
(disk radius R px). A group's points are returned only when every marker stands alone: its connected component in
the unopened dark mask is no larger than the marker itself (so it touches no bar, cap, whisker or other marker),
and no opened blob in the bar's column is larger than one marker. Otherwise the group is not countable and only
the bar is returned. Only the groups the record's items compare are returned.
"""
from __future__ import annotations

import cv2
import numpy as np
from livinglit.figures.source import blobs, calibrate, dark_mask, point, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
R = 5  # opening radius, px: wider than the 4-8 px strokes' half width, narrower than the 16-22 px markers
TOP = 100  # below the panel titles

# panel: (x range of the bars, y axis line x, printed tick labels top to bottom)
PANELS = {
    "viab": ((220, 940), 213, [10000, 9000, 8000, 7000, 6000, 5000]),
    "dead": ((1280, 1930), 1270, [50000, 40000, 30000, 20000, 10000, 0]),
}
DOSES = ["c0", "c1", "c10", "c20", "c100"]  # bars left to right
# label -> (panel, dose)
LINKS = {
    "VIAB_c100:c100": ("viab", "c100"), "VIAB_c100:c0": ("viab", "c0"),
    "DEAD_c20:c20": ("dead", "c20"), "DEAD_c20:c0": ("dead", "c0"),
    "DEAD_c100:c100": ("dead", "c100"), "DEAD_c100:c0": ("dead", "c0"),
}


def _bands(rows):
    out = []
    for y in rows:
        if out and y == out[-1][-1] + 1:
            out[-1].append(y)
        else:
            out.append([y])
    return out


def _ticks(m, ax):
    rows = [y for y in range(TOP, m.shape[0]) if m[y, ax - 14:ax - 3].sum() >= 9]
    return [(b[0] + b[-1]) / 2 for b in _bands(rows)]


def _bars(m, x0, x1, ay):
    y = ay - 12
    xs = [x for x in range(x0, x1) if m[y - 40:y, x].all()]
    strokes = [(b[0], b[-1]) for b in _bands(xs)]
    return [(a, b) for a, b in zip(strokes[0::2], strokes[1::2])]


def _top_stroke(m, x0, x1, ay):
    """First and last row of the bar's top stroke: the topmost band of rows dark across >= 90% of the bar's width
    (markers sitting on the bar cover at most ~70% of it, caps ~45%)."""
    ys = [y for y in range(TOP, ay - 12) if m[y, x0:x1 + 1].mean() >= 0.9]
    band = [b for b in _bands(ys) if 3 <= len(b) <= 10][0]
    return band[0], band[-1]


def _run(m, cx, y):
    c = int(round(cx))
    if not m[y, c]:
        return 0
    lft = c
    while m[y, lft - 1]:
        lft -= 1
    rgt = c
    while m[y, rgt + 1]:
        rgt += 1
    return rgt - lft + 1


def _caps(m, cx, t0, t1, ay):
    caps = [b for b in _bands([y for y in range(TOP, ay - 2) if 25 <= _run(m, cx, y) <= 50]) if 2 <= len(b) <= 8]
    up = [(b[0] + b[-1]) / 2 for b in caps if b[-1] < t0]
    dn = [(b[0] + b[-1]) / 2 for b in caps if b[0] > t1]
    return (max(up) if up else None), (min(dn) if dn else None)


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * R + 1, 2 * R + 1))
    opened = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k)
    n_raw, raw = cv2.connectedComponents(m.astype(np.uint8), connectivity=8)
    raw_box = {}
    for i, (x, y, w, h, a) in enumerate(cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)[2]):
        raw_box[i] = (w, h)
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300
    ay = int(np.argmax(m.sum(axis=1)))  # x axis line (longest dark row)

    out = {}
    for panel, ((x0, x1), ax, labels) in PANELS.items():
        ticks = _ticks(m, ax)
        if len(ticks) != len(labels):
            raise ValueError(f"{panel}: {len(ticks)} tick marks, {len(labels)} labels")
        cal = calibrate(list(zip(ticks, labels)))
        res_px = cal.residual / abs(cal.slope)
        bars = _bars(m, x0, x1, ay)
        if len(bars) != len(DOSES):
            raise ValueError(f"{panel}: {len(bars)} bars")
        for dose, (ls, rs) in zip(DOSES, bars):
            cx = (ls[1] + rs[0]) / 2
            g = {"countable": True, "points": []}
            # mean: upper edge of the top stroke (the outline is drawn inside the bar: in every bar whose two caps
            # are found, their midpoint lies on the stroke's upper edge, not its centre)
            t0, t1 = _top_stroke(m, ls[0], rs[1], ay)
            ym = t0
            u = unc + res_px + 1.0  # edge of an anti-aliased stroke: +/- 1 px
            bar = {"mean": [cal.value(ym), *cal.interval(ym, u)]}
            yu, yd = _caps(m, cx, t0, t1, ay)
            if yu is not None and yd is not None and abs((ym - yu) - (yd - ym)) <= 3:
                bar["error"] = [cal.value(yu), *cal.interval(yu, u)]
            g["bar"] = bar
            # markers in this bar's column; an opened blob under half a marker's area is a stroke junction
            # (whisker meeting the bar top), not a marker
            bl = [b for b in blobs(opened > 0, min_area=60)
                  if ls[0] - 20 <= b["x"] <= rs[1] + 20 and TOP <= b["y"] < ay - 2]
            if bl:
                big = max(b["area"] for b in bl)
                bl = [b for b in bl if b["area"] >= 0.5 * big]
            sizes = [b["box"][2:] for b in bl]
            sw, sh = (float(np.median([s[0] for s in sizes])), float(np.median([s[1] for s in sizes]))) if bl else (0, 0)
            for b in bl:
                x, y, w, h = b["box"]
                if w > sw + 3 or h > sh + 3:
                    g["countable"] = False  # merged markers or a marker fused with a stroke
                rid = int(raw[int(round(b["y"])), int(round(b["x"]))])
                rw, rh = raw_box[rid] if rid else (10 ** 6, 10 ** 6)
                if rw > w + 4 or rh > h + 4:
                    g["countable"] = False  # touches a bar, cap, whisker or another marker
            if not bl:
                g["countable"] = False
            if g["countable"]:
                for b in sorted(bl, key=lambda b: b["y"]):
                    x, y, w, h = b["box"]
                    py, px = y + (h - 1) / 2, x + (w - 1) / 2
                    g["points"].append(point(cal, py, unc + res_px, fig.to_page(px, py, scale)))
            out[(panel, dose)] = g
    return {"groups": {label: out[key] for label, key in LINKS.items()}}
