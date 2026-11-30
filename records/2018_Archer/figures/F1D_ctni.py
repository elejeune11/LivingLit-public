"""2018_Archer Fig. 1d, cTnI panel (raster, page 2): unstimulated Day 14 and Day 21 medians.

Individual markers merge into one band on the zero line, so no points are read; each bar's median is the
band. Tick labels of the axis segment below the break, as printed: 2000, 1500, 1000, 500, 0.
"""
from _util import read_median_bars

LOWER_TICKS = [2000.0, 1500.0, 1000.0, 500.0, 0.0]
BARS = {"Day 14": (401.8, 427.0), "Day 21": (447.4, 472.6)}  # x range inside each bar, page pt


def read(fig):
    return read_median_bars(fig, LOWER_TICKS, BARS)
