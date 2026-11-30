"""Shared reading of Fig. S4's raster scatter-bar panels (SI p. 7); S4A.py and S4C.py give each panel's settings.

Each panel has three bars (left to right: unmodified PDMS D9-detached, PDMS-APTES D16-detached, PDMS-APTES-GA
D16-attached) with one marker per tissue: black circles, blue squares, red circles. The y axis is calibrated from
its drawn tick marks (labels are part of the image); group centres are the x-axis tick marks. Markers are fitted
by shape (see _util.fit_markers): black error-bar lines are drawn over several of them and some touch. A group
whose feasible-centre cluster is wider than MAX_EXTENT px (markers overlapping one another) is not countable and
gives its bar only. The bar mean is the centre of the bar's top line; error is the centre of the upper cap.
The same readings are returned once per evidence item that uses the group (labels "<item>: <group label>").
"""
import numpy as np

from _util import bar_top_and_cap, fit_markers, ink, neutral_ink, unexplained, x_axis, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, colour_mask

DPI = 300
SIZE = 11.5  # px at 300 dpi: marker width (isolated markers' boxes are 11-12 px)
MAX_EXTENT = 6.0  # px: a wider cluster of feasible centres means markers overlap
GROUPS = [  # left to right: (group id, label, marker colour, marker shape)
    ("u9", "Unmodified PDMS (D9-Detached)", "black", "disc"),
    ("ap16", "PDMS-APTES (D16-Detached)", "blue", "square"),
    ("ga16", "PDMS-APTES-GA (D16-Attached)", "red", "disc"),
]


def read_panel(fig, tick_values, items, cap_gap=None):
    """items: {item id: [group ids]}; cap_gap: {group id: px} seams to bridge in that group's error cap."""
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(tick_values))
    cal = calibrate(list(zip(ticks, tick_values)))
    cal_px = cal.residual / abs(cal.slope)
    centres = x_axis(img, axis_x, ticks[-1])
    if len(centres) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} x ticks, found {len(centres)}")
    i = img.astype(int)
    masks = {"black": i.max(axis=2) < 90, "blue": colour_mask(img, (0, 0, 255), 80),
             "red": colour_mask(img, (255, 0, 0), 80)}
    white, line = ~ink(img), neutral_ink(img)
    cover = masks["blue"] | masks["red"]
    per_group = {}
    for (gid, label, colour, shape), cx in zip(GROUPS, centres):
        region = (int(cx - 48), int(ticks[0]), int(cx + 48), int(ticks[-1]) - 2)
        found = fit_markers(masks[colour], white, shape, SIZE, region)
        left = 0 if colour == "black" else unexplained(masks[colour], found, shape, SIZE, region)
        countable = bool(found) and left == 0 and all(ext <= MAX_EXTENT for *_, ext in found)
        pts = []
        if countable:
            for x, y, half, _ in found:
                unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px + half
                v = cal.value(y)
                lo, hi = cal.interval(y, unc)
                pts.append({"value": v, "lo": min(lo, v), "hi": max(hi, v),
                            "at": list(fig.to_page(x, y, scale))})
        bar_y, cap_y, *_ = bar_top_and_cap(line, cx, ticks[-1], ticks[0], cover=cover,
                                           gap=(cap_gap or {}).get(gid, 0))
        unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px
        m, e = cal.value(bar_y), cal.value(cap_y)
        mlo, mhi = cal.interval(bar_y, unc)
        elo, ehi = cal.interval(cap_y, unc)
        per_group[gid] = (label, {"points": pts, "countable": countable,
                                  "bar": {"mean": [m, min(mlo, m), max(mhi, m)],
                                          "error": [e, min(elo, e), max(ehi, e)]}})
    out = {}
    for item, gids in items.items():
        for gid in gids:
            label, g = per_group[gid]
            out[f"{item}: {label}"] = {**g, "points": [dict(p) for p in g["points"]]}
    return {"groups": out}
