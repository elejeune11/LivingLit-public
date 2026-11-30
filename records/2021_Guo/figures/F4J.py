"""Fig. 4J (main text p. 9): beat rate (Hz) of spontaneously beating μHM on 5, 15 and 30 kPa substrates at days 1, 9
and 16; raster scatter-bar chart (embedded image at 300 dpi), rendered at its native resolution.

Nine open black bars (left to right: day 1, day 9, day 16; within each day 5, 15, 30 kPa) with one marker per tissue
(red discs 5 kPa, blue squares 15 kPa, green triangles 30 kPa, 11 px) and a black SD error bar drawn over the markers
(legend: "Error bars: SD"; no n printed for J). The y axis (0-2.5 Hz) is calibrated from its six drawn tick marks.
Bars are found from their side lines, which reach the x axis.

Countable: beat rates are printed at 0.1 Hz steps, so markers sharing a value sit side by side in rows. A group is
countable only when every marker-coloured blob inside its column window is no larger than one marker (SIZE + 2 px,
after the black stem splits a marker); a wider blob is several markers merged. In this panel every group has such
merged rows, so every group gives its bar only (countable false).

Bar mean: the top edge of the bar's top line (the outline is drawn inside the bar; for Fig. 4G/H of this paper that
edge equalled the mean of readable points). Markers cover parts of the top line, so the edge is bounded: it lies at or
below the first row under the side-line tops with no white pixel across the bar (a), and no lower than the first row
that is black across >= 90 % of the bar, nor so low that LINE_MIN solid rows no longer fit in the white-free run (b).
The mean is the middle of [a, b], its interval spans both ends plus the raster and calibration uncertainty.
Error: centre of the upper error cap, the topmost black run through the stem LEN_CAP px long and centred on it
(asterisks are shorter, brackets longer); when markers hide some of its CAP rows, the hidden rows widen the interval.
The same readings are returned once per evidence item that uses the group (labels "<item>: <group label>").
"""
import numpy as np

from _util import neutral_ink, runs, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate

DPI = 300
TICKS = [2.5, 2.0, 1.5, 1.0, 0.5, 0.0]
SIZE = 11  # px: one marker's box (isolated discs, squares and triangles: 9-11 px)
WINDOW = 30  # px: half the column window of a group (bars are 64 px apart, 42 px wide)
LINE_MIN = 5  # px: solid rows of a bar's top line (6 with an antialiased row)
CAP = 4  # px: rows of an error cap where nothing covers it
LEN_CAP = (18, 30)  # px: length of an error cap (asterisks 13-15 px, brackets > 40 px)

GROUPS = [
    ("s5d1", "5 kPa, day 1"), ("s15d1", "15 kPa, day 1"), ("s30d1", "30 kPa, day 1"),
    ("s5d9", "5 kPa, day 9"), ("s15d9", "15 kPa, day 9"), ("s30d9", "30 kPa, day 9"),
    ("s5d16", "5 kPa, day 16"), ("s15d16", "15 kPa, day 16"), ("s30d16", "30 kPa, day 16"),
]
ITEMS = {
    "F4J_15_d9vd1": ["s15d9", "s15d1"],
    "F4J_15_d16vd9": ["s15d16", "s15d9"],
    "F4J_5_overtime": ["s5d1", "s5d9", "s5d16"],
    "F4J_30_overtime": ["s30d1", "s30d9", "s30d16"],
    "F4J_d1_30v5": ["s30d1", "s5d1"],
    "F4J_d1_30v15": ["s30d1", "s15d1"],
    "F4J_d9_30v5": ["s30d9", "s5d9"],
    "F4J_d9_30v15": ["s30d9", "s15d9"],
    "F4J_d16_30v15": ["s30d16", "s15d16"],
}


def bars(dark, axis_x, z):
    """(left, right) outer columns of each bar: pairs of side lines that are dark over the 8 rows above the axis."""
    cols = [x for x in range(axis_x + 5, dark.shape[1]) if dark[z - 8:z, x].all()]
    sides = runs(cols)
    if len(sides) != 2 * len(GROUPS):
        raise ValueError(f"expected {2 * len(GROUPS)} bar side lines, found {len(sides)}")
    return [(sides[i][0], sides[i + 1][1]) for i in range(0, len(sides), 2)]


