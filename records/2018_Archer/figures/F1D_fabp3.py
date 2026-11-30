"""2018_Archer Fig. 1d, FABP-3 panel (raster, page 2): unstimulated Day 14 and Day 21 medians.

About 15 markers per group are visible for a printed n of > 34, and several touch, so no points are read;
each bar's median is read from its top line. Tick labels of the axis segment below the break, as printed:
5000, 2500, 0.
"""
from _util import read_median_bars

LOWER_TICKS = [5000.0, 2500.0, 0.0]
BARS = {"Day 14": (402.0, 427.7), "Day 21": (446.4, 472.4)}  # x range inside each bar, page pt


def read(fig):
    return read_median_bars(fig, LOWER_TICKS, BARS)
