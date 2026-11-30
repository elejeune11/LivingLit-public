"""Supplementary Fig. 6e of 2021_Miki: mCherry+ cells (%) in ERRγ KO (#1-6-11) hiPSC-CMs treated with DMSO, dbcAMP
day 8-17 or dbcAMP day 10-17; y axis 0 to 100. Bars (mean ± SD/SEM, not stated in the legend) white (DMSO) and grey
hatched (both dbcAMP groups), each with small filled black dots, n = 9 biologically independent samples per group
(legend). Both items compare one dbcAMP group with DMSO, so DMSO is returned once per item.

The supplementary page is one embedded raster image (about 223 dpi), so the panel is read from a 300-dpi render.
- Axis: the y axis is the longest dark column in the left half of the crop; its tick marks are short dark runs just
  left of it, valued from the printed labels (100, 80, 60, 40, 20, 0, top to bottom). The calibration is a
  least-squares line through the tick middles; its largest residual is added to every interval.
- Groups: the three category tick marks hanging below the x axis (DMSO, d8-17, d10-17 left to right); a dot belongs
  to the group whose tick is nearest. Bar means and error bars are not read (no check uses a mean read from a bar).
- Points: filled dark dots about 8 px across at 300 dpi. A dot stands alone only if it is its own connected component
  of the dark mask with a dot's shape (both sides 6-11 px, near square, mostly filled). All values lie below 11 % on a
  0-100 axis, so most dots touch the bar outline, the error bar or each other. A group's points are returned only if
  exactly n = 9 stand-alone dots lie over it (02-audit, Reading figures); otherwise it is not countable and gives no
  readings. The counts found are pinned in EXPECTED and the script fails if they change.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
N = 9
ORDER = ["DMSO", "d8-17 dbcAMP", "d10-17 dbcAMP"]
TICKS = [100, 80, 60, 40, 20, 0]
# returned labels: (item key, group label) pairs; DMSO is the reference of both items
LABELS = [("d8", "d8-17 dbcAMP"), ("d8", "DMSO"), ("d10", "d10-17 dbcAMP"), ("d10", "DMSO")]
# stand-alone dots found over each group when written; the script fails if this evidence changes
EXPECTED = {"DMSO": 1, "d8-17 dbcAMP": 0, "d10-17 dbcAMP": 0}


def _runs(idx):
    idx = np.asarray(idx)
    if len(idx) == 0:
        return []
    cut = np.where(np.diff(idx) > 1)[0] + 1
    return [(int(r[0]), int(r[-1])) for r in np.split(idx, cut)]


def _dots(dark):
    out = []
    for bl in blobs(dark, 4, 200):
        x0, y0, w, h = bl["box"]
        if not (6 <= w <= 11 and 6 <= h <= 11 and abs(w - h) <= 2):
            continue
        if bl["area"] < 0.6 * w * h:
            continue
        out.append((bl["x"], bl["y"]))
    return out


def _axes(dark):
    """y-axis column, x-axis row, y tick middles and category tick columns of the panel."""
    h, w = dark.shape
    col = int(np.argmax(dark[:, : w // 2].sum(0)))
    axis_rows = [r for r in range(h) if dark[r, col:].sum() > 0.5 * (w - col)]
    if not axis_rows:
        raise ValueError("x axis line not found")
    axis = axis_rows[-1]
    ticks = [(a + b) / 2 for a, b in _runs(np.where(dark[:, col - 3] & dark[:, col - 2])[0]) if b - a <= 4]
    if len(ticks) != len(TICKS):
        raise ValueError(f"expected {len(TICKS)} y tick marks, got {ticks}")
    below = dark[axis + 2: axis + 12, col + 3:].all(axis=0)
    cats = [col + 3 + (a + b) / 2 for a, b in _runs(np.where(below)[0])]
    if len(cats) != len(ORDER):
        raise ValueError(f"expected {len(ORDER)} category ticks, got {cats}")
    return axis, ticks, cats


def read(fig):
    img, scale = fig.render(DPI)
    dark = img.max(axis=2) < 120
    axis, ticks, cats = _axes(dark)
    cal = calibrate(list(zip(ticks, TICKS)))
    misfit = max(abs(t - (v - cal.intercept) / cal.slope) for t, v in zip(ticks, TICKS))
    if misfit > 2.0:
        raise ValueError(f"tick marks are not evenly spaced: misfit {misfit:.1f} px")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit
    half = (cats[-1] - cats[0]) / (2 * (len(cats) - 1))
    dots = [d for d in _dots(dark) if ticks[0] <= d[1] < axis]
    groups = {}
    for c, label in zip(cats, ORDER):
        mine = [d for d in dots if abs(d[0] - c) <= half]
        if len(mine) != EXPECTED[label]:
            raise ValueError(f"{label}: {len(mine)} stand-alone dots, expected {EXPECTED[label]}: "
                             "the source or the rendering changed, reread the panel")
        g = {"points": [], "countable": len(mine) == N}
        if len(mine) == N:
            g["points"] = [point(cal, y, unc, fig.to_page(x, y, scale)) for x, y in sorted(mine, key=lambda r: r[1])]
        groups[label] = g
    return {"groups": {f"{item}: {label}": groups[label] for item, label in LABELS}}
