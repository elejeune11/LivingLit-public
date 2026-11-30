"""Fig. 6H (p. 12): y axis "Cross Sectional Area (μm2)"; raster image, blue discs (one per cell; legend n > 100) over
open black bars, red SD error bars. Settings for _f6.read_panel: y ticks, groups left
to right, and the evidence items that use the groups.
"""
from _f6 import read_panel

TICKS = [250, 200, 150, 100, 50, 0]
GROUPS = [
    ("k5", "5 kPa", 11.0),
    ("k15", "15 kPa", 11.0),
    ("k30", "30 kPa", 11.0),
]
ITEMS = {
    "F6H_30v5": ["k30", "k5"],
    "F6H_15v5": ["k15", "k5"],
    "F6H_30v15": ["k30", "k15"],
}


def read(fig):
    return read_panel(fig, TICKS, GROUPS, ITEMS)[0]
