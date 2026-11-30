"""Fig. 3C (main.pdf p. 4): normalized LDH release, scatter of individual wells with mean and SD bars.

The panel is part of a raster (JPEG) image. Markers (squares, triangles) overlap one another in stacks and sit under
the black mean line, SD whiskers and caps in every group, so they cannot be counted one by one; only the mean line
and the upper end of the SD bar are read, and no points are returned (countable: false).

Axis: the y axis is the longest dark vertical run in the left third of the crop; its tick marks are short dark runs
just left of it, read top to bottom as the printed labels 1.5, 1.0, 0.5, 0.0. Group centres are the three x-axis
ticks, left to right (from the +/- table under the axis: Dox + NRG-1; Dox + HB-EGF; Dox + NRG-1 + HB-EGF).
Within each group, a black horizontal run through the group centre that is 20-125 px wide is the mean line (the
widest) or an SD cap; significance brackets are wider and excluded, and only rows below the lowest bracket are
searched (the asterisks above the brackets are not bars). Colours are excluded (max channel < 90).
"""
import numpy as np

from livinglit.figures.source import calibrate

DPI = 300
UNC_PX = 0.6
Y_LABELS = [1.5, 1.0, 0.5, 0.0]  # tick labels as printed, top to bottom
MIN_W, MAX_W = 20, 125
BRACKET_W = 140
# x-axis order (left to right) -> labels in figures.yaml; one group can stand in several items
ORDER = [
    ["nrg_vs_hb:c_n"],
    ["nrg_vs_hb:c_h", "both_vs_hb:c_h"],
    ["both_vs_hb:c_nh"],
]


def _clusters(idx, gap=2):
    out, cur = [], []
    for i in idx:
        if cur and i - cur[-1] > gap:
            out.append(cur)
            cur = []
        cur.append(int(i))
    if cur:
        out.append(cur)
    return out


def _longest(v):
    best = cur = start = 0
    for i, b in enumerate(v):
        cur = cur + 1 if b else 0
        if cur > best:
            best, start = cur, i - cur + 1
    return best, start


def _run(row, c):
    l = r = c
    while l > 0 and row[l - 1]:
        l -= 1
    while r < len(row) - 1 and row[r + 1]:
        r += 1
    return l, r


def read(fig):
    img, s = fig.render(DPI)
    dk = img.max(axis=2) < 90
    h, w = dk.shape
    # y axis: column with the longest dark vertical run
    runs = [(_longest(dk[:, x]), x) for x in range(w // 3)]
    (alen, atop), _ = max(runs)
    axis_cols = [x for (ln, _t), x in runs if ln >= alen - 2]
    ax0, ax1 = min(axis_cols), max(axis_cols)
    abot = atop + alen - 1
    # y ticks: rows with >= 5 dark px in the 15 px left of the axis
    rows = [y for y in range(atop - 3, abot + 4) if dk[y, ax0 - 15:ax0].sum() >= 5]
    ticks = [float(np.mean(c)) for c in _clusters(rows)]
    if len(ticks) != len(Y_LABELS):
        raise ValueError(f"expected {len(Y_LABELS)} y ticks, found {ticks}")
    cal = calibrate(list(zip(ticks, Y_LABELS)))
    unc = UNC_PX + cal.residual / abs(cal.slope)
    # x ticks: columns right of the axis with dark px just below the x axis line
    cols = [x for x in range(ax1 + 3, w) if dk[abot + 3:abot + 25, x].sum() >= 8]
    gxs = [float(np.mean(c)) for c in _clusters(cols)]
    if len(gxs) != len(ORDER):
        raise ValueError(f"expected {len(ORDER)} x ticks, found {gxs}")
    # significance brackets: horizontal dark runs wider than any bar, right of the axis
    bracket_rows = []
    for y in range(atop, abot - 5):
        row = dk[y, ax1 + 3:]
        best = cur = 0
        for b in row:
            cur = cur + 1 if b else 0
            best = max(best, cur)
        if best >= BRACKET_W:
            bracket_rows.append(y)
    y_start = max(bracket_rows) + 3 if bracket_rows else atop
    groups = {}
    for gx, labels in zip(gxs, ORDER):
        c = int(round(gx))
        segs = []
        for y in range(y_start, abot - 5):
            if not dk[y, c]:
                continue
            l, r = _run(dk[y], c)
            width = r - l + 1
            if MIN_W <= width <= MAX_W:
                segs.append((y, width))
        bars = []
        for cl in _clusters([y for y, _ in segs], gap=1):
            widths = [wd for y, wd in segs if y in cl]
            bars.append((float(np.mean(cl)), float(np.median(widths))))
        if len(bars) != 3:
            raise ValueError(f"group at x={gx:.1f}: expected mean line and two caps, found {bars}")
        mean_y = max(bars, key=lambda b: b[1])[0]
        top_y = min(b[0] for b in bars)
        mv, ev = cal.value(mean_y), cal.value(top_y)
        mlo, mhi = cal.interval(mean_y, unc)
        elo, ehi = cal.interval(top_y, unc)
        bar = {"mean": [mv, min(mlo, mv), max(mhi, mv)], "error": [ev, min(elo, ev), max(ehi, ev)]}
        for lab in labels:
            groups[lab] = {"points": [], "countable": False, "bar": dict(bar)}
    return {"groups": groups}
