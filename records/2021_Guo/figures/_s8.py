"""Shared reading of Fig. S8B-D's raster scatter-bar panels (SI p. 12); S8B.py, S8C.py and S8D.py give each panel's
settings.

The figure is one embedded image at 300 dpi (six horizontal strips), rendered at its native resolution. Each panel
has three open black bars (left to right: 5, 15, 30 kPa) with one blue disc per tissue and a red SD error bar
(legend) drawn over the discs; black significance brackets sit above some bars. The y axis (0-200 Pa) is calibrated
from its drawn tick marks (labels are part of the image); group centres are the x-axis tick marks.

The panels are drawn like Fig. 4F-H, so the method is _f4's: discs are fitted by shape (_util.fit_markers) because the
red stems and caps and the black bar tops are drawn across several of them and many touch. A group is countable only
when its discs stand alone: every fitted cluster is at most MAX_EXTENT px wide, no two centres are closer than
MIN_GAP, and every blue pixel lies in a fitted disc; otherwise it gives its bar only (countable false). The bar mean
is the top edge of the bar's black top line and the error the centre of the red upper cap (_f4.red_cap).
A disc on a red stem slides along it: its cluster's y half-extent widens its interval and the blue pixels it
explains (unexplained).
Differences from _f4: the discs are smaller (SIZE), the groups closer together (HALF) and the axis runs 0-200.
The same readings are returned once per evidence item that uses the group (labels "<item>: <group label>").
"""
import numpy as np

from _f4 import red_cap
from _util import fit_markers, ink, neutral_ink, x_axis, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, colour_mask

DPI = 300
SIZE = 11.5  # px at 300 dpi: disc diameter (isolated blue blobs 104-108 px area, i.e. 11.5-11.7 px across)
MAX_EXTENT = 8.0  # px: a wider cluster of feasible centres means discs merged into one (as _f4)
MIN_GAP = SIZE - 1.0  # px: discs whose centres are closer overlap one another and do not stand alone
LINE = 6  # px: thickness of a bar's top line where nothing covers it
TICKS = [200, 150, 100, 50, 0]
HALF = 45  # px: half the spacing between group centres (109-110 px) less a margin; markers lie within it


def unexplained(colour, markers, region, margin=1.5):
    """Marker-colour pixels in region not inside any fitted disc: count. A disc on a red stem can slide along it, so
    its feasible centres span a vertical segment (the cluster's y half-extent); a pixel is explained when it lies
    within SIZE / 2 + margin of that segment (_util.unexplained uses the cluster's mean centre only)."""
    x0, y0, x1, y1 = region
    ys, xs = np.nonzero(colour[y0:y1 + 1, x0:x1 + 1])
    ys, xs = ys + y0, xs + x0
    left = np.ones(len(xs), bool)
    r = SIZE / 2 + margin
    for mx, my, half, _ in markers:
        dy = np.maximum(np.abs(ys - my) - half, 0)
        left &= (xs - mx) ** 2 + dy ** 2 > r ** 2
    return int(left.sum())


def bar_top(line, cover, cx, zero_y):
    """Row (px) of the top edge of the bar's top line for the bar centred on column cx, and the px by which the
    true edge may lie above it (as _f4.bar_top, with this figure's HALF)."""
    filled = line | cover
    z = int(round(zero_y)) - 3
    edges, reach = [], 0
    for x in range(int(cx - HALF), int(cx + HALF) + 1):
        col = filled[:z, x]
        k = 0
        while z - 1 - k >= 0 and col[max(z - 4 - k, 0):z - k].any():
            k += 1
        if k >= 8 and line[z - 8:z, x].all():
            edges.append(x)
            reach = max(reach, k)
    left = [c for c in edges if c < cx - 20]
    right = [c for c in edges if c > cx + 20]
    if not left or not right:
        raise ValueError(f"no bar side lines near x={cx}")
    lft, rgt = min(left), max(right)
    black = line[:, lft + 8:rgt - 7].sum(axis=1)
    lo_row = z - reach - 2
    best = lo_row + int(np.argmax(black[lo_row:z - 8]))
    a = best
    while black[a - 1] >= 0.6 * black[best]:
        a -= 1
    b = best
    while black[b + 1] >= 0.6 * black[best]:
        b += 1
    return a - 0.5, float(max(0, LINE - (b - a + 1))), (lft, rgt), (a, b, int(black[best]))


def read_panel(fig, groups, items):
    """groups: [(group id, label)] left to right; items: {item id: [group ids]}."""
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(TICKS))
    cal = calibrate(list(zip(ticks, TICKS)))
    cal_px = cal.residual / abs(cal.slope)
    centres = x_axis(img, axis_x, ticks[-1])
    if len(centres) != len(groups):
        raise ValueError(f"expected {len(groups)} x ticks, found {len(centres)}")
    blue = colour_mask(img, (0, 0, 255), 80)
    red = colour_mask(img, (255, 0, 0), 80)
    white, line = ~ink(img), neutral_ink(img)
    per_group = {}
    for (gid, label), cx in zip(groups, centres):
        region = (int(cx - HALF), int(ticks[0]), int(cx + HALF), int(ticks[-1]) - 2)
        found = fit_markers(blue | red, white, "disc", SIZE, region)  # red bars are drawn over discs
        left = unexplained(blue, found, region)
        gap = min((np.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(found) for q in found[i + 1:]),
                  default=np.inf)
        countable = bool(found) and left == 0 and gap >= MIN_GAP and all(ext <= MAX_EXTENT for *_, ext in found)
        pts = []
        if countable:
            for x, y, half, _ in found:
                unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px + half
                v = cal.value(y)
                lo, hi = cal.interval(y, unc)
                pts.append({"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": list(fig.to_page(x, y, scale))})
        bar_y, hidden, span, topdiag = bar_top(line, blue | red, cx, ticks[-1])
        cap_y = red_cap(red, cx)
        unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px
        m, e = cal.value(bar_y), cal.value(cap_y)
        mlo, mhi = sorted([cal.value(bar_y + unc), cal.value(bar_y - hidden - unc)])
        elo, ehi = cal.interval(cap_y, unc)
        per_group[gid] = (label, {"points": pts, "countable": countable,
                                  "bar": {"mean": [m, min(mlo, m), max(mhi, m)],
                                          "error": [e, min(elo, e), max(ehi, e)]},
                                  "_diag": {"found": len(found), "unexplained": left,
                                            "extents": [round(t[3], 2) for t in found],
                                            "bar_span": span, "min_gap": round(float(gap), 1),
                                            "top_rows": topdiag, "cap_y": cap_y}})
    out = {}
    for item, gids in items.items():
        for gid in gids:
            label, g = per_group[gid]
            out[f"{item}: {label}"] = {k: v for k, v in g.items() if k != "_diag"} | {
                "points": [dict(p) for p in g["points"]]}
    return {"groups": out}, per_group
