"""2018_Archer Fig. 1d, CK-MB panel (raster, page 2): unstimulated Day 14 and Day 21 medians.

Individual markers merge into one band on the zero line, so no points are read; each bar's median is the
band. Tick labels of the axis segment below the break, as printed: 10000, 5000, 0.
"""
from _util import read_median_bars

LOWER_TICKS = [10000.0, 5000.0, 0.0]
BARS = {"Day 14": (401.8, 424.6), "Day 21": (443.8, 467.1)}  # x range inside each bar, page pt


def read(fig):
    return read_median_bars(fig, LOWER_TICKS, BARS)
