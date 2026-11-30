"""Fig. S9C (SI p. 13): Ca2+ tau50, spontaneous beating, day 9 and day 16, y axis "Time (ms)"; raster image.
Settings for _s9.read_panel: y ticks, groups left to right, error-bar colour, and the evidence items that use them.
"""
from _s9 import SPONT, read_panel

TICKS = [600, 400, 200, 0]
ITEMS = {
    "S9_50_s30d9vs15d9": ["s30d9", "s15d9"],
    "S9_50_s30d16vs5d16": ["s30d16", "s5d16"],
    "S9_50_s30d16vs15d16": ["s30d16", "s15d16"],
    "S9_50_s15d16vs5d16": ["s15d16", "s5d16"],
}


def read(fig):
    return read_panel(fig, TICKS, SPONT, ITEMS, "black")[0]