def bar_top(line, white, lft, rgt, z):
    """First and last feasible row of the top edge of the bar's top line (see module docstring)."""
    def top_of_side(x):
        y = z - 1
        while not white[y - 1, x]:
            y -= 1
        return y
    t = min(top_of_side(lft + 1), top_of_side(rgt - 1))
    nowhite = ~white[:, lft:rgt + 1].any(axis=1)
    a = t
    while not nowhite[a]:
        a += 1
    b = a
    while nowhite[b + 1]:
        b += 1
    full = [y for y in range(a, b + 1) if line[y, lft:rgt + 1].mean() >= 0.9]
    hi = min([b - LINE_MIN + 1] + full[:1])
    if hi < a:
        raise ValueError(f"no top line for the bar at {lft}-{rgt}")
    return a, hi


def upper_cap(line, cx, y_max):
    """Centre row of the upper error cap above row y_max, and the rows of it that may be hidden."""
    c = int(round(cx))
    rows = []
    for y in range(y_max):
        start = next((s for s in (c, c - 1, c + 1) if line[y, s]), None)
        if start is None:
            continue
        a = start
        while line[y, a - 1]:
            a -= 1
        b = start
        while line[y, b + 1]:
            b += 1
        if LEN_CAP[0] <= b - a + 1 <= LEN_CAP[1] and abs((a + b) / 2 - cx) < 4:
            rows.append(y)
    if not rows:
        raise ValueError(f"no upper error cap above x={cx}")
    r0, r1 = runs(rows)[0]
    return (r0 + r1) / 2, max(0, CAP - (r1 - r0 + 1))


def read_panel(fig):
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(TICKS))
    cal = calibrate(list(zip(ticks, TICKS)))
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    i = img.astype(int)
    dark = i.max(axis=2) < 90
    white = i.min(axis=2) > 200
    colour = ((i.max(axis=2) - i.min(axis=2)) >= 60) & ~white
    line = neutral_ink(img)
    z = int(round(ticks[-1])) - 3
    found = bars(dark, axis_x, z)
    per_group = {}
    for (gid, label), (lft, rgt) in zip(GROUPS, found):
        cx = (lft + rgt) / 2
        x0, x1 = cx - WINDOW, cx + WINDOW
        inside = [b for b in blobs(colour, min_area=10)
                  if b["box"][0] >= x0 and b["box"][0] + b["box"][2] <= x1 and b["box"][1] < z]
        widest = max((max(b["box"][2], b["box"][3]) for b in inside), default=0)
        countable = bool(inside) and widest <= SIZE + 2
        if countable:
            raise ValueError(f"{label}: markers stand alone; this script reads bars only and must be extended")
        a, hi = bar_top(line, white, lft, rgt, z)
        mid = (a + hi) / 2 - 0.5
        m = cal.value(mid)
        mlo, mhi = sorted([cal.value(a - 0.5 - unc), cal.value(hi - 0.5 + unc)])
        cap_y, hidden = upper_cap(line, cx, a)
        e = cal.value(cap_y)
        elo, ehi = cal.interval(cap_y, unc + hidden / 2)
        per_group[gid] = (label, {"points": [], "countable": False,
                                  "bar": {"mean": [m, min(mlo, m), max(mhi, m)],
                                          "error": [e, min(elo, e), max(ehi, e)]},
                                  "_diag": {"bar": (lft, rgt), "top_rows": (a, hi), "cap_y": cap_y,
                                            "cap_hidden": hidden, "widest_blob": widest,
                                            "blobs": len(inside)}})
    return per_group


def read(fig):
    per_group = read_panel(fig)
    out = {}
    for item, gids in ITEMS.items():
        for gid in gids:
            label, g = per_group[gid]
            out[f"{item}: {label}"] = {k: v for k, v in g.items() if k != "_diag"}
    return {"groups": out}
