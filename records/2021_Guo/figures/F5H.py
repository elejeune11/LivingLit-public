"""Fig. 5H (p. 10): day 16 integrated Ca2+ flux at 1.5 Hz, y axis "Integrated GCamP (RFU*s)"; raster image. Settings for _f5.read_panel: y ticks, groups
left to right, error-bar colour, and the evidence items that use the groups.
"""
from _f5 import HJ_GROUPS, read_panel

TICKS = [1500, 1000, 500, 0]
ITEMS = {
    "F5H_30v5": ["p30d16", "p5d16"],
    "F5H_30v15": ["p30d16", "p15d16"],
}


def read(fig):
    return read_panel(fig, TICKS, HJ_GROUPS, ITEMS, "red")[0]
