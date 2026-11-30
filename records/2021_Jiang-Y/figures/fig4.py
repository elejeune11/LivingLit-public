"""Fig. 4A-H (page 9): cardiac function 4 weeks after MI; Control, MI, MI+DP, MI+CM, MI+BCP; n = 9 rats per group.

The figure is one raster image embedded at 300 dpi; the crop holds all eight panels. Each panel is a scatter dot
plot: Control black circles, MI purple squares, MI+DP red triangles, MI+CM green inverted triangles, MI+BCP blue
diamonds (shapes vary a little between panels). Stems and caps are drawn in the group's colour (black for
Control); the mean line is black in every column.

Panels: the eight y-axis lines are the black vertical runs >= 300 px long; a panel's x-axis line is the black
row run leaving the foot of its y axis. y calibration: the tick marks are the black runs (>= 8 px) in the 14 px
left of the axis line, matched bottom-up to the printed labels (typed from the raster text, MAJOR below).
Columns: the five x-axis tick marks under the x-axis line, left to right as printed.

Per column (window of HALF px either side of the tick):
- mask = pixels of the group's colour class (hue rules in _classes; Control: black).
- connected components of the mask (8-connected, area >= 12 px). A component larger than a marker (bbox side
  > MARK_MAX) is line work (stem and caps; for Control also the mean line). Line work must carry no marker: every
  row of it is either stem-thin (<= STEM_MAX px of the colour) or a cap/mean row (>= LINE_MIN px), and each
  contiguous block of wide rows has the same left and right ends (+-2 px) in every row.
- a marker candidate is whole when its bbox sides are MARK_MIN..MARK_MAX px and no other ink (black or colour,
  not part of it) lies within 2 px of it. For Control, a black component with fill < 0.55 of its bbox lying
  above every other candidate is the significance asterisk and is set aside.
- the column is countable only when every candidate is whole, there are exactly 9 (the printed n), and their
  bboxes agree in size (+-3 px of the median). Points are bbox centres.
- mean: the black row run centred (+-5 px) on the tick that is >= MEAN_MIN px wide (the widest such block);
  error: the nearest block of the group's colour (black for Control) above the mean, centred on the tick,
  LINE_MIN..MEAN_MIN px wide.
Otherwise the column gives the bar only (countable false).
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
PANELS = ["A", "B", "C", "D", "E", "F", "G", "H"]          # reading order: rows top-down, left then right
MAJOR = {                                                   # printed y tick labels, bottom to top
    "A": [0, 20, 40, 60, 80, 100],
    "B": [0, 10, 20, 30, 40],
    "C": [0, 2, 4, 6, 8, 10, 12],
    "D": [0, 2, 4, 6, 8, 10],
    "E": [0, 2000, 4000, 6000, 8000],
    "F": [0.0, 0.2, 0.4, 0.6, 0.8],
    "G": [0, 5, 10, 15],
    "H": [0, 50, 100, 150, 200],
}
MEASURE = {"A": "LVEF", "B": "FS", "C": "LVEDD", "D": "LVESD", "E": "dPdt", "F": "ESPVR", "G": "EDP", "H": "ESP"}
COLUMNS = ["ctrl", "MI", "DP", "CM", "BCP"]                 # x ticks, left to right (Control, MI, MI+DP, MI+CM, MI+BCP)
ITEMS = {                                                   # item suffixes per measure (record evidence ids)
    "LVEF": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP", "BCP_CM"],
    "FS": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP", "BCP_CM"],
    "LVEDD": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP"],
    "LVESD": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP"],
    "dPdt": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP", "BCP_CM"],
    "ESPVR": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP", "BCP_CM"],
    "EDP": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP"],
    "ESP": ["MI_ctrl", "DP_MI", "CM_MI", "BCP_MI", "BCP_DP"],
}
N = 9
HALF = 50          # px either side of a column tick searched
MARK_MIN, MARK_MAX = 9, 22
STEM_MAX = 8
LINE_MIN = 25      # a row of line work at least this wide is a cap or mean row
MEAN_REACH, MEAN_MAX = 34, 60   # mean line (about 80 px) covers the tick +-34 and stays within +-60
CAP_REACH = 14     # cap (about 40 px) covers the tick +-14
LINE_ROWS = 7      # a cap or mean line is at most this many rows thick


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
    """(start, end) of the run of mask in row y containing column c, or None."""
    if not mask[y, c]:
        return None
    a = c
    while a > 0 and mask[y, a - 1]:
        a -= 1
    b = c
    while b + 1 < mask.shape[1] and mask[y, b + 1]:
        b += 1
    return a, b


def _classes(a):
    """Colour-class masks of an RGB int array."""
    colourful = (a.max(2) - a.min(2)) > 80
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    black = (a.max(2) < 110) & ~colourful
    return {
        "ctrl": black,
        "MI": colourful & (r > 100) & (b > 150) & (g < r - 30),            # purple
        "DP": colourful & (r > 150) & (r > b + 60) & (r > g + 60),          # red
        "CM": colourful & (g > r + 40) & (g > b + 40),                     # green
        "BCP": colourful & (b > 150) & (r < 100) & (g < 120),               # blue
    }, black, black | colourful


def _blocks(rows):
    """Contiguous blocks of {y: (start, end)} rows: [(y0, y1, [(y, s, e)])]."""
    out = []
    for y in sorted(rows):
        if out and y == out[-1][1] + 1:
            out[-1][1] = y
            out[-1][2].append((y, *rows[y]))
        else:
            out.append([y, y, [(y, *rows[y])]])
    return out


def _column(cls, black, ink, g, cx, top, base, x_left, cal, unc, at):
    mask = cls[g]
    x0, x1 = max(cx - HALF, x_left), min(cx + HALF, mask.shape[1] - 1)
    sub = mask[top:base, x0:x1 + 1]
    # mean line: rows where ink of any colour covers the tick +-MEAN_REACH without running past
    # +-MEAN_MAX (a significance bar runs further); one block only
    line = ink
    mrows = {}
    for y in range(top, base):
        r = _run_at(line, y, cx)
        if r and r[0] <= cx - MEAN_REACH and r[1] >= cx + MEAN_REACH and r[0] >= cx - MEAN_MAX and r[1] <= cx + MEAN_MAX:
            mrows[y] = r
    mblocks = [b for b in _blocks(mrows) if b[1] - b[0] + 1 <= LINE_ROWS]
    bar = {}
    if len(mblocks) == 1:
        mb = mblocks[0]
        mean_y = (mb[0] + mb[1]) / 2
        lo, hi = cal.interval(mean_y, unc)
        bar["mean"] = [cal.value(mean_y), lo, hi]
        # upper cap: nearest block above the mean where the group's colour covers the tick +-CAP_REACH
        # but does not reach +-MEAN_REACH, at most LINE_ROWS rows thick
        crow = {}
        for y in range(top, mb[0] - 1):
            r = _run_at(mask, y, cx)
            if r and r[0] <= cx - CAP_REACH and r[1] >= cx + CAP_REACH and not (
                    r[0] <= cx - MEAN_REACH and r[1] >= cx + MEAN_REACH):
                crow[y] = r
        def thin(b):
            """A cap is a thin band: on at least one side of the tick (cx-CAP_REACH or cx+CAP_REACH), 2 rows
            above and below it hold none of the colour (two markers either side of a stem fail on both)."""
            return b[1] - b[0] + 1 <= LINE_ROWS and any(
                not mask[b[0] - 2, x] and not mask[b[1] + 2, x] for x in (cx - CAP_REACH, cx + CAP_REACH))
        cb = [b for b in _blocks(crow) if thin(b)]
        if cb:
            c = cb[-1]
            cy = (c[0] + c[1]) / 2
            lo, hi = cal.interval(cy, unc)
            bar["error"] = [cal.value(cy), lo, hi]

    comps = blobs(sub, min_area=12, max_area=10 ** 7)
    cands, why = [], []
    for b in comps:
        bx, by, bw, bh = b["box"]
        if bw > MARK_MAX or bh > MARK_MAX:
            # line work: stem-thin rows or wide rows with steady ends
            ys = range(by, by + bh)
            wide = {}
            for yy in ys:
                xs = np.nonzero(sub[yy, bx:bx + bw])[0]
                if len(xs) == 0:
                    continue
                width = xs[-1] - xs[0] + 1
                if width >= LINE_MIN:
                    wide[yy] = (xs[0], xs[-1])
                elif width > STEM_MAX:
                    why.append("line work carries a marker")
            for _, _, rows in _blocks(wide):
                s0 = np.median([s for _, s, _ in rows])
                e0 = np.median([e for _, _, e in rows])
                if any(abs(s - s0) > 2 or abs(e - e0) > 2 for _, s, e in rows):
                    why.append("cap or mean row widened")
            continue
        cands.append(b)
    if g == "ctrl" and cands:
        highest = min(cands, key=lambda b: b["box"][1])
        bx, by, bw, bh = highest["box"]
        if highest["area"] < 0.55 * bw * bh and all(c is highest or c["box"][1] > by + bh for c in cands):
            cands.remove(highest)
    # whole: size and nothing else within 2 px
    lab = np.zeros(sub.shape, int)
    for i, b in enumerate(cands, 1):
        bx, by, bw, bh = b["box"]
        lab[by:by + bh, bx:bx + bw] = np.where(sub[by:by + bh, bx:bx + bw], i, lab[by:by + bh, bx:bx + bw])
    full_ink = ink[top:base, x0:x1 + 1]
    for i, b in enumerate(cands, 1):
        bx, by, bw, bh = b["box"]
        if not (MARK_MIN <= bw <= MARK_MAX and MARK_MIN <= bh <= MARK_MAX):
            why.append(f"size {bw}x{bh}")
            continue
        ya, yb = max(by - 2, 0), min(by + bh + 2, sub.shape[0])
        xa, xb = max(bx - 2, 0), min(bx + bw + 2, sub.shape[1])
        own = lab[ya:yb, xa:xb] == i
        # own anti-aliased halo: within 1 px of own pixels
        grown = own.copy()
        grown[1:, :] |= own[:-1, :]
        grown[:-1, :] |= own[1:, :]
        grown[:, 1:] |= own[:, :-1]
        grown[:, :-1] |= own[:, 1:]
        if (full_ink[ya:yb, xa:xb] & ~grown).any():
            why.append("touches ink")
        if xa == 0 or xb == sub.shape[1]:
            why.append("at window edge")
    if not why and cands:
        ws = np.median([b["box"][2] for b in cands])
        hs = np.median([b["box"][3] for b in cands])
        if any(abs(b["box"][2] - ws) > 3 or abs(b["box"][3] - hs) > 3 for b in cands):
            why.append("sizes differ")
    if len(cands) != N:
        why.append(f"{len(cands)} candidates")
    countable = not why
    pts = []
    if countable:
        for b in sorted(cands, key=lambda b: b["box"][1]):
            bx, by, bw, bh = b["box"]
            px, py = x0 + bx + (bw - 1) / 2, top + by + (bh - 1) / 2
            pts.append(point(cal, py, unc, at(px, py)))
    return {"points": pts, "countable": countable, "bar": bar,
            "_diag": sorted(set(why))}


def read(fig, diag=False):
    img, scale = fig.render(DPI)
    a = img.astype(int)
    cls, black, ink = _classes(a)

    def at(px, py):
        return fig.to_page(px + 0.5, py + 0.5, scale)

    # y-axis lines: columns holding a black vertical run >= 300 px; group adjacent columns with the same run
    axes = []
    for x in range(black.shape[1]):
        for s, e in _runs(black[:, x]):
            if e - s >= 300:
                for ax in axes:
                    if x - ax["x1"] <= 1 and abs(s - ax["s"]) <= 3 and abs(e - ax["e"]) <= 3:
                        ax["x1"] = x
                        break
                else:
                    axes.append({"x0": x, "x1": x, "s": s, "e": e})
    if len(axes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {len(axes)}")
    axes.sort(key=lambda ax: (round(ax["s"] / 300), ax["x0"]))

    groups, diags = {}, {}
    for p, ax in zip(PANELS, axes):
        x_left, x_right_axis = ax["x0"], ax["x1"]
        # y ticks
        ticks = []
        for s, e in _runs(black[ax["s"]:ax["e"] + 6, x_left - 14:x_left].sum(1) >= 6):
            y = ax["s"] + (s + e) // 2
            x = x_left - 1
            while x > 0 and black[y, x]:
                x -= 1
            if x_left - 1 - x >= 8:
                ticks.append(ax["s"] + (s + e) / 2)
        if len(ticks) != len(MAJOR[p]):
            raise ValueError(f"panel {p}: expected {len(MAJOR[p])} y ticks, found {len(ticks)}")
        ticks.sort(reverse=True)
        cal = calibrate(list(zip(ticks, [float(v) for v in MAJOR[p]])))
        unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
        # x-axis line: black rows near the foot of the axis whose run from the axis is long
        xrows = []
        for y in range(ax["e"] - 12, min(ax["e"] + 4, black.shape[0])):
            r = _run_at(black, y, x_right_axis + 2)
            if r and r[1] - x_right_axis >= 400:
                xrows.append((y, r[1]))
        if not xrows:
            raise ValueError(f"panel {p}: no x-axis line")
        ay0, ay1 = min(y for y, _ in xrows), max(y for y, _ in xrows)
        x_end = min(e for _, e in xrows)
        band = black[ay1 + 2:ay1 + 12, x_right_axis + 1:x_end + 1].sum(0) >= 4
        xt = [int(round((s + e) / 2)) + x_right_axis + 1 for s, e in _runs(band)]
        if len(xt) != len(COLUMNS):
            raise ValueError(f"panel {p}: expected {len(COLUMNS)} x ticks, found {len(xt)}")
        top = max(ax["s"] - 60, 0)
        m = MEASURE[p]
        for g, cx in zip(COLUMNS, xt):
            res = _column(cls, black, ink, g, cx, top, ay0 - 1, x_right_axis + 3, cal, unc, at)
            diags[(p, g)] = res.pop("_diag")
            for suffix in ITEMS[m]:
                if g in suffix.split("_"):
                    groups[f"F4_{m}_{suffix}/{g}"] = res
    if diag:
        return {"groups": groups, "diag": diags}
    return {"groups": groups}
