"""Fig. 6E (p. 12): y axis "Sarcomere Organization Score"; raster image, blue discs (one per μHM) over open black bars,
red SD error bars. Settings for _f6.read_panel: y ticks, groups left to right,
and the evidence items that use the groups.
"""
from _f6 import read_panel

TICKS = [0.005, 0.004, 0.003, 0.002, 0.001, 0.000]
GROUPS = [
    ("k5", "5 kPa", 14.0),
    ("k15", "15 kPa", 14.0),
    ("k30", "30 kPa", 14.0),
]
ITEMS = {
    "F6E_30v5": ["k30", "k5"],
    "F6E_15v5": ["k15", "k5"],
    "F6E_30v15": ["k30", "k15"],
}


def read(fig):
    return read_panel(fig, TICKS, GROUPS, ITEMS)[0]
