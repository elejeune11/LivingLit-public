"""Fig. 1E (page 3), three dot plots: time to peak, 50% and 75% calcium transient decay, Early vs Late.

The whole figure is one embedded raster image (no vector objects, no extractable words). Each group's
individual markers touch the mean line, the SEM caps or each other, so no marker stands alone and the
points are not counted (countable: false). Read per group: the mean line and the upper SEM cap.

Axis: y ticks 0.0-0.5 s step 0.1 in all three panels (tick labels are raster text, so their values are
written here as printed); tick positions are found as short dark segments left of each y-axis line.
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
PANELS = ["ttp", "decay50", "decay75"]  # left to right
GROUPS = ["early", "late"]  # left to right within a panel, as labelled on the x axis
TICK_VALUES = [0.5, 0.4, 0.3, 0.2, 0.1, 0.0]  # top to bottom, as printed
MEAN_MIN, MEAN_MAX = 100, 150  # px width of a group's mean line (the significance bar and x axis are longer)
CAP_HALF = 25  # half-width (px) of the window an SEM cap must fill (caps are ~58 px; markers ~12 px)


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
    assert len(axes) == 3, axes
    unc_px = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300
    out = {}
    for pi, ax in enumerate(axes):
        right = axes[pi + 1] - 40 if pi + 1 < len(axes) else w
        tick = m[:, ax - 12:ax - 2].sum(1)
        ticks = [float(np.mean(b)) for b in _blocks([y for y in range(h) if tick[y] >= 8])]
        assert len(ticks) == len(TICK_VALUES), ticks
        cal = calibrate(list(zip(ticks, TICK_VALUES)))
        unc = unc_px + cal.residual / abs(cal.slope)
        # mean lines: 3-row blocks of a run MEAN_MIN..MEAN_MAX px wide, one per group, left to right
        means = {}
        for y in range(h):
            for x0, n in _runs(m[y, ax + 3:right], ax + 3):
                if MEAN_MIN <= n <= MEAN_MAX:
                    means.setdefault(x0 + n / 2, []).append(y)
        centres = sorted(means)
        merged = []
        for c in centres:
            if merged and abs(c - merged[-1][0]) <= 3:
                merged[-1][1].extend(means[c])
            else:
                merged.append([c, list(means[c])])
        assert len(merged) == 2, merged
        for gi, (cx, rows) in enumerate(merged):
            rows = sorted(set(rows))
            assert len(_blocks(rows)) == 1, rows
            ymean = float(np.mean(rows))
            thick = len(rows)
            # rows where a centred window of 2*CAP_HALF px is fully dark: mean line and SEM caps
            a, b = int(round(cx - CAP_HALF)), int(round(cx + CAP_HALF))
            full = [y for y in range(h) if m[y, a:b + 1].all()]
            blocks = _blocks(full)
            own = next(bk for bk in blocks if rows[0] in bk)
            above = [bk for bk in blocks if bk[-1] < own[0] and own[0] - bk[-1] <= 40]
            if above:  # cap drawn apart from the mean line
                cap = above[-1]
                ycap = float(np.mean(cap))
                ylo, yhi = ycap - unc, ycap + unc
            else:  # cap merged with the mean line: its centre lies between the block top and the mean line
                ycap = own[0] + (thick - 1) / 2
                ylo, yhi = own[0] - unc, ymean + unc
            label = f"{PANELS[pi]}_{GROUPS[gi]}"
            mv = cal.value(ymean)
            mlo, mhi = cal.interval(ymean, unc)
            ev = cal.value(ycap)
            elo, ehi = sorted((cal.value(ylo), cal.value(yhi)))
            out[label] = {"points": [], "countable": False,
                          "bar": {"mean": [mv, min(mlo, mv), max(mhi, mv)],
                                  "error": [ev, min(elo, ev), max(ehi, ev)]}}
    return {"groups": out}
