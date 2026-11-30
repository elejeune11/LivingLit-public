"""Fig. 2D middle: graft size (% scar) with mean and SD, read from the embedded 300 dpi image.

21 circles; none touches another. Some cross the mean line, the SD stem or the axis line, so each centre is
fitted as a disc of the isolated circles' radius, leaving out the pixels of those lines. The axis is broken:
0 to 50 and 100 to 110 are calibrated separately.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

PX = 0.6
MARKER_PX = 1.0  # centre fitted to a binary mask, part of the disc may be hidden by a line

# tick strokes: (column range left of the axis line, row window, value), px of the 300 dpi crop
TICKS = (95, 102)
LOWER = [((88, 100), 50), ((148, 160), 40), ((208, 220), 30), ((268, 280), 20), ((330, 342), 10)]
UPPER = [((26, 40), 110), ((60, 72), 100)]
MEAN = ((210, 290), (318, 331))
SD_END = ((385, 420), (176, 192))
STEM = (376, 382)            # columns of the SD stem
STEM_ROWS = (181, 328)
LINE_ROWS = [(323, 327), (395, 399)]  # mean line; axis line
XTICK = (376, 382)           # x tick below the axis line
# approximate centres (column, row)
SEEDS = [(378, 57), (378, 129), (368, 287), (390, 303), (334, 323), (425, 325), (356, 333), (400, 336), (378, 340),
         (367, 357), (389, 365), (479, 388), (279, 391), (457, 395), (302, 394), (367, 396), (410, 397), (433, 395),
         (345, 397), (324, 396), (388, 397)]


def stroke(mask, xs, ys):
    rows = np.flatnonzero(mask[ys[0]:ys[1], xs[0]:xs[1]].mean(axis=1) > 0.7)
    if not rows.size or rows[-1] - rows[0] + 1 != rows.size:
        raise ValueError(f"no single stroke in {xs} {ys}")
    return ys[0] + float(rows.mean())


def fit(mask, usable, seed, radius):
    """Centre of the disc that agrees best with the mask over the usable pixels (mean of the tied best)."""
    cx, cy = seed
    w = 11
    yy, xx = np.mgrid[cy - w:cy + w + 1, cx - w:cx + w + 1]
    m, u = mask[cy - w:cy + w + 1, cx - w:cx + w + 1], usable[cy - w:cy + w + 1, cx - w:cx + w + 1]
    best, ties = None, []
    for dy in np.arange(-5, 5.01, 0.25):
        for dx in np.arange(-5, 5.01, 0.25):
            disc = (xx - cx - dx) ** 2 + (yy - cy - dy) ** 2 <= radius ** 2
            err = int(((disc != m) & u).sum())
            if best is None or err < best:
                best, ties = err, []
            if err == best:
                ties.append((cx + dx, cy + dy))
    x, y = np.mean(ties, axis=0)
    return float(x), float(y), best


def read(fig):
    img, s = fig.render(300)
    mask = dark_mask(img, 128)
    lower = calibrate([(stroke(mask, TICKS, ys), v) for ys, v in LOWER])
    upper = calibrate([(stroke(mask, TICKS, ys), v) for ys, v in UPPER])
    break_row = 80

    usable = np.ones_like(mask)
    for a, b in LINE_ROWS:
        usable[a:b] = False
    usable[STEM_ROWS[0]:STEM_ROWS[1], STEM[0]:STEM[1]] = False
    usable[399:410, XTICK[0]:XTICK[1]] = False

    alone = [b for b in blobs(mask) if b["box"][2] in (14, 15) and b["box"][3] in (14, 15, 16) and 165 < b["area"] < 185
             and b["box"][0] > 340]
    radius = float(np.sqrt(np.mean([b["area"] for b in alone]) / np.pi))

    pts = []
    for seed in SEEDS:
        x, y, _ = fit(mask, usable, seed, radius)
        cal = upper if y < break_row else lower
        pts.append(point(cal, y, MARKER_PX + cal.residual / abs(cal.slope), fig.to_page(x, y, s)))

    misfit = lower.residual / abs(lower.slope)

    def val(row):
        p = point(lower, row, PX + misfit, (0, 0))
        return [p["value"], p["lo"], p["hi"]]

    return {"groups": {"hEHT": {"points": pts, "countable": True,
                                "bar": {"mean": val(stroke(mask, *MEAN)), "error": val(stroke(mask, *SD_END))}}}}
