"""Fig. S9A (SI p. 13): Ca2+ tau30, spontaneous beating, day 9 and day 16, y axis "Time (ms)"; raster image.
Settings for _s9.read_panel: y ticks, groups left to right, error-bar colour, and the evidence items that use them.
"""
from _s9 import SPONT, read_panel

TICKS = [500, 400, 300, 200, 100, 0]
ITEMS = {
    "S9_30_s30d9vs15d9": ["s30d9", "s15d9"],
    "S9_30_s30d16vs5d16": ["s30d16", "s5d16"],
    "S9_30_s30d16vs15d16": ["s30d16", "s15d16"],
    "S9_30_s15d16vs5d16": ["s15d16", "s5d16"],
}


def read(fig):
    return read_panel(fig, TICKS, SPONT, ITEMS, "black")[0]
