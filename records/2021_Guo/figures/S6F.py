"""Fig. S6F (SI p. 9): experimental TFM stress distribution (Pa) on shaft vs knob regions; raster image.

Two open bars (left to right: Shaft, Knobs) with blue disc markers (one per measurement) and red SD error bars
(legend: "Error bar: SD"). The y axis is calibrated from its drawn tick marks (labels 0-4 are part of the image).
Group centres are the red error-bar stems. Markers are fitted by shape (see _util.fit_markers) because in the
Knobs group the red stem runs through one marker and the red lower cap through another, splitting their blue
pixels into fragments; red lines and red/blue blends count as possible marker interior, white and black (bar
outlines run past the shaft markers) do not. Every blue pixel
in a group's region must lie inside a fitted marker and every cluster of feasible centres must be narrower than
MAX_EXTENT, or the group gives its bar only (countable false).
Bar mean = centre of the bar's top outline; error = centre of the upper red cap.
"""
from _util import fit_markers, ink, runs, unexplained, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, colour_mask

DPI = 300
TICK_VALUES = [4, 3, 2, 1, 0]  # printed tick labels, top to bottom
GROUPS = ["Shaft", "Knobs"]  # left to right
SIZE = 11.0  # px at 300 dpi: isolated markers' boxes are 10-12 px
MAX_EXTENT = 5.0  # px: a wider cluster of feasible centres means markers overlap
HALF = 45  # px: half-width of a group's region (groups are ~135 px apart)


def read(fig):
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(TICK_VALUES))
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    cal_px = cal.residual / abs(cal.slope)
    zero_y = ticks[-1]

    blue = colour_mask(img, (0, 0, 255), 80)
    red = colour_mask(img, (255, 0, 0), 90)
    black = img.astype(int).max(axis=2) < 90
    # pixels no marker interior may hold: background and black lines (bar outlines run past the shaft markers);
    # red lines and red/blue blends are allowed (the knob stem and lower cap are drawn over markers)
    forbidden = ~ink(img) | black
    stems = [(a + b) / 2 for a, b in runs([i for i, c in enumerate(red.sum(axis=0)) if c >= 25])]
    if len(stems) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} error-bar stems, found {len(stems)}")

    groups = {}
    for label, cx in zip(GROUPS, stems):
        region = (int(cx - HALF), int(ticks[0]) - 10, int(cx + HALF), int(zero_y) - 2)
        found = fit_markers(blue, forbidden, "disc", SIZE, region, min_fill=0.3)
        left = unexplained(blue, found, "disc", SIZE, region)
        countable = bool(found) and left == 0 and all(ext <= MAX_EXTENT for *_, ext in found)
        pts = []
        if countable:
            for x, y, half, _ in found:
                unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px + half
                v = cal.value(y)
                lo, hi = cal.interval(y, unc)
                pts.append({"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": list(fig.to_page(x, y, scale))})
        # upper error cap: topmost red horizontal run near the centre
        cap_rows = [i for i, c in enumerate(red[:, int(cx - 22):int(cx + 22)].sum(axis=1)) if c >= 15]
        cap = runs(cap_rows)[0]
        cap_y = (cap[0] + cap[1]) / 2
        # bar top: first dark row spanning the bar below the upper cap (the significance bracket lies above every
        # cap), away from the stem; markers hide part of it, so 25 of 60 columns suffice
        band = black[:, int(cx - 40):int(cx + 40)].copy()
        band[:, 40 - 10:40 + 10] = False
        rows = [i for i, c in enumerate(band.sum(axis=1)) if c >= 25 and cap[1] < i < zero_y - 3]
        top = runs(rows)[0]
        mean_y = (top[0] + top[1]) / 2
        unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px
        m, e = cal.value(mean_y), cal.value(cap_y)
        mlo, mhi = cal.interval(mean_y, unc)
        elo, ehi = cal.interval(cap_y, unc)
        groups[label] = {"points": pts, "countable": countable,
                         "bar": {"mean": [m, min(mlo, m), max(mhi, m)], "error": [e, min(elo, e), max(ehi, e)]}}
    return {"groups": groups}
