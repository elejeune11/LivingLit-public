"""Fig. S8B (SI p. 12): day 9 traction force over tissue area (Pa) of spontaneously beating μHM on 5, 15 and 30 kPa
substrates; raster image. Settings for _s8.read_panel: groups left to right, and the evidence items that use them.
"""
from _s8 import read_panel

GROUPS = [
    ("s5d9", "5 kPa, day 9"),
    ("s15d9", "15 kPa, day 9"),
    ("s30d9", "30 kPa, day 9"),
]
ITEMS = {
    "S8B_30v5": ["s30d9", "s5d9"],
    "S8B_30v15": ["s30d9", "s15d9"],
    "S8B_15v5": ["s15d9", "s5d9"],
    "S8C_5_d16vd9": ["s5d9"],
    "S8C_15_d16vd9": ["s15d9"],
    "S8C_30_d16vd9": ["s30d9"],
}


def read(fig):
    return read_panel(fig, GROUPS, ITEMS)[0]
