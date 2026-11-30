"""Fig. 2E (page 4), dot plot "Cardiomyocyte Retention": % of troponin T positive cells at Day Zero, One, Two,
Three and Four Weeks, mean +- SEM (legend).

The whole of Fig. 2 is one embedded raster image (no vector objects, no extractable words). Read here: Day Zero,
Two Weeks and Four Weeks (the groups of items F2E_w2 and F2E_w4).

Markers are not counted (countable: false): at Two Weeks only 5 triangles are visible for n = 6 (one lies under
the grey bar) and at Four Weeks diamonds sit on both SEM caps and on the x axis. Read per group: the mean line
and the upper SEM cap (Two/Four Weeks); at Day Zero the values are normalised to 100 and markers and mean
overlap in one black line with no error bar, so only that line is read as the mean.

Axis: y ticks 0-120 step 20 (tick labels are raster text, so their values are written here as printed); tick
positions are short dark segments left of the y-axis line. Group x positions are the x-axis tick marks.
Each line's value is the centre of its row block; its interval spans the whole block (thick rounded caps at
Two Weeks are 8 rows) plus the raster uncertainty and calibration misfit.
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
TICK_VALUES = [120, 100, 80, 60, 40, 20, 0]  # top to bottom, as printed
GROUPS = {"d0": 0, "w2": 2, "w4": 4}  # label -> index of the x-axis tick (Day Zero .. Four Weeks)
HALF = 30  # px half-width of the window around a group's tick searched for its lines
GREY = (95, 185)  # grey level of the bar lines (markers are black, cores < 30)
BLACK = 95
MEAN_MIN = 45  # px: a mean line is >= 45 px wide (caps ~28-31 px, markers ~15 px)
CAP_MIN, CAP_MAX = 22, 40


def _blocks(rows):
    out = []
    for y in rows:
        if out and y == out[-1][-1] + 1:
            out[-1].append(y)
        else:
            out.append([y])
    return out


def _longest_run(row):
    best = cur = 0
    for v in row:
        cur = cur + 1 if v else 0
        best = max(best, cur)
    return best


def read(fig):
    img, scale = fig.render(DPI)
    grey = img[..., :3].astype(int).mean(2)
    m = dark_mask(img, 128)
    h, w = m.shape
    cols = m.sum(0)
    axis = [b for b in _blocks([x for x in range(w) if cols[x] > 300])]
    assert len(axis) == 1, axis
    ax = axis[0][0]
    tick = m[:, ax - 12:ax - 2].sum(1)
    ticks = [float(np.mean(b)) for b in _blocks([y for y in range(h) if tick[y] >= 8])]
    assert len(ticks) == len(TICK_VALUES), ticks
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    xaxis = _blocks([y for y in range(h) if m[y].sum() > 300])
    assert len(xaxis) == 1, xaxis
    below = m[xaxis[0][-1] + 1:xaxis[0][-1] + 15, :].sum(0)
    xticks = [float(np.mean(b)) for b in _blocks([x for x in range(w) if below[x] >= 8])]
    assert len(xticks) == 5, xticks
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    def interval(block):
        y = float(np.mean(block))
        lo, hi = sorted((cal.value(block[0] - unc), cal.value(block[-1] + unc)))
        v = cal.value(y)
        return [v, min(lo, v), max(hi, v)]

    out = {}
    for label, ti in GROUPS.items():
        cx = int(round(xticks[ti]))
        win = grey[:xaxis[0][0], cx - HALF:cx + HALF + 1]
        if label == "d0":
            rows = [y for y in range(win.shape[0]) if _longest_run(win[y] < BLACK) >= MEAN_MIN]
            blocks = _blocks(rows)
            assert len(blocks) == 1, blocks
            out[label] = {"points": [], "countable": False, "bar": {"mean": interval(blocks[0])}}
            continue
        g = (win >= GREY[0]) & (win <= GREY[1])
        runs = [_longest_run(g[y]) for y in range(g.shape[0])]
        mean_blocks = _blocks([y for y, r in enumerate(runs) if r >= MEAN_MIN])
        assert len(mean_blocks) == 1, mean_blocks
        mean = mean_blocks[0]
        caps = _blocks([y for y, r in enumerate(runs) if CAP_MIN <= r < MEAN_MIN and y < mean[0] - 2])
        caps = [b for b in caps if len(b) >= 2]
        assert len(caps) == 1, caps  # one upper cap above the mean line
        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": interval(mean), "error": interval(caps[0])}}
    return {"groups": out}
