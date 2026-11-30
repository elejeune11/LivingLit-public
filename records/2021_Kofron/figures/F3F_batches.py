"""Fig. 3F (page 5, raster): APD80 per experimental batch, without (- Lactate) and with (+ Lactate)
lactate purification. Each batch is one marker of its own colour (batch 1 black square, batch 2 red
circle, batch 3 blue up-triangle, batch 4 magenta down-triangle; batch 4 has no - Lactate marker:
not excitable). Each marker is a batch mean with its own SD bar; there is no group mean bar.

The figure is an embedded 300 dpi image, so it is read from a 300 dpi render of the crop.
Y axis: major ticks are the 8-px-long tick rows left of the y axis line, labelled 400, 300, 200,
100, 0 from top to bottom. Marker centre: middle of the run of rows where the marker's colour is
at least MIN_W px wide in a window around the category column (error bars are 1-3 px wide).
At + Lactate the magenta down-triangle covers the top of the blue up-triangle; the blue centre is
taken from its visible base and the height of the unoccluded blue triangle at - Lactate, with a
wider interval.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, colour_mask, point

DPI = 300
UNC_PX = 0.6
MIN_W = 6        # px: a row at least this wide belongs to a marker body, not an error bar
MAX_GAP = 5      # px: narrow rows inside one marker
HALF_WIN = 14    # px either side of a category column
TRIANGLE_EXTRA = 1.0   # px: where the symbol's centre sits inside a triangle
OCCLUDED_EXTRA = 2.0   # px: blue triangle partly hidden under the magenta one


def _black(img):
    a = img.astype(int)
    return (a.max(axis=2) < 110) & ((a.max(axis=2) - a.min(axis=2)) < 40)


def _runs(rows):
    out, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    return out


def _axis(img):
    blk = _black(img)
    cols = blk[:, : img.shape[1] // 3].sum(0)
    ax = int(np.max(np.nonzero(cols >= 0.8 * cols.max())[0]))  # right edge of the y axis line
    lw = int(np.sum(cols >= 0.8 * cols.max()))
    left = blk[:, ax - lw - 9: ax - lw + 1].sum(1)
    majors = [r for r in _runs([int(r) for r in np.nonzero(left >= 7)[0]])]
    centres = [float(np.average(r, weights=left[r])) for r in majors]
    labels = [400.0, 300.0, 200.0, 100.0, 0.0]
    if len(centres) != len(labels):
        raise ValueError(f"expected 5 major y ticks, found {len(centres)}")
    cal = calibrate(list(zip(centres, labels)))
    # x axis: category ticks below the x axis line
    rows = blk.sum(1)
    base = int(np.argmax(rows))
    below = blk[base + 3: base + 10, :].sum(0)
    xt = [float(np.mean(r)) for r in _runs([int(c) for c in np.nonzero(below >= 4)[0]]) if np.mean(r) > ax + 20]
    return cal, xt, base


def _marker(mask, cx, floor):
    mask = mask.copy()
    mask[floor:, :] = False  # nothing below the x axis line (category labels)
    lo, hi = int(round(cx)) - HALF_WIN, int(round(cx)) + HALF_WIN + 1
    w = mask[:, lo:hi].sum(1)
    runs = _runs([int(r) for r in np.nonzero(w >= MIN_W)[0]])
    if not runs:
        return None
    merged = [runs[0]]
    for r in runs[1:]:  # a marker whose middle rows come out narrow (compression) is still one marker
        if r[0] - merged[-1][-1] <= MAX_GAP:
            merged[-1] = list(range(merged[-1][0], r[-1] + 1))
        else:
            merged.append(r)
    run = max(merged, key=len)
    cols = np.nonzero(mask[run[0]: run[-1] + 1, lo:hi].any(0))[0]
    return run[0], run[-1], lo + (cols.min() + cols.max()) / 2


def read(fig):
    img, scale = fig.render(DPI)
    cal, xt, base = _axis(img)
    if len(xt) < 2:
        raise ValueError("category ticks not found")
    minus, plus = xt[0], xt[-1]
    misfit_px = cal.residual / abs(cal.slope)
    unc = UNC_PX + misfit_px

    masks = {
        "batch 1": _black(img),
        "batch 2": colour_mask(img, (255, 0, 0), 90),
        "batch 3": colour_mask(img, (0, 0, 255), 90),
        "batch 4": colour_mask(img, (255, 0, 255), 90),
    }
    triangles = {"batch 3", "batch 4"}

    found = {}
    for batch, m in masks.items():
        for cat, cx in (("minus", minus), ("plus", plus)):
            mk = _marker(m, cx, base - 6)
            if mk is not None:
                found[(batch, cat)] = mk

    pts = {"- Lactate": [], "+ Lactate": []}
    blue_h = None
    if ("batch 3", "minus") in found:
        t, b, _ = found[("batch 3", "minus")]
        blue_h = b - t
    for (batch, cat), (top, bot, x) in sorted(found.items()):
        u = unc + (TRIANGLE_EXTRA if batch in triangles else 0.0)
        y = (top + bot) / 2
        if batch == "batch 3" and cat == "plus" and ("batch 4", "plus") in found:
            _, mb, _ = found[("batch 4", "plus")]
            if blue_h is not None and bot - top < blue_h - 2 and mb < bot:  # top hidden under magenta: centre from base
                y = bot - blue_h / 2
                u += OCCLUDED_EXTRA
        label = "- Lactate" if cat == "minus" else "+ Lactate"
        pts[label].append((batch, point(cal, y, u, fig.to_page(x, y, scale))))
    return {"groups": {lab: {"points": [p for _, p in sorted(v)], "countable": True} for lab, v in pts.items()}}
