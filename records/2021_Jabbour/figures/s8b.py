"""Supplemental Figure S8B (supplement page 20), bar chart "CD45 Control (cells/mm2)", y axis "% Area":
D0, W1, W2, W3, W4 (Control, non-infarcted) and W1, W2, W4, SHAM (MI).

The whole of Fig. S8 is one embedded raster image (no vector objects, no extractable words); its native
resolution is about 190 dpi, rendered here at 300 dpi.

Markers are not counted in any group (countable: false). Every group the items S8_control and S8_mi link to
has markers that touch: D0's circles touch each other, the bar and the x axis; SHAM's circles merge into one
cluster on the bar; in the pooled weeks 1-4 groups, Control W1, W2 and W4 have markers on the x axis, bar
outline or error bar, and MI W1's single square sits on its bar top. So only bars are read:
- mean: the top edge of each bar's outline (rows whose dark run spans the bar's width);
- error: the upper error cap, read only for the groups in ERROR (caps checked by eye to be separate from any
  marker). Other groups have no visible cap (Control W3, MI W1, MI W2) or a cap merged with markers
  (Control W2, SHAM). The legend does not say SEM or SD.
Week bars (Control W1-W4, MI W1/W2/W4) carry x = week: the record's groups pool weeks 1-4 (ctrl_w14,
mi_w14), whose mean cannot be built from weekly bar means without weekly n, so these bars are kept as
readings only.

Axis: y ticks 0-800 step 200 (tick labels are raster text, so their values are written here as printed);
major ticks are the long dark segments left of the y-axis line (minor ticks are shorter). Group x positions
are the x-axis tick marks below the axis, in plotted order. Each line's value is the centre of its row block;
its interval spans the block plus the raster uncertainty and calibration misfit.
"""
import numpy as np

from livinglit.figures.source import calibrate, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
TICK_VALUES = [800, 600, 400, 200, 0]  # top to bottom, as printed
# plotted order of the x-axis ticks -> (label, week or None)
GROUPS = [("d0", None), ("c_w1", 1), ("c_w2", 2), ("c_w3", 3), ("c_w4", 4),
          ("mi_w1", 1), ("mi_w2", 2), ("mi_w4", 4), ("sham", None)]
ERROR = {"d0", "c_w1", "c_w4", "mi_w4"}  # groups whose upper cap stands clear of markers (checked by eye)
BLACK = 110  # grey level below which a pixel is dark
INK = 200  # grey level below which a pixel is ink: caps are thin (MI W4 has one dark row and two grey ones)
AXIS_MIN = 300  # px: only the axis lines are this long
MAJOR_TICK = 14  # px: major y ticks are ~22 px, minor ~5 px
BAR_HALF = 30  # px half-width of the window around a group's tick (bars are ~50 px wide, ticks ~75 px apart)
BAR_MIN = 40  # px: a bar's top outline spans ~48-51 px; markers <= 18 px, caps ~26 px
CAP = (23, 32)  # px: ink run of an error cap (~26 px); single markers are <= 20 px wide with their grey edge
CAP_CENTRE = 4  # px: a cap's run is centred on the group's tick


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


def _run_at(row, c):
    """(start, end) of the dark run through index c, or None."""
    if not row[c]:
        return None
    a = b = c
    while a > 0 and row[a - 1]:
        a -= 1
    while b < len(row) - 1 and row[b + 1]:
        b += 1
    return a, b


def read(fig):
    img, scale = fig.render(DPI)
    grey = img[..., :3].astype(int).mean(2)
    dark, ink = grey < BLACK, grey < INK
    h, w = dark.shape
    vruns = [_longest_run(dark[:, x]) for x in range(w)]
    yaxis = [b for b in _blocks([x for x in range(w) if vruns[x] >= AXIS_MIN]) if b[0] < w // 4]
    assert len(yaxis) == 1, yaxis
    ax = yaxis[0][0]
    tick = dark[:, ax - MAJOR_TICK - 6:ax].sum(1)
    ticks = [float(np.mean(b)) for b in _blocks([y for y in range(h) if tick[y] >= MAJOR_TICK])]
    assert len(ticks) == len(TICK_VALUES), ticks
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    hruns = [_longest_run(dark[y, ax:]) for y in range(h)]
    xaxis = _blocks([y for y in range(h) if hruns[y] >= AXIS_MIN])
    assert len(xaxis) == 1, xaxis
    x_top, x_bot = xaxis[0][0], xaxis[0][-1]
    below = dark[x_bot + 6:x_bot + 14, ax + 5:].sum(0)
    xticks = [ax + 5 + float(np.mean(b)) for b in _blocks([x for x in range(len(below)) if below[x] >= 8])]
    assert len(xticks) == len(GROUPS), xticks
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    def interval(block):
        v = cal.value(float(np.mean(block)))
        lo, hi = sorted((cal.value(block[0] - unc), cal.value(block[-1] + unc)))
        return [v, min(lo, v), max(hi, v)]

    # bar tops: the first long-run block of each bar; outline thickness from bars whose top stands clear
    tops = {}
    for (label, _), cx in zip(GROUPS, xticks):
        c = int(round(cx))
        win = dark[:x_top, c - BAR_HALF:c + BAR_HALF + 1]
        rows = [y for y in range(win.shape[0]) if _longest_run(win[y]) >= BAR_MIN]
        assert rows, label
        tops[label] = _blocks(rows)[0]
    clear = [len(b) for b in tops.values() if b[-1] < x_top - 1]
    outline = max(set(clear), key=clear.count)  # the usual top-outline thickness
    out = {}
    for (label, week), cx in zip(GROUPS, xticks):
        c = int(round(cx))
        top = tops[label]
        if top[-1] >= x_top - 1 or len(top) > outline + 1:  # merged with the axis or a marker below it
            top = list(range(top[0], top[0] + outline))
        bar = {"mean": interval(top)}
        if label in ERROR:
            caps = []
            for y in range(top[0] - 2):
                r = _run_at(ink[y], c) or _run_at(ink[y], c - 1) or _run_at(ink[y], c + 1)
                if r and CAP[0] <= r[1] - r[0] + 1 <= CAP[1] and abs((r[0] + r[1]) / 2 - cx) <= CAP_CENTRE:
                    caps.append(y)
            caps = [b for b in _blocks(caps) if len(b) >= 2]
            assert len(caps) == 1, (label, caps)  # one upper cap above the bar top
            bar["error"] = interval(caps[0])
        if week is not None:
            bar["x"] = week
        out[label] = {"points": [], "countable": False, "bar": bar}
    return {"groups": out}
