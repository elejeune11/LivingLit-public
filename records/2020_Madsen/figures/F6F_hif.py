"""Fig. 6F (main PDF p. 10): HIF-1α protein normalized to ERK1/2, dot per EHT with mean±SEM.

The panel is part of one embedded raster image (~300 dpi). Tick labels are raster, so the y axis is
calibrated from the five tick marks (0.0-0.8, labels read off the panel) found as short dark runs
left of the y axis. Each group is a mean line (~48 px wide at 300 dpi) with SEM whiskers (~27 px)
joined by a ~5-6 px vertical line; dots are discs ~11 px across.

A group's dots are returned only if every dot stands alone: the colour component that holds the
mean line and SEM bar must contain nothing but those lines (pixels outside the line rows and the
central vertical band are counted; more than a stray few means a dot is merged). Otherwise only
the mean and the upper end of the SEM bar are returned and the group is not countable.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
UNC_PX = 0.6
BLUE = (150, 185, 230)    # DNMT3A-/- #1
ORANGE = (245, 125, 35)   # isogenic control
TOL = 60
LABELS = {BLUE: ["ko1_lds", "ko1_ctrl", "ko1_dia"], ORANGE: ["iso_lds", "iso_ctrl", "iso_dia"]}
TICK_VALUES = [0.8, 0.6, 0.4, 0.2, 0.0]   # top to bottom
EXCESS_MAX = 4                            # rows beyond the line template tolerated at line ends


def _runs(rows):
    out, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    return out


def _axis(img):
    d = dark_mask(img, 100)
    col = int(np.argmax(d.sum(0)))                # the y axis line
    axis_cols = [c for c in range(col - 6, col + 7) if d[:, c].sum() > 0.8 * d[:, col].sum()]
    left = min(axis_cols)
    strip = d[:, left - 14:left - 1].sum(1)       # tick marks, just left of the axis
    ticks = [float(np.mean(r)) for r in _runs([i for i, v in enumerate(strip) if v >= 10])]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    return ticks, left


def read(fig):
    img, scale = fig.render(DPI)
    ticks, axis_x = _axis(img)
    marks = [(fig.to_page(0, y, scale)[1], v) for y, v in zip(ticks, TICK_VALUES)]
    cal = calibrate(marks)
    unc = UNC_PX / scale
    res = cal.residual

    def val(py_px, at_x_px):
        px, py = fig.to_page(at_x_px, py_px, scale)
        p = point(cal, py, unc, (px, py))
        p["lo"] -= res
        p["hi"] += res
        return p

    groups = {}
    for rgb, labels in LABELS.items():
        m = colour_mask(img, rgb, TOL)
        m[:, :axis_x] = False                     # legend and axis label lie left of the axis
        comps = blobs(m, min_area=4)
        # mean lines: components wider than 40 px
        bars = sorted([c for c in comps if c["box"][2] >= 40], key=lambda c: c["x"])
        if len(bars) != len(labels):
            raise ValueError(f"expected {len(labels)} mean lines, found {len(bars)}")
        for label, b in zip(labels, bars):
            x0, y0, w, h = b["box"]
            cx = x0 + w / 2.0
            sub = m[y0:y0 + h, x0:x0 + w]
            width = sub.sum(1)
            mean_rows = [y0 + i for i, v in enumerate(width) if v >= 40]
            whisk_rows = [y0 + i for i, v in enumerate(width) if 20 <= v < 40]
            mean_run = max(_runs(mean_rows), key=len)
            whisk_runs = [r for r in _runs(whisk_rows) if len(r) >= 3]
            upper = [r for r in whisk_runs if np.mean(r) < np.mean(mean_run)]
            mean_y = float(np.mean(mean_run))
            # line template: the mean and whisker rows plus the central vertical band (5-6 px);
            # count the other rows that reach beyond the band (a merged dot, ~11 px wide, adds 6-9 such rows)
            line_rows = set()
            for r in [mean_run] + whisk_runs:
                line_rows.update(r)
            xs = np.arange(x0, x0 + w)
            excess = 0
            for i in range(h):
                if y0 + i in line_rows:
                    continue
                on = xs[sub[i]]
                excess += int(np.any(np.abs(on - cx) > 3.5))
            # a dot hidden under the mean line pokes out above and below it (rows >= 7 px wide on both
            # sides, where the vertical line alone is 5-6 px): counts as a merged dot
            above = int(m[mean_run[0] - 1, x0:x0 + w].sum())
            below = int(m[mean_run[-1] + 1, x0:x0 + w].sum())
            if above >= 7 and below >= 7:
                excess += EXCESS_MAX + 1
            bar = {"mean": [0, 0, 0]}
            mv = val(mean_y, cx)
            bar["mean"] = [mv["value"], mv["lo"], mv["hi"]]
            if upper:
                uy = float(np.mean(min(upper, key=lambda r: np.mean(r))))
                ev = val(uy, cx)
                bar["error"] = [ev["value"], ev["lo"], ev["hi"]]
            g = {"bar": bar}
            if excess > EXCESS_MAX:
                g["points"], g["countable"] = [], False
            else:
                lone = [c for c in comps if c is not b and abs(c["x"] - cx) <= 15
                        and 60 <= c["area"] <= 150 and c["box"][2] <= 14 and c["box"][3] <= 14]
                lone.sort(key=lambda c: c["y"])
                g["points"] = [val(c["y"], c["x"]) for c in lone]
                g["countable"] = True
            g["_excess"] = excess
            groups[label] = g
    # rows beyond the line template per group at the time of writing: ko1_dia 0 (no merged dot);
    # ko1_ctrl 9, iso_lds 6, iso_ctrl 7, iso_dia 10 (a merged dot); ko1_lds 3, but its mean line pokes out
    # above (8 px) and below (9 px), a dot hidden under it (its SEM fits n=3, not the two lone dots)
    for g in groups.values():
        g.pop("_excess")
    return {"groups": groups}
