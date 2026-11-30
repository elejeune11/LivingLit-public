"""Fig. 3B (page 8): relative mRNA expression (qRT-PCR) of ten genes, hiPSC-CMs vs BCP, n = 3 each.

The figure is one raster image embedded at 300 dpi; the crop holds panel B's plot (legend at the top,
gene labels below are outside the search rows). Order of the x tick marks (left to right): MYL6, TNNI3,
MYH7, CAMK2B, KCNQ1, COX6A2, CKM, NPPA, MYOM3, NKX2.5. At each tick the hiPSC-CMs column (green circles,
about 18 px across) lies left of the tick and the BCP column (blue squares, about 18 px) right of it. Each
column has a black mean line (about 20 px wide, 4-5 rows) and an error bar in the group's colour (stem
5-7 px wide, caps about 11 px wide).

Calibration: the y-axis line is the vertical black run >= 400 px; its tick marks are the black runs in the
7 px left of the line, matched bottom-up to the printed labels 0-5 (typed from the raster text).
Columns: the x-axis tick marks under the x-axis line; a group's centre is the centre of the black mean
line found within 30 px on its side of the tick (rows of black 12-24 px wide, >= 3 rows, same extent).
Markers: within HALF px of the column centre, rows of the group's colour whose run is 8-24 px wide are
grouped into bodies (consecutive rows whose runs overlap). A body is whole when it is 13-19 rows tall and
15-21 px wide, and the rows just above and below it (past up to 2 of its own thin anti-aliased edge rows)
hold no ink over its columns away from the stem. A body cut by the black mean line, merged with another
marker, or with an edge hidden by a cap fails this test. The column is countable only when it has exactly
N whole bodies and none of the group's colour is left over outside the body boxes, the stem and cap rows.
Mean: the black mean line's rows. Error: the top of the group's ink above the mean line, read only when it
is a cap (2-4 rows of one width, 9-14 px) followed by the stem or a marker hanging from it.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, point

DPI = 300
N = 3                                         # "three independent experiments" (legend)
GENES = ["MYL6", "TNNI3", "MYH7", "CAMK2B", "KCNQ1", "COX6A2", "CKM", "NPPA", "MYOM3", "NKX25"]
TICKS = [0, 1, 2, 3, 4, 5]                    # printed y tick labels, bottom to top
SIDE = {"CM": -1, "BCP": 1}                   # hiPSC-CMs left of the gene's tick, BCP right
OFFSET = 16                                   # px from a gene's tick to each group's column centre (stems)
HALF = 24                                     # px either side of a column centre searched for markers
STEM = 4                                      # px either side of the column centre taken as stem
TOP = 40                                      # px above the top y tick searched (the legend lies higher)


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


def _run_at(mask, y, c):
    """(start, end) of the run of mask in row y that contains column c, or None."""
    if not mask[y, c]:
        return None
    a = c
    while a > 0 and mask[y, a - 1]:
        a -= 1
    b = c
    while b + 1 < mask.shape[1] and mask[y, b + 1]:
        b += 1
    return a, b


def _width_at(mask, y, c):
    r = _run_at(mask, y, c)
    return 0 if r is None else r[1] - r[0] + 1


def _mean_line(black, mask, y_top, y_bottom, cx):
    """The black mean line of the column at cx: (top row, bottom row), or None.
    Row-groups (3-6 rows) with >= 5 black pixels within 10 px of cx, lying within the vertical extent of the
    group's colour within 24 px of cx (asterisks lie above it); exactly one must remain."""
    rows = [y for y in range(y_top, y_bottom) if black[y, cx - 10:cx + 11].sum() >= 5]
    col = [y for y in range(y_top, y_bottom) if mask[y, cx - 24:cx + 25].any()]
    if not col:
        return None
    lo, hi = min(col), max(col)
    groups = [(s, e) for s, e in _runs(np.isin(np.arange(y_bottom), rows))
              if 3 <= e - s + 1 <= 6 and lo <= s and e <= hi]
    return groups[0] if len(groups) == 1 else None


