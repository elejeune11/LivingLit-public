"""2021_Melby Supplementary Figure S7D (supplement p. 10): box plot of the MLC-1v / MLC-1a EIC AUC
ratio with individual points, Day 23 (orange box, round markers) and Day 51 (blue box, square
markers). n is not printed; four markers per group are visible.

The whole of Fig. S7 is one embedded raster image (1077 x 859 px over 463.3 x 369.5 pt, i.e.
about 167 dpi). The crop is panel D. It is rendered at 300 dpi (upsampled), so the pixel
uncertainty is 0.6 px of the native image expressed at 300 dpi (0.6 * 300 / 167.4 = 1.08 px),
plus the calibration misfit.

The y axis has tick marks at 0.33, 0.11 and 0.00 only: the 0.22 label has no tick mark in the
image, so it is not used. The three ticks are evenly spaced as labelled (269 px for 0.22,
135 px for 0.11), which the calibration residual reports.

Markers are black and sit on black lines (whisker caps, box edges, median). A morphological
opening removes the lines (<= 3 px at 300 dpi) and keeps the markers (~17 px across); a group is
countable only if every blob is single-marker sized. Box edges and the median are the black rows
at least BOX_ROW_MIN px long in the group's column: the box is ~166 px wide, the whisker caps
~84 px, so caps are not taken for box edges.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

from _util import black, y_axis

NATIVE_DPI = 1077 / 463.3 * 72          # embedded image resolution
UNC_PX = RASTER_UNCERTAINTY_PX_300DPI * 300 / NATIVE_DPI
TICK_VALUES = [0.33, 0.11, 0.00]        # y tick marks present, top to bottom (0.22 has no tick mark)
GROUPS = ["d23", "d51"]                 # category ticks left to right: Day 23, Day 51
OPEN_PX = 8                             # wider than any line, narrower than a marker
MAX_MARKER_PX = 24                      # one marker is ~17 x 18 px; two touching are >= 30 px
MAX_MARKER_AREA = 400                   # one marker ~230 px^2
BOX_ROW_MIN = 120                       # box edges/median ~166 px long; whisker caps ~84 px
HALF = 90                               # half-width of a group's column (px)


def runs(idx):
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return out


def y_ticks(img, left, y0, y1):
    """Ink-weighted centres of the tick marks (dark runs in the columns just left of the axis)."""
    g = img.astype(int).mean(axis=2)
    ink = 255 - g[y0:y1, left - 8:left - 2].mean(axis=1)
    out = []
    for run in runs([i for i in range(len(ink)) if ink[i] > 60]):
        w = ink[run]
        out.append(y0 + float((np.array(run, float) * w).sum() / w.sum()))
    return out


def read(fig):
    img, scale = fig.render(300)
    h, w = img.shape[:2]
    b = black(img)
    ax, left = y_axis(img, 60, 250, 40, h - 30)
    ticks = y_ticks(img, left, 30, h - 40)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"found {len(ticks)} y ticks, labels list {len(TICK_VALUES)}")
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    unc = UNC_PX + abs(cal.residual / cal.slope)
    # x axis: longest black row right of the y axis; category ticks hang below it
    xrow = 30 + int(np.argmax(b[30:h, ax + 20:w - 10].sum(axis=1)))
    while b[xrow + 1, ax + 50]:
        xrow += 1
    tick_cols = [x for x in range(ax + 10, w - 5) if b[xrow + 3, x] and b[xrow + 5, x]]
    centres = [float(np.mean(r)) for r in runs(tick_cols)]
    if len(centres) != len(GROUPS):
        raise ValueError(f"found {len(centres)} category ticks for {len(GROUPS)} groups")
    top = int(round(ticks[0])) - 10      # below the significance bracket
    bottom = xrow - 4
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (OPEN_PX, OPEN_PX))
    out = {}
    for label, cx in zip(GROUPS, centres):
        x0 = int(round(cx - HALF))
        sub = b[top:bottom, x0:x0 + 2 * HALF + 1].astype(np.uint8)
        found = blobs(cv2.morphologyEx(sub, cv2.MORPH_OPEN, ker), min_area=40)
        single = [f["box"][2] <= MAX_MARKER_PX and f["box"][3] <= MAX_MARKER_PX and f["area"] <= MAX_MARKER_AREA
                  for f in found]
        countable = bool(found) and all(single)
        pts = []
        if countable:
            for f in sorted(found, key=lambda f: f["y"]):
                px, py = f["x"] + x0, f["y"] + top
                pts.append(point(cal, py, unc, fig.to_page(px, py, scale)))
        g = {"points": pts, "countable": countable}
        cnt = b[top:bottom, x0:x0 + 2 * HALF + 1].sum(axis=1)
        lines = [top + float(np.mean(r)) for r in runs([i for i in range(len(cnt)) if cnt[i] >= BOX_ROW_MIN])]
        if len(lines) == 3:  # box top (q3), median, box bottom (q1)
            q3, med, q1 = (point(cal, y, unc, (0, 0)) for y in lines)
            g["bar"] = {k: [p["value"], p["lo"], p["hi"]] for k, p in (("median", med), ("q1", q1), ("q3", q3))}
        out[label] = g
    return {"groups": out}
