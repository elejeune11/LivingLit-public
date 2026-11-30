"""Supplementary Figure S3B (Additional file 4, a JPEG): dsDNA ng/mg tissue for native placenta, DP and BCP.

The file is one raster image (4501 x 6501 px). PyMuPDF opens it as a page of 2250.5 x 3250.5 pt, so a
144-dpi render gives the image's own pixels; the interval is 0.6 of those pixels plus the calibration misfit.

Calibration: the five y-axis tick marks (printed 0, 400, 800, 1200, 1600) found as dark runs just left of the
axis line. Columns: the three x-axis tick marks (Native placenta, DP, BCP, left to right).
Points: black circles (native) and blue triangles (BCP) are found after a morphological opening with a disk
wider than the 14-px mean lines, error bars and caps, which removes the lines and keeps the markers. A group
is countable only when every component in its column has the area of one marker (no two markers merged).
Circles are placed at the centre of their box. Triangles keep their base row under the opening but lose the
apex, so a triangle's box centre is its base row minus half the marker height measured on the triangles that
touch nothing; its interval is widened by a sixth of that height (box centre vs centroid of a triangle).
DP (red squares) overlap one another and the mean line: no points, mean only (its error bar is hidden).
Means: the long black line (≥ 400 px) in each column. Errors: the upper cap, the topmost row of the
column's error-bar colour (black for native, blue for BCP) whose run is ≥ 150 px but shorter than the mean.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 144                                  # the image's own pixels (2 px per pt)
TICK_VALUES = [0.0, 400.0, 800.0, 1200.0, 1600.0]
GROUPS = ["native", "DP", "BCP"]           # x ticks, left to right
HALF_COLUMN = 300                          # px either side of a column's x tick
KERNEL = 27                                # disk diameter for the opening (lines are 14 px, markers ~45 px)
# items whose comparisons the record lists: (item, group)
ITEMS = [("S3_DNA_DP_native", "DP"), ("S3_DNA_DP_native", "native"), ("S3_DNA_BCP_native", "BCP"),
         ("S3_DNA_BCP_native", "native"), ("S3_DNA_BCP_DP", "BCP"), ("S3_DNA_BCP_DP", "DP")]


def _runs(v):
    out, s = [], None
    for i, b in enumerate(v):
        if b and s is None:
            s = i
        elif not b and s is not None:
            out.append((s, i - 1))
            s = None
    if s is not None:
        out.append((s, len(v) - 1))
    return out


def _hruns(mask, y, x0, x1):
    """Horizontal runs (start, end) of mask in row y between x0 and x1."""
    return [(a + x0, b + x0) for a, b in _runs(mask[y, x0:x1])]


def _bar(mask, cx, axis_y, cal, unc):
    """Mean (long line) and upper error cap (shorter wide line) of one column."""
    x0, x1 = cx - HALF_COLUMN, cx + HALF_COLUMN
    long_rows, cap_rows = [], []
    for y in range(axis_y - 5):
        w = max((b - a + 1 for a, b in _hruns(mask, y, x0, x1) if a <= cx <= b), default=0)
        if w >= 400:
            long_rows.append(y)
        elif w >= 150:
            cap_rows.append(y)
    out = {}
    if long_rows:
        r = _runs(np.isin(np.arange(axis_y), long_rows))
        s, e = r[0]
        y = (s + e) / 2
        out["mean_y"] = y
        lo, hi = cal.interval(y, unc)
        out["mean"] = [cal.value(y), min(lo, cal.value(y)), max(hi, cal.value(y))]
    if cap_rows and "mean_y" in out:
        caps = [(s + e) / 2 for s, e in _runs(np.isin(np.arange(axis_y), cap_rows))]
        above = [c for c in caps if c < out["mean_y"]]
        if above:
            y = max(above)                 # the cap nearest above the mean
            lo, hi = cal.interval(y, unc)
            out["error"] = [cal.value(y), min(lo, cal.value(y)), max(hi, cal.value(y))]
    return out


def read(fig):
    img, scale = fig.render(DPI)
    a = img.astype(int)
    colourful = (a.max(2) - a.min(2)) > 80
    black = (a.max(2) < 110) & ~colourful
    blue = colourful & (a[:, :, 2] > 150) & (a[:, :, 0] < 100)

    # axes
    cols = black.sum(0)
    axis_x = int(np.argmax(cols))
    while cols[axis_x - 1] >= 0.9 * cols.max():
        axis_x -= 1                        # left edge of the y-axis line
    rows = black.sum(1)
    axis_y = min(y for y in range(len(rows)) if rows[y] >= 0.9 * rows.max())  # top of the x-axis line
    ticks = [(s + e) / 2 for s, e in _runs(black[:, axis_x - 20:axis_x - 3].sum(1) >= 15)]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    ticks.sort(reverse=True)               # bottom (0) first
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    xband = black[axis_y + 16:axis_y + 30, :].sum(0) >= 10
    xticks = [(s + e) / 2 for s, e in _runs(xband) if s > axis_x + 20]
    if len(xticks) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} x ticks, found {len(xticks)}")
    centre = {g: int(round(x)) for g, x in zip(GROUPS, xticks)}

    disk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (KERNEL, KERNEL))
    out = {}

    def column(bl, g):
        return [b for b in bl if abs(b["x"] - centre[g]) <= HALF_COLUMN and b["y"] < axis_y - 5]

    # native: black circles
    opened = cv2.morphologyEx(black.astype(np.uint8), cv2.MORPH_OPEN, disk)
    comps = column(blobs(opened, min_area=200), "native")
    single = np.median([c["area"] for c in comps])
    countable = all(0.75 * single <= c["area"] <= 1.25 * single for c in comps)
    pts = []
    if countable:
        for c in sorted(comps, key=lambda c: c["y"]):
            x0, y0, w, h = c["box"]
            pts.append(point(cal, y0 + (h - 1) / 2, unc, fig.to_page(x0 + (w - 1) / 2, y0 + (h - 1) / 2, scale)))
    bar = _bar(black, centre["native"], axis_y, cal, unc)
    out["native"] = {"points": pts, "countable": countable,
                     "bar": {k: bar[k] for k in ("mean", "error") if k in bar}}

    # BCP: blue triangles
    alone = column(blobs(blue, min_area=200, max_area=2500), "BCP")   # triangles that touch nothing
    if not alone:
        raise ValueError("no stand-alone BCP triangle to measure the marker height")
    height = float(np.median([b["box"][3] for b in alone]))
    base_w = float(np.median([b["box"][2] for b in alone]))
    opened = cv2.morphologyEx(blue.astype(np.uint8), cv2.MORPH_OPEN, disk)
    comps = column(blobs(opened, min_area=200), "BCP")
    # each component's triangle base: the lowest row near the component whose blue run through the
    # component's centre is a full base wide (>= 0.85 base width) and narrower than a cap
    found = []
    for c in comps:
        x0, y0, w, h = c["box"]
        cx = int(round(x0 + (w - 1) / 2))
        rows_ok = [y for y in range(y0, y0 + h + 6) if 0.85 * base_w <= max(
            (e - s + 1 for s, e in _hruns(blue, y, cx - 100, cx + 100) if s <= cx <= e), default=0) < 150]
        found.append((c, max(rows_ok) if rows_ok else None))
    bases = sorted(b for _, b in found if b is not None)
    countable = (all(b is not None for _, b in found)
                 and all(b2 - b1 > height for b1, b2 in zip(bases, bases[1:])))  # no two markers merged
    pts = []
    if countable:
        for c, base in sorted(found, key=lambda t: t[1]):
            x0, y0, w, h = c["box"]
            y = base - (height - 1) / 2
            pts.append(point(cal, y, unc + height / 6, fig.to_page(x0 + (w - 1) / 2, y, scale)))
    bar = _bar(black, centre["BCP"], axis_y, cal, unc)    # the mean line is black, the error bar blue
    b = {"mean": bar["mean"]} if "mean" in bar else {}
    if "mean" in bar:
        cap_mean_y = bar.get("mean_y")
        # the blue cap above the black mean line
        x0, x1 = centre["BCP"] - HALF_COLUMN, centre["BCP"] + HALF_COLUMN
        caps = [y for y in range(int(cap_mean_y)) if max(
            (e - s + 1 for s, e in _hruns(blue, y, x0, x1) if s <= centre["BCP"] <= e), default=0) >= 150]
        if caps:
            r = _runs(np.isin(np.arange(int(cap_mean_y)), caps))
            s, e = r[-1]
            y = (s + e) / 2
            lo, hi = cal.interval(y, unc)
            b["error"] = [cal.value(y), min(lo, cal.value(y)), max(hi, cal.value(y))]
    out["BCP"] = {"points": pts, "countable": countable, "bar": b}

    # DP: red squares overlap; mean line only
    bar = _bar(black, centre["DP"], axis_y, cal, unc)
    out["DP"] = {"points": [], "countable": False, "bar": {"mean": bar["mean"]} if "mean" in bar else {}}
    return {"groups": {f"{item}/{g}": out[g] for item, g in ITEMS}}
