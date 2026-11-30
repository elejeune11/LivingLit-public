"""Fig. 6C (p. 12): y axis "Nuclear Alignment"; raster image, blue discs (one per sample; the legend gives no n) over open
black bars, red SD error bars. Settings for _f6.read_panel: y ticks, groups left to
right, and the evidence items that use the groups.
"""
from _f6 import read_panel

TICKS = [1.5, 1.0, 0.5, 0.0]
GROUPS = [
    ("k5", "5 kPa", 14.0),
    ("k15", "15 kPa", 14.0),
    ("k30", "30 kPa", 14.0),
]
ITEMS = {
    "F6C_30v5": ["k30", "k5"],
    "F6C_15v5": ["k15", "k5"],
    "F6C_30v15": ["k30", "k15"],
}
NO_BAR = ("k30",)  # the 30 kPa bar top line is hidden under its discs


def read(fig):
    return read_panel(fig, TICKS, GROUPS, ITEMS, NO_BAR)[0]
