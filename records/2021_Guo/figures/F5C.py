"""Fig. 5C (p. 10): Ca2+ amplitude, y axis "GCamP Intensity (RFU)"; raster image. Settings for _f5.read_panel: y ticks, groups
left to right, error-bar colour, and the evidence items that use the groups.
"""
from _f5 import CF_GROUPS, read_panel

TICKS = [4000, 3000, 2000, 1000, 0]
ITEMS = {
    "F5C_d9_omnibus": ["s5d9", "s15d9", "s30d9"],
    "F5C_d16_30v5": ["s30d16", "s5d16"],
    "F5C_d16_30v15": ["s30d16", "s15d16"],
    "F5C_d16_15v5": ["s15d16", "s5d16"],
}


def read(fig):
    return read_panel(fig, TICKS, CF_GROUPS, ITEMS, "black")[0]
