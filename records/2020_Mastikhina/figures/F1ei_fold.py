"""Fig. 1f, 1h, 1i (main.pdf p. 3): fibrotic tissues as fold over control, one point per seeding run.

The whole Fig. 1 is one embedded raster image at 300 dpi. Each panel has one column ("Fibrotic") of
filled maroon markers drawn over a black mean line and SEM caps; control is the dashed line at 1
(the normalisation), so it has no points and is not read.

Per panel: the y axis is the longest dark column; ticks are the dark stubs left of it, matched
bottom-to-top to the printed tick labels; markers are maroon connected components of marker size
(every one stands alone: separate components of full area); the mean is the widest black
horizontal segment off the axis, the error caps the two narrower ones above and below it.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
UNC_PX = 0.6  # raster reading uncertainty at 300 dpi (02-audit, Reading figures)

# panel regions in page pt (x0, top, x1, bottom) and printed tick labels, bottom to top
PANELS = {
    "asma_fibrotic": ((380, 330, 500, 500), [0.0, 0.5, 1.0, 1.5]),
    "col_fibrotic": ((262, 535, 375, 712), [0, 5, 10, 15, 20]),
    "col13_fibrotic": ((380, 535, 500, 712), [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]),
}


def _groups_of(rows):
    """Consecutive integers -> list of (first, last)."""
    out = []
    for r in rows:
        if out and r == out[-1][1] + 1:
            out[-1][1] = r
        else:
            out.append([r, r])
    return out


def _panel(fig, img, scale, region, labels):
    cx0, cy0 = fig.crop[0], fig.crop[1]
    a, b, c, e = (int(round(v)) for v in ((region[0] - cx0) * scale, (region[1] - cy0) * scale,
                                          (region[2] - cx0) * scale, (region[3] - cy0) * scale))
    sub = img[b:e, a:c].astype(int)
    dark = sub.mean(axis=2) < 100
    black = dark & ((sub.max(axis=2) - sub.min(axis=2)) < 40)
    maroon = (sub[:, :, 0] - sub[:, :, 1] > 50) & (sub[:, :, 0] - sub[:, :, 2] > 20) & (sub[:, :, 1] < 90)

    # y axis
    col = black.sum(axis=0)
    axis_cols = np.nonzero(col > 0.8 * col.max())[0]
    left, right = int(axis_cols.min()), int(axis_cols.max())
    # tick stubs left of the axis
    rows = [j for j in range(black.shape[0]) if black[j, left - 12:left - 2].all()]
    ticks = [(f + l) / 2 for f, l in _groups_of(rows)]
    if len(ticks) != len(labels):
        raise ValueError(f"found {len(ticks)} ticks, expected {len(labels)}")
    ticks = sorted(ticks, reverse=True)  # bottom first
    cal = calibrate([(b + t, v) for t, v in zip(ticks, labels)])
    unc = UNC_PX + cal.residual / abs(cal.slope)

    def val(y_px):
        return point(cal, b + y_px, unc, fig.to_page(0, b + y_px, scale))

    # markers
    pts = []
    for bl in sorted(blobs(maroon, min_area=150, max_area=400), key=lambda q: q["y"]):
        p = point(cal, b + bl["y"], unc, fig.to_page(a + bl["x"], b + bl["y"], scale))
        pts.append(p)

    # mean line and caps: black horizontal segments clear of the axis, centred on the marker column
    xm = np.mean([bl["x"] for bl in blobs(maroon, min_area=150, max_area=400)])
    # markers are drawn over the lines, so marker pixels count toward a line's continuity
    lineish = black | maroon
    segs = []
    for j in range(black.shape[0]):
        xs = np.nonzero(lineish[j, right + 15:])[0] + right + 15
        if len(xs) < 60 or black[j, right + 15:].sum() < 40:
            continue
        span = xs.max() - xs.min() + 1
        if len(xs) / span > 0.95 and abs((xs.max() + xs.min()) / 2 - xm) < 15:
            segs.append((j, int(span)))
    lines = []
    for f, l in _groups_of([s[0] for s in segs]):
        w = max(s[1] for s in segs if f <= s[0] <= l)
        lines.append(((f + l) / 2, w))
    lines.sort(key=lambda q: -q[1])
    mean_y = lines[0][0]
    caps = sorted(q[0] for q in lines[1:] if q[1] < 0.75 * lines[0][1])
    if len(caps) != 2 or not caps[0] < mean_y < caps[1]:
        raise ValueError(f"expected two caps around the mean, found {caps}")
    m, up = val(mean_y), val(caps[0])
    return {"points": pts, "countable": True,
            "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [up["value"], up["lo"], up["hi"]]}}


def read(fig):
    img, scale = fig.render(DPI)
    return {"groups": {k: _panel(fig, img, scale, reg, lab) for k, (reg, lab) in PANELS.items()}}
