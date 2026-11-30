"""Fig. 5F (p. 10): Ca2+ tau75, y axis "Time (ms)"; raster image. Settings for _f5.read_panel: y ticks, groups
left to right, error-bar colour, and the evidence items that use the groups.
"""
from _f5 import CF_GROUPS, read_panel

TICKS = [800, 600, 400, 200, 0]
ITEMS = {
    "F5F_d9_30v15": ["s30d9", "s15d9"],
    "F5F_d16_30v5": ["s30d16", "s5d16"],
    "F5F_d16_30v15": ["s30d16", "s15d16"],
    "F5F_d16_15v5": ["s15d16", "s5d16"],
}


def read(fig):
    return read_panel(fig, TICKS, CF_GROUPS, ITEMS, "black")[0]
