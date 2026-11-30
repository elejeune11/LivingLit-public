"""Fig. 3C (page 5), dot plot "Capillary Density": capillary density per mm2 at Day Zero, Week One .. Week Four,
mean +- SEM (legend).

The whole of Fig. 3 is one embedded raster image (~300 dpi; no vector objects, no extractable words). Read here:
Day Zero and Week Four (the groups of item F3C_w4).

Markers are not counted (countable: false): at Week Four two of the seven triangles sit on the SEM stem
(between the caps and the mean line), and at Day Zero the dots sit on the x axis and touch each other.
Read per group: Week Four's mean line and upper SEM cap; Day Zero has no mean line or error bar apart from
the axis, so its value is the vertical centre of the marker row (columns where the dots are taller than the
axis line), its interval spanning the dots' full row block.

Axis: y ticks 0-500 step 100 (tick labels are raster text, so their values are written here as printed);
tick positions are short dark segments left of the y-axis line. Group x positions are the x-axis tick marks.
Each line's value is the centre of its row block; its interval spans the whole block plus the raster
uncertainty and calibration misfit.
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
TICK_VALUES = [500, 400, 300, 200, 100, 0]  # top to bottom, as printed
GROUPS = {"d0": 0, "w4": 4}  # label -> index of the x-axis tick (Day Zero .. Week Four)
HALF = 30  # px half-width of the window around a group's tick searched for its lines
MEAN_MIN = 40  # px: a mean line is >= 40 px wide (caps ~30 px, markers ~10 px)
CAP_MIN = 20
CENTRED = 4  # px: a cap's run is centred on the group's tick (the significance line ends at it)


def _blocks(rows):
    out = []
    for y in rows:
        if out and y == out[-1][-1] + 1:
            out[-1].append(y)
        else:
            out.append([y])
    return out


def _runs(row):
    """(start, end) of each run of True in a 1-D boolean array."""
    out, start = [], None
    for i, v in enumerate(list(row) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128)
    h, w = m.shape
    cols = m.sum(0)
    axis = _blocks([x for x in range(w) if cols[x] > 0.5 * h])
    assert len(axis) == 1, axis
    ax = axis[0][0]
    tick = m[:, ax - 10:ax - 1].sum(1)
    ticks = [float(np.mean(b)) for b in _blocks([y for y in range(h) if tick[y] >= 7])]
    assert len(ticks) == len(TICK_VALUES), ticks
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    rows = m.sum(1)
    long_rows = _blocks([y for y in range(h) if rows[y] > 0.6 * (w - ax)])
    assert len(long_rows) == 2, long_rows  # the ** significance line and the x axis (lowest)
    xa0, xa1 = long_rows[-1][0], long_rows[-1][-1]
    below = m[xa1 + 3:xa1 + 12, ax + 3:].sum(0)
    xticks = [ax + 3 + float(np.mean(b)) for b in _blocks([x for x in range(len(below)) if below[x] >= 7])]
    assert len(xticks) == 5, xticks
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    def interval(block):
        y = (block[0] + block[-1]) / 2
        lo, hi = sorted((cal.value(block[0] - unc), cal.value(block[-1] + unc)))
        v = cal.value(y)
        return [v, min(lo, v), max(hi, v)]

    out = {}
    for label, ti in GROUPS.items():
        cx = int(round(xticks[ti]))
        x0 = cx - HALF
        if label == "d0":
            # columns where the dark block around the axis is taller than the axis line itself
            win = m[xa0 - 8:xa1 + 9, x0:cx + HALF + 1]
            thick = xa1 - xa0 + 1
            tall = [x for x in range(win.shape[1]) if win[:, x].sum() > thick + 1 and abs(x - HALF) > 2]
            assert len(tall) >= 10, tall
            rs = [y for y in range(win.shape[0]) if win[y, tall].any()]
            block = list(range(xa0 - 8 + rs[0], xa0 - 8 + rs[-1] + 1))
            out[label] = {"points": [], "countable": False, "bar": {"mean": interval(block)}}
            continue
        win = m[:xa0 - 2, x0:cx + HALF + 1]
        mean_rows, cap_rows = [], []
        for y in range(win.shape[0]):
            for a, b in _runs(win[y]):
                n = b - a + 1
                centre = x0 + (a + b) / 2
                if abs(centre - cx) > CENTRED:
                    continue
                if n >= MEAN_MIN:
                    mean_rows.append(y)
                elif n >= CAP_MIN:
                    cap_rows.append(y)
        mean_blocks = _blocks(mean_rows)
        assert len(mean_blocks) == 1, mean_blocks
        mean = mean_blocks[0]
        caps = [b for b in _blocks([y for y in cap_rows if y < mean[0] - 2]) if len(b) >= 2]
        assert len(caps) == 1, caps  # one upper cap above the mean line
        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": interval(mean), "error": interval(caps[0])}}
    return {"groups": out}
