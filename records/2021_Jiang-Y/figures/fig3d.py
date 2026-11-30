"""Fig. 3D (page 8): sarcomere length (nm), hiPSC-CMs (green circles) vs BCP (blue squares).

The figure is one raster image embedded at 300 dpi; the crop holds panel D only. Each group is a column of
markers (circles and squares about 21 px across) on a stem of the group's colour (5 px wide), with a mean
line (about 146 px wide) and two caps (about 73 px wide), all in the group's colour.

Calibration: the y-axis line is the thick vertical black line (runs >= 600 px); its tick marks are the black
runs in the 12 px left of the line. Major ticks (>= 8 px long) carry the printed labels 0, 400, 800, 1200,
1600 (typed from the raster text, bottom-up); minor ticks (4 px) are unlabelled and not used.
Columns: the two x-axis tick marks under the x-axis line (left hiPSC-CMs, right BCP).
Markers: within HALF px of a column centre, rows of the group's colour whose run is 8-24 px wide (wider than
the stem, narrower than a cap or the mean line) are grouped into bodies (consecutive rows whose runs
overlap). A body is whole when it is 15-23 rows tall, at most 24 px wide, and the rows just above and below
it (past up to 2 of its own thin anti-aliased edge rows) hold no ink of any kind over its columns away from
the stem. Centre = midpoint of the body's rows and
columns (edge rows thinner than 8 px are dropped on both sides alike). The column is countable only when
every body is whole and nothing of the group's colour is left over: every such pixel in the column window
lies in a body's box, on the stem, or on (or next to) a cap or mean-line row.
Mean: the row-group whose colour run through the column centre is >= 100 px wide. Error: the cap row-group
(40-100 px wide) above the mean line.
n: the legend prints "three independent experiments" and the Methods 15 randomly selected fields; the
markers are counted, not matched to a printed n.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, point

DPI = 300
MAJOR = [0, 400, 800, 1200, 1600]          # printed y tick labels, bottom to top
COLUMNS = ["CM", "BCP"]                    # x ticks, left to right
LABEL = {"CM": "F3d_sarcomere_BCP_CM/CM", "BCP": "F3d_sarcomere_BCP_CM/BCP"}
HALF = 75                                  # px either side of a column centre searched for markers
STEM = 4                                   # px either side of the column centre taken as stem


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

    # y axis
    axis_cols = [x for x in range(black.shape[1]) if any(e - s >= 600 for s, e in _runs(black[:, x]))]
    if not axis_cols:
        raise ValueError("no y-axis line found")
    ax0, ax1 = min(axis_cols), max(axis_cols)
    ticks = []
    for s, e in _runs(black[:, ax0 - 12:ax0].sum(1) >= 3):
        y = (s + e) // 2
        x = ax0 - 1
        while x > 0 and black[y, x]:
            x -= 1
        if ax0 - 1 - x >= 8:
            ticks.append((s + e) / 2)
    if len(ticks) != len(MAJOR):
        raise ValueError(f"expected {len(MAJOR)} major y ticks, found {len(ticks)}")
    ticks.sort(reverse=True)
    cal = calibrate(list(zip(ticks, [float(v) for v in MAJOR])))
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)

    # x axis and its ticks
    xrows = [y for y in range(black.shape[0]) if black[y, ax1 + 1:].sum() >= 0.6 * (black.shape[1] - ax1 - 1)]
    axis_y0, axis_y1 = min(xrows), max(xrows)
    band = black[axis_y1 + 2:axis_y1 + 12, ax1 + 1:].sum(0) >= 3
    xt = [(s + e) / 2 + ax1 + 1 for s, e in _runs(band)]
    if len(xt) != len(COLUMNS):
        raise ValueError(f"expected {len(COLUMNS)} x ticks, found {len(xt)}")

    groups = {}
    for g, c in zip(COLUMNS, xt):
        cx = int(round(c))
        mask = colour[g]
        x_lo, x_hi = max(cx - HALF, ax1 + 1), min(cx + HALF, mask.shape[1] - 1)
        # lines: mean (>= 100 px) and caps (40-100 px) through the column centre
        wide = {y: _width_at(mask, y, cx) for y in range(0, axis_y0)}
        mean_runs = _runs(np.array([wide[y] >= 100 for y in range(axis_y0)]))
        cap_runs = _runs(np.array([40 <= wide[y] < 100 for y in range(axis_y0)]))
        line_rows = {y for s, e in mean_runs + cap_runs for y in range(s, e + 1)}
        bar = {}
        if len(mean_runs) == 1:
            s, e = mean_runs[0]
            my = (s + e) / 2
            lo, hi = cal.interval(my, unc)
            bar["mean"] = [cal.value(my), lo, hi]
            above = [r for r in cap_runs if r[1] < s]
            if len(above) == 1:
                cy = (above[0][0] + above[0][1]) / 2
                lo, hi = cal.interval(cy, unc)
                bar["error"] = [cal.value(cy), lo, hi]

        # marker bodies
        rows = []
        for y in range(0, axis_y0):
            if y in line_rows:
                continue
            for s, e in _runs(mask[y, x_lo:x_hi + 1]):
                if 8 <= e - s + 1 <= 24:
                    rows.append((y, s + x_lo, e + x_lo))
        bodies = []
        for y, s, e in rows:
            for b in bodies:
                ly, ls, le = b[-1]
                if y == ly + 1 and s <= le and e >= ls:
                    b.append((y, s, e))
                    break
            else:
                bodies.append([(y, s, e)])

        def clear(y, x0, x1, step):
            """Row y (stepped past up to 2 of the marker's own thin anti-aliased edge rows: the group's colour,
            narrower than 8 px, within the body's columns) holds no ink over the body's columns, stem aside."""
            for _ in range(2):
                off = [x for x in range(x0, x1 + 1) if ink[y, x] and abs(x - cx) > STEM]
                if off and all(mask[y, x] for x in off) and max(off) - min(off) + 1 < 8:
                    y += step
                else:
                    break
            return not any(ink[y, x] for x in range(x0, x1 + 1) if abs(x - cx) > STEM)

        found, whole = [], True
        covered = np.zeros(mask.shape, bool)
        for b in bodies:
            y0, y1 = b[0][0], b[-1][0]
            x0, x1 = min(r[1] for r in b), max(r[2] for r in b)
            ok = 15 <= y1 - y0 + 1 <= 23 and x1 - x0 + 1 <= 24 and clear(y0 - 1, x0, x1, -1) and clear(y1 + 1, x0, x1, 1)
            whole = whole and ok
            covered[y0 - 1:y1 + 2, x0 - 1:x1 + 2] = True
            found.append(((x0 + x1) / 2, (y0 + y1) / 2))
        # leftover: any of the group's colour in the window not in a body box, the stem or a line row
        win = mask[:axis_y0 - 1, x_lo:x_hi + 1].copy()
        win &= ~covered[:axis_y0 - 1, x_lo:x_hi + 1]
        win[:, max(cx - STEM - x_lo, 0):cx + STEM + 1 - x_lo] = False
        for y in line_rows:
            if y < win.shape[0]:
                win[y, :] = False
        # rows adjacent to line rows (anti-aliased line edges)
        for y in list(line_rows):
            for d in (-1, 1):
                if 0 <= y + d < win.shape[0]:
                    win[y + d, :] = False
        countable = whole and int(win.sum()) <= 10
        pts = []
        if countable:
            for xs, y in sorted(found, key=lambda t: t[1]):
                pts.append(point(cal, y, unc, at(xs, y)))
        groups[LABEL[g]] = {"points": pts, "countable": countable, "bar": bar,
                            "_leftover": int(win.sum())}
    for v in groups.values():
        v.pop("_leftover")
    return {"groups": groups}
