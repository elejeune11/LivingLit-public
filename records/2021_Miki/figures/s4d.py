"""Supplementary Fig. 4d (bottom) of 2021_Miki: cTnI/ssTnI relative ratio (vs DMSO) in 1390C1 hiPSC-CMs treated with
T112, T623 or Combo; y axis 0 to 5. Bars (mean ± SEM) red (T112), purple (T623) and green (Combo), each with one small
open ring per experiment (n = 3 independent experiments per group, legend). DMSO is the reference of every ratio and is
not plotted, so the DMSO groups of the three items are not read.

The supplementary page is one embedded raster image (about 224 dpi), so the panel is read from a 300-dpi render.
- Axis: the y axis is the longest dark column in the left third of the crop; its tick marks are short dark runs just
  right of it, valued from the printed labels (5, 4, 3, 2, 1, 0, top to bottom). The calibration is a least-squares
  line through the tick middles; its largest residual is added to every interval.
- Bars: found from their fill colours just above the x axis (T112, T623, Combo left to right); they only place the
  rings. Bar means and error bars are not read (no check uses a mean read from a bar).
- Points: open dark rings about 5 px across at 300 dpi. A ring stands alone only if it is its own connected component
  of the dark mask with a ring's shape (both sides 3-9 px, near square, with an enclosed hole). A group's points are
  returned only if exactly n = 3 stand-alone rings lie over its bar (02-audit, Reading figures); otherwise it is not
  countable and gives no readings. The counts found are pinned in EXPECTED and the script fails if they change.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 300
N = 3
COLOURS = {"T112": (255, 38, 0), "T623": (146, 32, 145), "Combo": (0, 247, 0)}
ORDER = ["T112", "T623", "Combo"]
TICKS = [5, 4, 3, 2, 1, 0]
# stand-alone rings found over each bar when written; the script fails if this evidence changes
EXPECTED = {"T112": 0, "T623": 0, "Combo": 0}


def _runs(idx):
    idx = np.asarray(idx)
    if len(idx) == 0:
        return []
    cut = np.where(np.diff(idx) > 1)[0] + 1
    return [(int(r[0]), int(r[-1])) for r in np.split(idx, cut)]


def _has_hole(local):
    """True if some clear pixel of the box is enclosed by dark ones (not 4-connected to the box's border)."""
    import cv2
    clear = np.pad(~local, 1, constant_values=True).astype(np.uint8)
    mask = np.zeros((clear.shape[0] + 2, clear.shape[1] + 2), np.uint8)
    cv2.floodFill(clear, mask, (0, 0), 2, flags=4)
    return bool((clear == 1).any())


def _rings(dark):
    out = []
    for bl in blobs(dark, 4, 120):
        x0, y0, w, h = bl["box"]
        if not (3 <= w <= 9 and 3 <= h <= 9 and abs(w - h) <= 2):
            continue
        if not _has_hole(dark[y0: y0 + h, x0: x0 + w]):
            continue
        out.append((x0 + (w - 1) / 2, y0 + (h - 1) / 2))
    return out


def _axes(dark, img):
    """y-axis column, x-axis row, tick-mark middles and bars of the panel."""
    h, w = dark.shape
    col = int(np.argmax(dark[:, : w // 3].sum(0)))
    axis_rows = [r for r in range(h) if dark[r, col:].sum() > 0.5 * (w - col)]
    if not axis_rows:
        raise ValueError("x axis line not found")
    axis = axis_rows[0]
    ticks = [(a + b) / 2 for a, b in _runs(np.where(dark[:, col + 2] & dark[:, col + 3])[0]) if b - a <= 4]
    if len(ticks) != len(TICKS):
        raise ValueError(f"expected {len(TICKS)} tick marks, got {ticks}")
    band = slice(axis - 8, axis - 2)
    bars = []
    for label, colour in COLOURS.items():
        m = colour_mask(img, colour, 40)[band].sum(0) >= 4
        bars += [(a, b, label) for a, b in _runs(np.where(m)[0]) if b - a > 12]
    bars.sort()
    if [lab for _, _, lab in bars] != ORDER:
        raise ValueError(f"bars found {bars}, expected {ORDER}")
    return axis, ticks, bars


def read(fig):
    img, scale = fig.render(DPI)
    dark = img.max(axis=2) < 120
    rings = _rings(dark)
    axis, ticks, bars = _axes(dark, img)
    cal = calibrate(list(zip(ticks, TICKS)))
    misfit = max(abs(t - (v - cal.intercept) / cal.slope) for t, v in zip(ticks, TICKS))
    if misfit > 2.0:
        raise ValueError(f"tick marks are not evenly spaced: misfit {misfit:.1f} px")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit
    top = ticks[0] - 10
    out = {}
    for a, b, label in bars:
        mine = [r for r in rings if a - 3 <= r[0] <= b + 3 and top <= r[1] < axis]
        if len(mine) != EXPECTED[label]:
            raise ValueError(f"{label}: {len(mine)} stand-alone rings, expected {EXPECTED[label]}: "
                             "the source or the rendering changed, reread the panel")
        g = {"points": [], "countable": len(mine) == N}
        if len(mine) == N:
            g["points"] = [point(cal, y, unc, fig.to_page(x, y, scale)) for x, y in sorted(mine, key=lambda r: r[1])]
        out[f"{label.lower()}: {label}"] = g
    return {"groups": out}
