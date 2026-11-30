"""Shared reading of Fig. 4F-H's raster scatter-bar panels (main text p. 9); F4F.py, F4G.py and F4H.py give each
panel's settings.

Each panel has three open black bars (left to right: 5, 15, 30 kPa) with one blue disc per tissue and a red SD error
bar drawn over the discs. The figure is an embedded image at 300 dpi, rendered at its native resolution. The y axis
(0-80 μN) is calibrated from its drawn tick marks (labels are part of the image); group centres are the x-axis tick
marks. Discs are fitted by shape (_util.fit_markers): the red stems and caps and the black bar tops are drawn across
several of them and many touch. A group whose feasible-centre cluster is wider than MAX_EXTENT px (discs overlapping
one another, so they do not stand alone) or that leaves blue pixels unexplained is not countable and gives its bar
only. Discs stand alone when no two fitted centres are closer than MIN_GAP, no cluster is wider than MAX_EXTENT and
every blue pixel lies in a fitted disc. The bar mean is the top edge of the bar's black top line (see bar_top);
the error is the centre of the red upper cap (where points are readable, cap minus mean equals the points' SD:
17.10 vs 17.22 and 6.67 vs 6.68 μN).
The same readings are returned once per evidence item that uses the group (labels "<item>: <group label>").
"""
import numpy as np

from _util import fit_markers, ink, neutral_ink, runs, unexplained, x_axis, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, colour_mask

DPI = 300
SIZE = 12.5  # px at 300 dpi: disc diameter (isolated discs: 13 px boxes, area 127-130 px)
MAX_EXTENT = 8.0  # px: a wider cluster of feasible centres means discs merged into one (a disc under a red cap can
#                   slide along the cap, which widens its cluster to 6.5 px); overlap is tested by centre distance
MIN_GAP = SIZE - 1.0  # px: discs whose centres are closer overlap one another and do not stand alone
LINE = 6  # px: thickness of a bar's top line where nothing covers it (G 30 kPa, H 30 kPa)
TICKS = [80, 60, 40, 20, 0]
HALF = 48  # px: half the spacing between group centres (117 px) less a margin; markers lie within it


def bar_top(line, cover, cx, zero_y):
    """Row (px) of the top edge of the bar's top line for the bar centred on column cx, and the px by which the
    true edge may lie above it.

    The bar's side lines are the columns within HALF of cx whose black ink reaches down to the x axis and whose ink
    (line or cover, seams of up to 3 px bridged) runs up at least 8 px. Discs hide much of the top line, so the line
    is found as the row with most black pixels across the span between the side lines (inside them), among rows no
    higher than the side lines reach; the rows next to it holding at least 60 % as many black pixels form the visible
    line. The bar's value is the line's top edge (the outline is drawn inside the bar: where the line is fully
    visible, G and H 30 kPa, its top edge equals the mean of the group's points, 50.68 vs 50.65 and 15.00 vs 14.98 μN,
    while its centre is 0.6-0.7 μN lower). When fewer than LINE rows are visible the true edge may lie up to
    LINE - visible rows higher, returned as `hidden`.
    """
    filled = line | cover
    z = int(round(zero_y)) - 3
    edges, reach = [], 0
    for x in range(int(cx - HALF), int(cx + HALF) + 1):
        col = filled[:z, x]
        k = 0  # run up from the axis, bridging seams of up to 3 px (antialiased pixels between a disc and a line)
        while z - 1 - k >= 0 and col[max(z - 4 - k, 0):z - k].any():
            k += 1
        # a side line is black at the axis end (markers do not reach the axis)
        if k >= 8 and line[z - 8:z, x].all():
            edges.append(x)
            reach = max(reach, k)
    left = [c for c in edges if c < cx - 20]
    right = [c for c in edges if c > cx + 20]
    if not left or not right:
        raise ValueError(f"no bar side lines near x={cx}")
    lft, rgt = min(left), max(right)
    black = line[:, lft + 8:rgt - 7].sum(axis=1)  # inside the side lines (5-6 px thick)
    lo_row = z - reach - 2
    best = lo_row + int(np.argmax(black[lo_row:z - 8]))
    a = best
    while black[a - 1] >= 0.6 * black[best]:
        a -= 1
    b = best
    while black[b + 1] >= 0.6 * black[best]:
        b += 1
    return a - 0.5, float(max(0, LINE - (b - a + 1))), (lft, rgt), (a, b, int(black[best]))


def red_cap(red, cx, min_len=25):
    """Row (px) of the centre of the red upper error cap above column cx: the topmost run of rows whose red run
    through the stem (cx +- 3) is at least min_len px long and centred on the stem."""
    c = int(round(cx))
    rows = []
    for y in range(red.shape[0]):
        row = red[y]
        start = next((s for s in range(c - 3, c + 4) if row[s]), None)
        if start is None:
            continue
        a = start
        while a - 1 >= 0 and row[a - 1]:
            a -= 1
        b = start
        while b + 1 < len(row) and row[b + 1]:
            b += 1
        if b - a + 1 >= min_len and abs((a + b) / 2 - cx) < 6:
            rows.append(y)
    if not rows:
        raise ValueError(f"no red error cap above x={cx}")
    cap = runs(rows)[0]
    return (cap[0] + cap[1]) / 2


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
        left = unexplained(blue, found, "disc", SIZE, region)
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
        # the true edge lies between bar_y - hidden and bar_y (rows grow downward)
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
