"""Fig. 5J (p. 10): day 16 Ca2+ tau75 at 1.5 Hz, y axis "Time (ms)" from 200; raster image. Settings for _f5.read_panel: y ticks, groups
left to right, error-bar colour, and the evidence items that use the groups.
"""
from _f5 import HJ_GROUPS, read_panel

TICKS = [350, 300, 250, 200]
ITEMS = {
    "F5J_30v5": ["p30d16", "p5d16"],
    "F5J_30v15": ["p30d16", "p15d16"],
}


def read(fig):
    return read_panel(fig, TICKS, HJ_GROUPS, ITEMS, "red")[0]
