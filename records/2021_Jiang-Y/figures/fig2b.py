"""Fig. 2B (page 7): ten human angiogenesis-array panels (pg/ml), DP / hiPSC-CMs / BCP, n = 4 each.

The figure is one raster image embedded at 300 dpi. The crop holds panel B only: two rows of five
sub-panels, each with its own y axis. Order (left to right): VEGF, Angiogenin, Angiopoietin-2, HGF, Leptin;
bFGF, PDGF-BB, PlGF, EGF, HB-EGF. In each sub-panel the columns are DP (red circles), hiPSC-CMs (green
squares, 8 x 8 px) and BCP (blue triangles, 8 px wide, 9 px tall), each with a black mean line and an
error bar (2-3 px stem, 3 x 20 px caps) in the group's colour. Only hiPSC-CMs (CM) and BCP are read: the
record's items compare BCP with CM.

Calibration: each sub-panel's y-axis line is a vertical black run >= 200 px; its tick marks are the
black runs in the 6 px left of the line, matched bottom-up to the printed tick labels (TICKS).
Columns: the three x-axis tick marks under the sub-panel's x-axis line.
Markers: within 20 px of a column centre, the rows of the group's colour whose run is 6-12 px wide (wider
than a 2-3 px stem, narrower than a 20 px cap; up to 12 so a marker touching the stem still counts) are
grouped into bodies. Squares: two bodies with the same columns separated only by a black mean line or a
cap, whose joined span is one square tall, are one square cut by that line. A square is whole when its
inner rows are 7-12 px wide and the rows just above and below it hold no ink (stem columns aside) with a
height of 8-10 rows (as rendered); when one edge rests against a line or cap it may lie one row inside
it, so 7-10 rows is accepted and the interval grows by 1 px; a square with both edges against ink is not
whole. Centre = box centre. Triangles: the body (rows >= 6 px wide) is 3-5 rows tall and ends in a base
>= 7 px wide; centre = base - 4 px (half the 9-row marker); intervals grow by 1 px (a base resting on a
cap may read one row low). A column is countable only when every body is whole and there are N bodies
(the printed n): a marker cut by the mean line with an edge hidden, merged with another marker, or half
under a cap leaves a fragment or breaks a shape, and then the column gives no points.
Means: the black run through the column centre >= 25 px wide (above the x axis). Errors: the lowest
coloured cap row-group (>= 15 px wide) above the mean line, read only when it is clear of the mean line.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, point

DPI = 300
N = 4                                     # "Four independent experiments" (legend)
PANELS = ["VEGF", "Angiogenin", "Angiopoietin2", "HGF", "Leptin", "bFGF", "PDGFBB", "PlGF", "EGF", "HBEGF"]
TICKS = {                                 # printed y tick labels, bottom to top
    "VEGF": [0, 1000, 2000, 3000, 4000, 5000],
    "Angiogenin": [0, 500, 1000, 1500],
    "Angiopoietin2": [0, 5, 10, 15, 20],
    "HGF": [0, 10, 20, 30, 40],
    "Leptin": [0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
    "bFGF": [0, 2, 4, 6, 8, 10],
    "PDGFBB": [0.0, 0.5, 1.0, 1.5],
    "PlGF": [0, 20, 40, 60, 80],
    "EGF": [0, 1, 2, 3, 4, 5],
    "HBEGF": [0.0, 0.5, 1.0, 1.5],
}
COLUMNS = ["DP", "CM", "BCP"]             # x ticks, left to right
MARKER = {"CM": "square", "BCP": "triangle"}
HALF = 20                                # px either side of a column centre searched for markers


def _runs(v):
    """[(start, end)] of True runs in a 1-D boolean array (end inclusive)."""
    out, s = [], None
    for i, b in enumerate(v):
        if b and s is None:
            s = i
        elif not b and s is not None:
            out.append((s, i - 1))
            s = None
    if s is not None:
        out.append((s, len(v) - 1))
    return out


def _width_at(mask, y, c):
    """Length of the run of mask in row y that contains column c (0 if c is not set)."""
    if not mask[y, c]:
        return 0
    a = c
    while a > 0 and mask[y, a - 1]:
        a -= 1
    b = c
    while b + 1 < mask.shape[1] and mask[y, b + 1]:
        b += 1
    return b - a + 1


def _axes(black):
    """Sub-panel y-axis lines as (left x, top y, bottom y), ordered top row then bottom row, left to right."""
    found = []
    for x in range(black.shape[1]):
        for s, e in _runs(black[:, x]):
            if e - s >= 200:
                found.append((x, s, e))
    found.sort(key=lambda t: (t[1] >= black.shape[0] / 2, t[0]))   # by row of sub-panels, then x
    lines = []
    for x, s, e in found:
        if lines and x - lines[-1][-1][0] <= 1 and abs(s - lines[-1][-1][1]) <= 3:
            lines[-1].append((x, s, e))
        else:
            lines.append([(x, s, e)])
    lines = [(g[0][0], g[0][1], g[0][2], len(g)) for g in lines if len(g) >= 3]
    top = sorted(l for l in lines if l[1] < black.shape[0] / 2)
    bottom = sorted(l for l in lines if l[1] >= black.shape[0] / 2)
    return top + bottom


def _bodies(mask, cx, y_top, y_bottom):
    """Marker bodies near column cx: groups of consecutive rows whose 6-12 px runs overlap."""
    rows = []
    for y in range(y_top, y_bottom):
        for s, e in _runs(mask[y, cx - HALF:cx + HALF + 1]):
            if 6 <= e - s + 1 <= 12:
                rows.append((y, s + cx - HALF, e + cx - HALF))
    bodies = []
    for y, s, e in rows:
        for b in bodies:
            ly, ls, le = b[-1]
            if y == ly + 1 and s <= le and e >= ls:
                b.append((y, s, e))
                break
        else:
            bodies.append([(y, s, e)])
    return bodies


def _join_cut(bodies, occluder):
    """Join two bodies of one square cut by a line: same columns, the rows between them all occluder rows
    (a black mean line or a cap), and both edges visible so the joined span is one square tall (7-9 rows)."""
    bodies = sorted(bodies, key=lambda b: b[0][0])
    out = []
    for b in bodies:
        if out:
            p = out[-1]
            ps, pe = min(r[1] for r in p), max(r[2] for r in p)
            bs, be = min(r[1] for r in b), max(r[2] for r in b)
            gap = range(p[-1][0] + 1, b[0][0])
            if (len(gap) >= 1 and abs(ps - bs) <= 1 and abs(pe - be) <= 1
                    and all(occluder(y, (bs + be) // 2) for y in gap)
                    and 7 <= b[-1][0] - p[0][0] + 1 <= 9):
                out[-1] = p + [(y, max(ps, bs), min(pe, be)) for y in gap] + b
                continue
        out.append(b)
    return out


def read(fig):
    img, scale = fig.render(DPI)
    a = img.astype(int)
    colourful = (a.max(2) - a.min(2)) > 80
    black = (a.max(2) < 110) & ~colourful
    colour = {
        "CM": colourful & (a[:, :, 1] > a[:, :, 0] + 40) & (a[:, :, 1] > a[:, :, 2] + 40),
        "BCP": colourful & (a[:, :, 2] > a[:, :, 0] + 60) & (a[:, :, 2] > a[:, :, 1] + 40),
    }
    axes = _axes(black)
    if len(axes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {len(axes)}")

    def at(px, py):
        return fig.to_page(px + 0.5, py + 0.5, scale)

    groups = {}
    for name, (ax, top, bottom, thick) in zip(PANELS, axes):
        # x-axis line: rows near the y axis's bottom that are at least half as dark, over the 200 px right of
        # the y axis, as the darkest such row (the line is anti-aliased; markers at zero cover parts of it)
        near = range(bottom - 8, min(bottom + 8, black.shape[0]))
        dark = {y: int(black[y, ax + thick:ax + thick + 200].sum()) for y in near}
        xrows = [y for y in near if dark[y] >= 0.5 * max(dark.values())]
        axis_y0, axis_y1 = min(xrows), max(xrows)
        ticks = [(s + e) / 2 for s, e in _runs(black[:, ax - 6:ax].sum(1) >= 4) if top - 3 <= s and e <= max(bottom, axis_y1) + 2]
        if len(ticks) != len(TICKS[name]):
            raise ValueError(f"{name}: expected {len(TICKS[name])} y ticks, found {len(ticks)}")
        ticks.sort(reverse=True)
        cal = calibrate(list(zip(ticks, [float(v) for v in TICKS[name]])))
        unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
        ink = black | colourful                          # markers at zero lie over the line and the DP tick
        line = ink[axis_y0:axis_y1 + 1].any(0)          # the x-axis line's extent: its run from the y axis
        x_end = ax + thick
        while x_end + 1 < black.shape[1] and line[x_end + 1]:
            x_end += 1
        band = ink[axis_y1 + 2:axis_y1 + 8, ax + thick + 2:x_end + 1].sum(0) >= 3
        xt = [(s + e) / 2 + ax + thick + 2 for s, e in _runs(band)]
        if len(xt) != len(COLUMNS):
            raise ValueError(f"{name}: expected {len(COLUMNS)} x ticks, found {len(xt)}")
        centre = dict(zip(COLUMNS, xt))

        for g in ("CM", "BCP"):
            cx = int(round(centre[g]))
            mask = colour[g]
            # mean line and upper cap
            bar = {}
            mean_rows = [y for y in range(top, axis_y0 - 1) if _width_at(black, y, cx) >= 25]
            mean_runs = _runs(np.isin(np.arange(axis_y0), mean_rows))
            if len(mean_runs) == 1:
                s, e = mean_runs[0]
                my = (s + e) / 2
                lo, hi = cal.interval(my, unc)
                bar["mean"] = [cal.value(my), min(lo, hi), max(lo, hi)]
                cap_rows = [y for y in range(top, s) if _width_at(mask, y, cx) >= 15]
                caps = _runs(np.isin(np.arange(s), cap_rows))
                if caps:
                    cs, ce = caps[-1]
                    if s - ce > 1 and 2 <= ce - cs + 1 <= 4:
                        cy = (cs + ce) / 2
                        lo, hi = cal.interval(cy, unc)
                        bar["error"] = [cal.value(cy), min(lo, hi), max(lo, hi)]
            # markers
            bodies = _bodies(mask, cx, top, axis_y0 - 1)
            if MARKER[g] == "square":
                bodies = _join_cut(bodies, lambda y, x, m=mask: _width_at(black, y, x) >= 15
                                   or _width_at(m, y, x) >= 15)
            ink = black | mask

            def clear(y, b):
                """No ink in row y over the body's columns, the stem's columns aside."""
                x0, x1 = min(r[1] for r in b), max(r[2] for r in b)
                return not any(ink[y, x] for x in range(x0, x1 + 1) if abs(x - cx) > 2)

            ok = []
            for b in bodies:
                h = b[-1][0] - b[0][0] + 1
                xs = (min(r[1] for r in b) + max(r[2] for r in b)) / 2
                if MARKER[g] == "square":
                    edges = clear(b[0][0] - 1, b) + clear(b[-1][0] + 1, b)
                    widths = all(7 <= r[2] - r[1] + 1 <= 12 for r in b[1:-1])   # edge rows are anti-aliased                    # both edges clear: the square is whole (8-10 rows as rendered); one edge against a
                    # line or cap: that edge may lie one row inside it, so the interval grows by 1 px
                    full = widths and ((edges == 2 and 8 <= h <= 10) or (edges == 1 and 7 <= h <= 10))
                    y = (b[0][0] + b[-1][0]) / 2
                    u = unc + (0 if edges == 2 else 1.0)
                else:
                    full = 3 <= h <= 5 and b[-1][2] - b[-1][1] + 1 >= 7
                    y = b[-1][0] - 4
                    u = unc + 1.0
                ok.append((full, xs, y, u))
            countable = len(ok) == N and all(f for f, *_ in ok)
            pts = []
            if countable:
                for _, xs, y, u in sorted(ok, key=lambda t: t[2]):
                    pts.append(point(cal, y, u, at(xs, y)))
            groups[f"F2_{name}_BCP_CM/{g}"] = {"points": pts, "countable": countable, "bar": bar}
    return {"groups": groups}
