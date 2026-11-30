"""Fig. 2g, cell aspect ratio, flat (blue) vs wrinkled (red): raster box plots with points.

The figure is one embedded image. The box plot lines are read from colour masks; the
individual points touch each other and the box lines, so they are not counted
(countable: false) and only the box statistics are returned. The whiskers end at the
lowest and highest points (points sit on both caps), i.e. min-max whiskers.
Tick values are the printed labels 0, 5, 10, 15 (raster, so not in fig.words()).
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask, point

DPI = 300
UNC_PX = 0.6
TICK_VALUES = [0.0, 5.0, 10.0, 15.0]  # as printed, bottom to top


def _bands(rows):
    out, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    return out


def _longest_run(v):
    best = cur = 0
    for b in v:
        cur = cur + 1 if b else 0
        best = max(best, cur)
    return best


def _centre(mask, band, x0, x1):
    """Median over columns of each column's mask centroid within the band (±1 row): robust to a touching disc."""
    r0, r1 = band[0] - 1, band[-1] + 2
    sub = mask[r0:r1, x0:x1].astype(float)
    ys = np.arange(r0, r1)[:, None]
    w = sub.sum(0)
    ok = w > 0
    cents = (sub * ys).sum(0)[ok] / w[ok]
    return float(np.median(cents))


def _axis(img):
    dk = dark_mask(img, 100)
    cols = dk.sum(0)
    ax = int(np.argmax(cols))  # the y-axis line is the tallest dark column
    # tick marks: short dark runs just left of the axis line
    left = slice(max(ax - 12, 0), ax - 2)
    rows = [y for y in range(img.shape[0]) if dk[y, left].sum() >= 4]
    grey = 255 - img[:, left].astype(float).mean(axis=2)
    ticks = []
    for b in _bands(rows):
        ys = np.arange(b[0] - 2, b[-1] + 3)
        w = grey[ys].sum(1)
        ticks.append(float((ys * w).sum() / w.sum()))
    ticks = sorted(ticks, reverse=True)  # bottom (0) first
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"found {len(ticks)} tick marks, expected {len(TICK_VALUES)}")
    return calibrate(list(zip(ticks, TICK_VALUES))), ax


def _box(mask, cal, unc, fig, scale):
    counts = mask.sum(1)
    width = int(counts.max())
    xs = np.nonzero(mask.sum(0))[0]
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    xc = (x0 + x1) / 2
    box = [b for b in _bands([y for y in range(len(counts)) if counts[y] >= 0.95 * width])]
    if len(box) != 3:
        raise ValueError(f"expected 3 box lines, found {len(box)}")
    top, med, bot = (_centre(mask, b, x0, x1) for b in box)
    # whisker caps: long contiguous runs above the box top and below the box bottom
    cap_rows = [y for y in range(len(counts))
                if (y < box[0][0] or y > box[2][-1]) and _longest_run(mask[y, x0:x1]) >= 0.4 * width
                and counts[y] < 0.95 * width]
    caps = _bands(cap_rows)
    if len(caps) != 2:
        raise ValueError(f"expected 2 whisker caps, found {len(caps)}")
    cx = slice(int(xc - width * 0.2), int(xc + width * 0.2))
    hi_c, lo_c = (_centre(mask, c, cx.start, cx.stop) for c in caps)

    def val(pos):
        p = point(cal, pos, unc, fig.to_page(xc, pos, scale))
        return [p["value"], p["lo"], p["hi"]]

    return {"q3": val(top), "median": val(med), "q1": val(bot), "whisker_hi": val(hi_c), "whisker_lo": val(lo_c)}


def read(fig):
    img, scale = fig.render(DPI)
    cal, ax = _axis(img)
    unc = UNC_PX + cal.residual / abs(cal.slope)
    r, g, b = (img[:, :, i].astype(int) for i in range(3))
    blue = (b > 150) & (r < 100) & (g < 100)
    red = (r > 150) & (g < 100) & (b < 100)
    blue[:, :ax + 3] = False
    red[:, :ax + 3] = False
    return {"groups": {
        "flat": {"points": [], "countable": False, "bar": _box(blue, cal, unc, fig, scale)},
        "wrinkled": {"points": [], "countable": False, "bar": _box(red, cal, unc, fig, scale)},
    }}
