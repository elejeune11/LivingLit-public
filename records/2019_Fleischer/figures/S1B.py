"""Fig. S1B (mmc1.pdf p. 9): Oct3/4-positive cells / %, hiPSC p37 - p120, raster.

Nine grey dots over a black mean line with SD-style error bar. Several dots touch each
other or are cut by the black lines, so not every marker stands alone: points are not
countable (countable: false) and only the mean line and the upper end of the error bar
are read. The axis is calibrated from the six major tick marks (90 ... 100, step 2).
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask

DPI = 300
MAJOR_VALUES = [100, 98, 96, 94, 92, 90]  # labels of the long ticks, top to bottom


def _groups(rows):
    """Consecutive row indices grouped; returns the centre of each group."""
    out, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    return [float(np.mean(g)) for g in out]


def _longest_run(row):
    best, run = 0, 0
    for v in row:
        run = run + 1 if v else 0
        best = max(best, run)
    return best


def read(fig):
    img, scale = fig.render(DPI)
    dark = dark_mask(img, 60)
    axis = int(np.argmax(dark.sum(axis=0)))  # the y-axis line is the darkest column

    # tick marks: black runs to the left of the axis line; major ticks are the long ones
    left = []
    for y in range(dark.shape[0]):
        run, x = 0, axis - 1
        while x >= 0 and dark[y, x]:
            run += 1
            x -= 1
        left.append(run)
    major = _groups([y for y, r in enumerate(left) if r >= 7])
    if len(major) != len(MAJOR_VALUES):
        raise ValueError(f"expected {len(MAJOR_VALUES)} major ticks, found {len(major)}")
    to_pt = lambda py: fig.to_page(0, py, scale)[1]
    cal = calibrate([(to_pt(py), v) for py, v in zip(major, MAJOR_VALUES)])

    # horizontal black lines right of the axis: mean line is the longest, caps are shorter
    plot = dark[: int(major[-1]) - 4, axis + 6:]  # above the x-axis line
    runs = [_longest_run(plot[y]) for y in range(plot.shape[0])]
    longest = max(runs)
    mean_rows = _groups([y for y, r in enumerate(runs) if r >= 0.9 * longest])
    cap_rows = _groups([y for y, r in enumerate(runs) if 0.45 * longest <= r < 0.75 * longest])
    if len(mean_rows) != 1 or len(cap_rows) != 2:
        raise ValueError(f"mean line {mean_rows}, caps {cap_rows}")
    mean_y, upper_y = mean_rows[0], min(cap_rows)

    u = 0.6 * (DPI / 300) / scale  # 0.6 px at 300 dpi, in pt

    def triple(py):
        pos = to_pt(py)
        lo, hi = cal.interval(pos, u)
        return [cal.value(pos), lo - cal.residual, hi + cal.residual]

    return {"groups": {"ipsc": {"points": [], "countable": False,
                                "bar": {"mean": triple(mean_y), "error": triple(upper_y)}}}}
