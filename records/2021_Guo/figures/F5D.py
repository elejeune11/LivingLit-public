"""Fig. 5D (p. 10): integrated Ca2+ flux, y axis "Integrated GCamP (RFU*s)"; raster image. Settings for _f5.read_panel: y ticks, groups
left to right, error-bar colour, and the evidence items that use the groups.
"""
from _f5 import CF_GROUPS, read_panel

TICKS = [2000, 1500, 1000, 500, 0]
ITEMS = {
    "F5D_d9_30v5": ["s30d9", "s5d9"],
    "F5D_d9_30v15": ["s30d9", "s15d9"],
    "F5D_d9_15v5": ["s15d9", "s5d9"],
    "F5D_d16_30v5": ["s30d16", "s5d16"],
    "F5D_d16_30v15": ["s30d16", "s15d16"],
    "F5D_d16_15v5": ["s15d16", "s5d16"],
}


def read(fig):
    return read_panel(fig, TICKS, CF_GROUPS, ITEMS, "black")[0]