def read(fig):
    img, scale = fig.render(DPI)
    a = img.astype(int)
    colourful = (a.max(2) - a.min(2)) > 80
    black = (a.max(2) < 110) & ~colourful
    colour = {
        "CM": colourful & (a[:, :, 1] > a[:, :, 0] + 40) & (a[:, :, 1] > a[:, :, 2] + 40),
        "BCP": colourful & (a[:, :, 2] > a[:, :, 0] + 40) & (a[:, :, 2] > a[:, :, 1] + 20),
    }
    ink = black | colourful

    def at(px, py):
        return fig.to_page(px + 0.5, py + 0.5, scale)

    # y axis and ticks
    axis_cols = [x for x in range(black.shape[1]) if any(e - s >= 400 for s, e in _runs(black[:, x]))]
    if not axis_cols:
        raise ValueError("no y-axis line found")
    ax0, ax1 = min(axis_cols), max(axis_cols)
    ticks = [(s + e) / 2 for s, e in _runs(black[:, ax0 - 7:ax0].sum(1) >= 4)]
    if len(ticks) != len(TICKS):
        raise ValueError(f"expected {len(TICKS)} y ticks, found {len(ticks)}")
    ticks.sort(reverse=True)
    cal = calibrate(list(zip(ticks, [float(v) for v in TICKS])))
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    y_top = max(int(min(ticks)) - TOP, 0)

    # x axis and gene ticks
    xrows = [y for y in range(black.shape[0]) if black[y, ax1 + 1:].sum() >= 0.6 * (black.shape[1] - ax1 - 1)]
    axis_y0, axis_y1 = min(xrows), max(xrows)
    band = black[axis_y1 + 2:axis_y1 + 10, ax1 + 1:].sum(0) >= 3
    xt = [(s + e) / 2 + ax1 + 1 for s, e in _runs(band)]
    if len(xt) != len(GENES):
        raise ValueError(f"expected {len(GENES)} x ticks, found {len(xt)}")

    groups = {}
    for gene, tick in zip(GENES, xt):
        for g, side in SIDE.items():
            label = f"F3b_{gene}_BCP_CM/{g}"
            mask = colour[g]
            cx = int(round(tick + side * OFFSET))
            ml = _mean_line(black, mask, y_top, axis_y0 - 1, cx)
            if ml is None:
                groups[label] = {"points": [], "countable": False, "bar": {}}
                continue
            m_top, m_bot = ml
            bar = {}
            my = (m_top + m_bot) / 2
            # a line with fewer than 4 visible rows is partly under a marker: its centre may be 1 px off
            lo, hi = cal.interval(my, unc + (1.0 if m_bot - m_top + 1 < 4 else 0.0))
            bar["mean"] = [cal.value(my), lo, hi]

            # top of the error bar: climb the column from the mean line through the group's colour
            y = m_top - 1
            while y > y_top and (mask[y, cx] or black[y, cx]):
                y -= 1
            top = y + 1
            cap_rows = []
            yy = top
            while yy < m_top and 9 <= _width_at(mask, yy, cx) <= 14:
                cap_rows.append(yy)
                yy += 1
            widths = [_width_at(mask, r, cx) for r in cap_rows]
            if 2 <= len(cap_rows) <= 4 and top < m_top - 2 and max(widths) - min(widths) <= 1:
                after = _width_at(mask, yy, cx)
                if after <= 8 or after >= 15:          # stem below the cap, or a marker hanging from it
                    cy = (cap_rows[0] + cap_rows[-1]) / 2
                    lo, hi = cal.interval(cy, unc)
                    bar["error"] = [cal.value(cy), lo, hi]
            cap_set = set(cap_rows)

            # marker bodies
            wx0, wx1 = cx - HALF, cx + HALF
            rows = []
            for y in range(y_top, axis_y0 - 1):
                for s, e in _runs(mask[y, wx0:wx1 + 1]):
                    if 8 <= e - s + 1 <= 24:
                        rows.append((y, s + wx0, e + wx0))
            bodies = []
            for y, s, e in rows:
                for b in bodies:
                    ly, ls, le = b[-1]
                    if y == ly + 1 and s <= le and e >= ls:
                        b.append((y, s, e))
                        break
                else:
                    bodies.append([(y, s, e)])

            def clear(y, bx0, bx1, step):
                for _ in range(2):
                    off = [x for x in range(bx0, bx1 + 1) if ink[y, x] and abs(x - cx) > STEM]
                    if off and all(mask[y, x] for x in off) and max(off) - min(off) + 1 < 8:
                        y += step
                    else:
                        break
                return not any(ink[y, x] for x in range(bx0, bx1 + 1) if abs(x - cx) > STEM)

            found, whole = [], True
            covered = np.zeros(mask.shape, bool)
            for b in bodies:
                by0, by1 = b[0][0], b[-1][0]
                bx0, bx1 = min(r[1] for r in b), max(r[2] for r in b)
                ok = (13 <= by1 - by0 + 1 <= 19 and 15 <= bx1 - bx0 + 1 <= 21
                      and clear(by0 - 1, bx0, bx1, -1) and clear(by1 + 1, bx0, bx1, 1))
                whole = whole and ok
                covered[by0 - 3:by1 + 4, bx0 - 1:bx1 + 2] = True
                found.append(((bx0 + bx1) / 2, (by0 + by1) / 2))
            win = mask[y_top:axis_y0 - 1, wx0:wx1 + 1] & ~covered[y_top:axis_y0 - 1, wx0:wx1 + 1]
            win[:, cx - STEM - wx0:cx + STEM + 1 - wx0] = False
            for y in cap_set:
                win[y - y_top, :] = False
            countable = whole and len(found) == N and int(win.sum()) <= 6
            pts = []
            if countable:
                for xs, y in sorted(found, key=lambda t: t[1]):
                    pts.append(point(cal, y, unc, at(xs, y)))
            groups[label] = {"points": pts, "countable": countable, "bar": bar}
    return {"groups": groups}
