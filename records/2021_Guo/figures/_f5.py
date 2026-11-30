"""Shared reading of Fig. 5C-J's raster scatter-bar panels (main text p. 10); F5C.py ... F5J.py give each panel's settings.

The figure is one embedded image at 300 dpi, rendered at its native resolution. Each panel has open black bars with one
marker per tissue drawn over them and SD error bars drawn over the markers: in C-F, red discs (5 kPa), blue squares
(15 kPa) and green triangles (30 kPa), 9 px, with black error bars, three bars at day 9 then three at day 16; in G-J,
blue discs of 10.5 px with red error bars, three bars (5, 15, 30 kPa). The y axis is calibrated from its drawn tick
marks (labels are part of the image). Bars are found from their side lines, the black columns that run up from the
x axis; the bar centre is the midpoint of its outer edges. Markers are fitted by shape (_util.fit_markers): error-bar
stems, caps and bar tops are drawn across many of them. A group is countable only when its markers stand alone: no
two fitted centres closer than MIN_GAP, no cluster of feasible centres wider than MAX_EXTENT (markers merged), and
every marker-coloured pixel explained by a fitted marker; otherwise it gives its bar only. A triangle is read at the
centre of its box; its centroid lies size/6 lower, which is added to its interval.
The bar mean is the top edge of the bar's top line (see bar_top); the error is the centre of the upper cap.
The same readings are returned once per evidence item that uses the group (labels "<item>: <group label>").
"""
import numpy as np

from _util import fit_markers, ink, neutral_ink, runs, unexplained, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
MAX_EXTENT = 8.0  # px: a wider cluster of feasible centres means markers merged (a marker under a cap can slide along
#                   it, widening its cluster to 7.5 px; overlap is also tested by centre distance and unexplained pixels)
MIN_FILL = 0.4  # share of a fitted shape that must be marker colour (a black stem drawn across a 9 px marker hides ~45 %)
CAP_LEN = (14, 40)  # px: length of an error cap (markers are shorter alone; brackets and lines longer)
HUE_MARGIN = 40  # a marker pixel's hue channel exceeds both others by this much
CORE_MARGIN = 90  # ... and a marker's core pixel by this much: only core pixels must be explained by a fitted marker
#                   (faint antialiased edges, hue margin 42-81, lie up to 1 px beyond a fitted marker under a line)


def masks(img, margin=HUE_MARGIN):
    """Pixels of each marker hue, including their antialiased edges and where they blend with a black line drawn
    across them: the hue's channel exceeds both others by margin (the figure's only colours are pure red, blue
    and (0, 128, 0) green; black, grey and white have no hue)."""
    i = img.astype(int)
    r, g, b = i[..., 0], i[..., 1], i[..., 2]
    return {"red": r - np.maximum(g, b) >= margin, "blue": b - np.maximum(r, g) >= margin,
            "green": g - np.maximum(r, b) >= margin}


def side_lines(line, axis_x, zero_y, min_run=15):
    """Column runs (first, last) right of the y axis whose black ink runs up at least min_run px from the x axis."""
    z = int(round(zero_y)) - 3
    cols = []
    for x in range(axis_x + 8, line.shape[1]):
        k = 0
        while z - k >= 0 and line[z - k, x]:
            k += 1
        if k >= min_run:
            cols.append(x)
    return runs(cols)


def bar_top(filled, lft, rgt, zero_y):
    """Rows (first, last) of the bar's top line: the topmost run of rows filled with ink (the black line, or a marker
    or error bar drawn over it; the bar inside is white) across >= 95 % of the span between the bar's outer edges,
    among rows no higher than the side lines reach (seams of up to 3 px bridged)."""
    z = int(round(zero_y)) - 3
    reach = 0
    for x in (lft, lft + 1, rgt - 1, rgt):
        k = 0
        while z - 1 - k >= 0 and filled[max(z - 4 - k, 0):z - k, x].any():
            k += 1
        reach = max(reach, k)
    fill = filled[:, lft:rgt + 1].mean(axis=1)
    rows = [y for y in range(max(z - reach - 2, 0), z) if fill[y] >= 0.95]
    if not rows:
        raise ValueError(f"no bar top between x={lft} and x={rgt}")
    return runs(rows)[0]


def upper_cap(err, filled, cx, top_row):
    """Row (px) of the centre of the upper error cap above the bar top: the topmost run of rows whose run of error-bar
    ink through the stem (cx +- 3) is CAP_LEN long and centred on the stem, and from which the stem (ink in one of
    columns cx-1..cx+1 on every row) runs down to the bar top."""
    c = int(round(cx))
    stem = filled[:, c - 1:c + 2].any(axis=1)
    y0 = top_row
    while y0 - 1 >= 0 and stem[y0 - 1]:
        y0 -= 1  # stem's top end
    rows = []
    for y in range(max(y0 - 1, 0), top_row):
        row = err[y]
        start = next((s for s in range(c - 3, c + 4) if row[s]), None)
        if start is None:
            continue
        a = start
        while a - 1 >= 0 and row[a - 1]:
            a -= 1
        b = start
        while b + 1 < len(row) and row[b + 1]:
            b += 1
        if CAP_LEN[0] <= b - a + 1 <= CAP_LEN[1] and abs((a + b) / 2 - cx) < 4:
            rows.append(y)
    if not rows:
        raise ValueError(f"no upper error cap above x={cx}")
    cap = runs(rows)[0]
    return (cap[0] + cap[1]) / 2, cap


