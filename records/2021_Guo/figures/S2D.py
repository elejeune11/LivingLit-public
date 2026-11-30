"""Fig. S2D (SI p. 4): hFN 7.1 fluorescence at 20 ug/mL FN on four surfaces; raster image.

Blue markers (one per sample) over open bars with red error bars. The y axis
(RFU) is calibrated from its drawn tick marks (labels 0-400 are part of the
image). Markers are found as blue blobs with a tight colour tolerance: two
squares of the unmodified-PDMS group share one blended corner pixel at looser
tolerances; at this one every marker is its own blob with uniform area.
A marker's value is the centre of its blob's bounding box (triangles too).
Bar mean = centre of the bar's top outline; error = centre of the upper red cap.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 300
TICK_VALUES = [400, 300, 200, 100, 0]  # printed tick labels, top to bottom
GROUPS = ["TC", "Unmodified PDMS", "PDMS-APTES", "PDMS-APTES-GA"]  # left to right
HALF = 45  # px: half the spacing between group centres is ~71


def _runs(idx):
    """Consecutive runs of integer indices, as (first, last)."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out


def read(fig):
    img, scale = fig.render(DPI)
    black = (img.astype(int).max(axis=2) < 90)
    # y axis: the darkest column; ticks are short dark runs just left of it
    axis_x = int(np.argmax(black.sum(axis=0)))
    strip = black[:, axis_x - 12:axis_x - 3].sum(axis=1)
    ticks = [(a + b) / 2 for a, b in _runs([i for i, c in enumerate(strip) if c >= 6])]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    zero_y = ticks[-1]

    blue = blobs(colour_mask(img, (0, 0, 255), 25), min_area=3)
    red = colour_mask(img, (255, 0, 0), 90)
    # group centres: red error-bar stems (columns with the longest red runs)
    stem_cols = red.sum(axis=0)
    centres = [(a + b) / 2 for a, b in _runs([i for i, c in enumerate(stem_cols) if c >= 25])]
    if len(centres) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} error-bar stems, found {len(centres)}")

    groups = {}
    for label, cx in zip(GROUPS, centres):
        pts = []
        for o in sorted((o for o in blue if abs(o["x"] - cx) < HALF), key=lambda o: o["y"]):
            bx, by, bw, bh = o["box"]
            px, py = bx + (bw - 1) / 2, by + (bh - 1) / 2
            pts.append(point(cal, py, unc, fig.to_page(px, py, scale)))
        # upper error cap: topmost red horizontal run near the centre
        cap_rows = [i for i, c in enumerate(red[:, int(cx - 22):int(cx + 22)].sum(axis=1)) if c >= 15]
        cap = _runs(cap_rows)[0]
        cap_y = (cap[0] + cap[1]) / 2
        # bar top: first dark row spanning the bar below the upper cap (the p-value line lies above every cap),
        # away from the stem; blue markers hide part of it, so 25 of 60 columns suffice
        band = black[:, int(cx - 40):int(cx + 40)].copy()
        band[:, 40 - 10:40 + 10] = False
        rows = [i for i, c in enumerate(band.sum(axis=1)) if c >= 25 and cap[1] < i < zero_y - 3]
        top = _runs(rows)[0]
        mean_y = (top[0] + top[1]) / 2
        m, e = cal.value(mean_y), cal.value(cap_y)
        mlo, mhi = cal.interval(mean_y, unc)
        elo, ehi = cal.interval(cap_y, unc)
        groups[label] = {"points": pts, "countable": True,
                         "bar": {"mean": [m, min(mlo, m), max(mhi, m)], "error": [e, min(elo, e), max(ehi, e)]}}
    return {"groups": groups}
