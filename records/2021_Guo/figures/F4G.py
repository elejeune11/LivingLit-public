"""Fig. 4G (p. 9): day 9 peak traction force (μN) of spontaneously beating μHM on 5, 15 and 30 kPa substrates;
raster image. Settings for _f4.read_panel: groups left to right, and the evidence items that use them.
"""
from _f4 import read_panel

GROUPS = [
    ("s5d9", "5 kPa, day 9"),
    ("s15d9", "15 kPa, day 9"),
    ("s30d9", "30 kPa, day 9"),
]
ITEMS = {
    "F4G_omnibus": ["s5d9", "s15d9", "s30d9"],
    "F4G_30v5": ["s30d9", "s5d9"],
    "F4G_30v15": ["s30d9", "s15d9"],
    "F4G_15v5": ["s15d9", "s5d9"],
    "F4GH_30_d16vd9": ["s30d9"],
}


def read(fig):
    return read_panel(fig, GROUPS, ITEMS)[0]