def read_panel(fig, ticks_values, groups, items, err_colour):
    """ticks_values: y tick values top to bottom; groups: [(group id, label, colour, shape, size)] left to right;
    items: {item id: [group ids]}; err_colour: "black" or "red"."""
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(ticks_values), x_max_frac=0.3)
    cal = calibrate(list(zip(ticks, ticks_values)))
    cal_px = cal.residual / abs(cal.slope)
    zero_y = ticks[-1]
    m, core = masks(img), masks(img, CORE_MARGIN)
    white, line = ~ink(img), neutral_ink(img)
    sides = side_lines(line, axis_x, zero_y)
    if len(sides) != 2 * len(groups):
        raise ValueError(f"expected {2 * len(groups)} bar side lines, found {len(sides)}: {sides}")
    bars = [(sides[2 * i][0], sides[2 * i + 1][1]) for i in range(len(groups))]
    centres = [(a + b) / 2 for a, b in bars]
    half = min(np.diff(centres)) / 2 - 2
    err = line if err_colour == "black" else m["red"]
    per_group = {}
    for (gid, label, colour, shape, size), (lft, rgt), cx in zip(groups, bars, centres):
        top = bar_top(~white, lft, rgt, zero_y)
        cap_y, cap = upper_cap(err, ~white, cx, top[0])
        region = (int(cx - half), int(ticks[0]) - 5, int(cx + half), int(round(zero_y)) - 2)
        mine = m[colour]
        # anything drawn over a marker (error bars, bar lines, other colours) is not background
        found = fit_markers(mine | m["red"] if err_colour == "red" else mine, white, shape, size, region,
                           min_fill=MIN_FILL)
        left = unexplained(core[colour], found, shape, size, region)
        gap = min((np.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(found) for q in found[i + 1:]),
                  default=np.inf)
        countable = bool(found) and left == 0 and gap >= size - 1 and all(ext <= MAX_EXTENT for *_, ext in found)
        pts = []
        extra = size / 6 if shape == "triangle" else 0.0
        if countable:
            for x, y, hy, _ in found:
                unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px + hy
                v = cal.value(y)
                lo, hi = cal.interval(y, unc)
                if extra:  # the data value may sit at the centroid, size/6 below the box centre
                    lo = min(lo, cal.value(y + extra + unc))
                    hi = max(hi, cal.value(y + extra + unc))
                pts.append({"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": list(fig.to_page(x, y, scale))})
        unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px
        bar_y = top[0] - 0.5
        mv, ev = cal.value(bar_y), cal.value(cap_y)
        mlo, mhi = cal.interval(bar_y, unc)
        elo, ehi = cal.interval(cap_y, unc)
        per_group[gid] = (label, {"points": pts, "countable": countable,
                                  "bar": {"mean": [mv, min(mlo, mv), max(mhi, mv)],
                                          "error": [ev, min(elo, ev), max(ehi, ev)]},
                                  "_diag": {"found": len(found), "unexplained": left,
                                            "extents": [round(t[3], 2) for t in found], "bar": (lft, rgt),
                                            "min_gap": round(float(gap), 1), "top_rows": top, "cap_rows": cap,
                                            "line_centre": cal.value((top[0] + top[1]) / 2)}})
    out = {}
    for item, gids in items.items():
        for gid in gids:
            label, g = per_group[gid]
            out[f"{item}: {label}"] = {k: v for k, v in g.items() if k != "_diag"} | {
                "points": [dict(p) for p in g["points"]]}
    return {"groups": out}, per_group


CF_GROUPS = [  # Fig. 5C-F, left to right
    ("s5d9", "5 kPa, day 9", "red", "disc", 9.0),
    ("s15d9", "15 kPa, day 9", "blue", "square", 9.0),
    ("s30d9", "30 kPa, day 9", "green", "triangle", 9.0),
    ("s5d16", "5 kPa, day 16", "red", "disc", 9.0),
    ("s15d16", "15 kPa, day 16", "blue", "square", 9.0),
    ("s30d16", "30 kPa, day 16", "green", "triangle", 9.0),
]
HJ_GROUPS = [  # Fig. 5G-J, left to right
    ("p5d16", "5 kPa, day 16, 1.5 Hz pacing", "blue", "disc", 10.5),
    ("p15d16", "15 kPa, day 16, 1.5 Hz pacing", "blue", "disc", 10.5),
    ("p30d16", "30 kPa, day 16, 1.5 Hz pacing", "blue", "disc", 10.5),
]


def diagnose(read_panel_result):
    _, per_group = read_panel_result
    for gid, (label, g) in per_group.items():
        pts = [p["value"] for p in g["points"]]
        d = g["_diag"]
        print(gid, label, "countable" if g["countable"] else "NOT countable", d,
              "mean %.4g err %.4g" % (g["bar"]["mean"][0], g["bar"]["error"][0]),
              "| n=%d pts mean %.4g sd %.4g" % (len(pts), np.mean(pts), np.std(pts, ddof=1)) if len(pts) > 1 else "")
