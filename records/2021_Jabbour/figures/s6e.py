"""Supplemental Figure S6E (supplement page 18), dot plot "Cell Retention (MI)": % of Troponin T positive cells at
Day Zero, One Week, Two Weeks and Four Weeks in EHTs grafted onto MI hearts.

The whole of Fig. S6 is one embedded raster image (no vector objects, no extractable words). Read here: Day Zero
and Four Weeks (the groups of item S6_retention_mi). The figure has no control-heart group, so the ctrl_w4 group
of S6_retention_vs_control is not in it.

Markers are not counted (countable: false). Day Zero: six circles at 100 (normalised) touch each other in one
row; there is no visible mean line or error bar, so the value is the centre of the marker row, read as the mean.
Four Weeks: diamonds sit on the upper SEM cap, behind the lower cap and on the x axis; read the black mean line
and the grey upper error cap (the legend does not say SEM or SD).

Axis: y ticks 0-100 step 20 (tick labels are raster text, so their values are written here as printed); tick
positions are short dark segments left of the y-axis line. Group x positions are the x-axis tick marks.
Each line's value is the centre of its row block; its interval spans the whole block plus the raster
uncertainty and calibration misfit.
"""
import numpy as np

from livinglit.figures.source import calibrate, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
TICK_VALUES = [100, 80, 60, 40, 20, 0]  # top to bottom, as printed
GROUPS = {"d0": 0, "w4": 3}  # label -> index of the x-axis tick (Day Zero, One, Two, Four Weeks)
BLACK = 95  # grey level below which a pixel is black (markers, mean line, axes)
GREY = (95, 200)  # grey level of the error caps
AXIS_MIN = 300  # px: the axis lines are the only dark runs this long
D0_HALF = 90  # px half-width of the window holding Day Zero's row of six circles
W4_HALF = 45  # px half-width of the window around Four Weeks' tick
MEAN_MIN = 60  # px: Four Weeks' mean line is ~75 px wide; caps ~50 px, diamonds <= 18 px
CAP_MIN = 35
TOP_MARGIN = 15  # px above the 100 tick kept (a marker at 100 reaches ~9 px above it)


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
    black = grey < BLACK
    h, w = black.shape
    vruns = [_longest_run(black[:, x]) for x in range(w)]
    yaxis = _blocks([x for x in range(w) if vruns[x] >= AXIS_MIN])
    assert len(yaxis) == 1, yaxis
    ax = yaxis[0][0]
    tick = black[:, ax - 10:ax].sum(1)
    ticks = [float(np.mean(b)) for b in _blocks([y for y in range(h) if tick[y] >= 8])]
    assert len(ticks) == len(TICK_VALUES), ticks
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    hruns = [_longest_run(black[y, ax:]) for y in range(h)]
    xaxis = [b for b in _blocks([y for y in range(h) if hruns[y] >= AXIS_MIN]) if b[0] > ticks[-1] - 5]
    assert len(xaxis) == 1, xaxis
    x0 = xaxis[0][0]
    below = black[xaxis[0][-1] + 2:xaxis[0][-1] + 10, ax + 5:].sum(0)
    xticks = [ax + 5 + float(np.mean(b)) for b in _blocks([x for x in range(len(below)) if below[x] >= 6])]
    assert len(xticks) == 4, xticks
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    def interval(block):
        y = float(np.mean(block))
        lo, hi = sorted((cal.value(block[0] - unc), cal.value(block[-1] + unc)))
        v = cal.value(y)
        return [v, min(lo, v), max(hi, v)]

    top = int(ticks[0] - TOP_MARGIN)  # rows above this hold only the significance bracket
    out = {}
    # Day Zero: the row of touching circles (rows whose black run inside the window is long)
    cx = int(round(xticks[GROUPS["d0"]]))
    win = black[top:x0 - 2, max(ax + 3, cx - D0_HALF):cx + D0_HALF + 1]
    rows = _blocks([y for y in range(win.shape[0]) if win[y].sum() >= 20])
    rows = [b for b in rows if len(b) >= 8]
    assert len(rows) == 1, rows  # one marker row
    out["d0"] = {"points": [], "countable": False, "bar": {"mean": interval([y + top for y in rows[0]])}}
    # Four Weeks: black mean line and grey upper cap above it
    cx = int(round(xticks[GROUPS["w4"]]))
    bw = black[top:x0 - 2, cx - W4_HALF:cx + W4_HALF + 1]
    gw = (grey[top:x0 - 2, cx - W4_HALF:cx + W4_HALF + 1] >= GREY[0]) & \
         (grey[top:x0 - 2, cx - W4_HALF:cx + W4_HALF + 1] < GREY[1])
    mean = _blocks([y for y in range(bw.shape[0]) if _longest_run(bw[y]) >= MEAN_MIN])
    assert len(mean) == 1, mean
    mean = [y + top for y in mean[0]]
    caps = _blocks([y for y in range(gw.shape[0]) if _longest_run(gw[y] | bw[y]) >= CAP_MIN
                    and gw[y].sum() >= 15 and y + top < mean[0] - 2])
    # (grey count, not a grey run: the cap's middle row is broken by dark compression specks)
    caps = [b for b in caps if len(b) >= 2]
    assert len(caps) == 1, caps  # one upper cap above the mean line
    out["w4"] = {"points": [], "countable": False,
                 "bar": {"mean": interval(mean), "error": interval([y + top for y in caps[0]])}}
    return {"groups": out}
