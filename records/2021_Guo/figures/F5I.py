"""Fig. 5I (p. 10): day 16 upstroke duration at 1.5 Hz, y axis "Time (ms)" from 100; raster image. Settings for _f5.read_panel: y ticks, groups
left to right, error-bar colour, and the evidence items that use the groups.
"""
from _f5 import HJ_GROUPS, read_panel

TICKS = [180, 160, 140, 120, 100]
ITEMS = {
    "F5I_15v5": ["p15d16", "p5d16"],
    "F5I_30v15": ["p30d16", "p15d16"],
    "F5I_30v5": ["p30d16", "p5d16"],
}


def read(fig):
    return read_panel(fig, TICKS, HJ_GROUPS, ITEMS, "red")[0]
