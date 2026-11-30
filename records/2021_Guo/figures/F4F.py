"""Fig. 4F (p. 9): day 1 peak traction force (μN) of spontaneously beating μHM on 5, 15 and 30 kPa substrates;
raster image. Settings for _f4.read_panel: groups left to right, and the evidence items that use them.
"""
from _f4 import read_panel

GROUPS = [
    ("s5d1", "5 kPa, day 1"),
    ("s15d1", "15 kPa, day 1"),
    ("s30d1", "30 kPa, day 1"),
]
ITEMS = {
    "F4F_30v5": ["s30d1", "s5d1"],
    "F4F_15v5": ["s15d1", "s5d1"],
    "F4F_30v15": ["s30d1", "s15d1"],
}


def read(fig):
    return read_panel(fig, GROUPS, ITEMS)[0]
