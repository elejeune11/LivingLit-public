"""Fig. 1F (page 3), second panel: value at half maximum of the alignment curve, Early vs Late (dot plot).

The whole figure is one embedded raster image (no vector objects, no extractable words). In both groups
individual markers touch the SEM caps, the whisker or each other (Late's two lowest squares touch; Early's
markers sit on the lower cap and against the upper cap), so no group's markers all stand alone and the points
are not counted (countable: false). Read per group: the mean line and the upper SEM cap.

Early's mean line is a 6-row block where Late's is 3 rows (a second line or hidden markers drawn on it), so the
Early mean is taken at the block's centre with an interval that spans any 3-row line inside the block.

Axis: y ticks 0.000-0.020 step 0.005 (tick labels are raster text, so their values are written here as
printed); tick positions are found as short dark segments left of the y-axis line.
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
GROUPS = ["early", "late"]  # left to right, as labelled on the x axis
TICK_VALUES = [0.020, 0.015, 0.010, 0.005, 0.000]  # top to bottom, as printed
LINE_ROWS = 3  # thickness (px) of a single mean line or cap at 300 dpi
MEAN_MIN, MEAN_MAX = 100, 150  # px width of a mean line (significance bar ~190 px, x axis longer)
CAP_HALF = 25  # half-width (px) of the window an SEM cap must fill (caps ~58 px; markers ~6 px)


def _blocks(rows):
    out = []
    for y in rows:
        if out and y == out[-1][-1] + 1:
            out[-1].append(y)
        else:
            out.append([y])
    return out


def _runs(row, x0):
    out, x = [], 0
    while x < len(row):
        if row[x]:
            s = x
            while x < len(row) and row[x]:
                x += 1
            out.append((s + x0, x - s))
        x += 1
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128)
    h, w = m.shape
    cols = m.sum(0)
    axes = [b[len(b) // 2] for b in _blocks([x for x in range(w) if cols[x] > 150])]
    assert len(axes) == 1, axes
    ax = axes[0]
    tick = m[:, ax - 12:ax - 2].sum(1)
    ticks = [float(np.mean(b)) for b in _blocks([y for y in range(h) if tick[y] >= 8])]
    assert len(ticks) == len(TICK_VALUES), ticks
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    means = {}
    for y in range(h):
        for x0, n in _runs(m[y, ax + 3:], ax + 3):
            if MEAN_MIN <= n <= MEAN_MAX:
                means.setdefault(x0 + n / 2, []).append(y)
    merged = []
    for c in sorted(means):
        if merged and abs(c - merged[-1][0]) <= 3:
            merged[-1][1].extend(means[c])
        else:
            merged.append([c, list(means[c])])
    assert len(merged) == 2, merged

    out = {}
    for gi, (cx, rows) in enumerate(merged):
        rows = sorted(set(rows))
        assert len(_blocks(rows)) == 1, rows
        ymean = float(np.mean(rows))
        spread = (len(rows) - LINE_ROWS) / 2  # 0 for a single line; Early's doubled block widens the interval
        a, b = int(round(cx - CAP_HALF)), int(round(cx + CAP_HALF))
        full = [y for y in range(h) if m[y, a:b + 1].all()]
        blocks = _blocks(full)
        own = next(bk for bk in blocks if rows[0] in bk)
        above = [bk for bk in blocks if bk[-1] < own[0] and own[0] - bk[-1] <= 40]
        assert above, f"no upper cap for group {gi}"
        ycap = float(np.mean(above[-1]))
        mv = cal.value(ymean)
        mlo, mhi = cal.interval(ymean, unc + spread)
        ev = cal.value(ycap)
        elo, ehi = cal.interval(ycap, unc)
        out[GROUPS[gi]] = {"points": [], "countable": False,
                           "bar": {"mean": [mv, min(mlo, mv), max(mhi, mv)],
                                   "error": [ev, min(elo, ev), max(ehi, ev)]}}
    return {"groups": out}
