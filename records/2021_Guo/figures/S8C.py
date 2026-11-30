"""Fig. S8C (SI p. 12): day 16 traction over tissue area (Pa) of spontaneously beating μHM on 5, 15 and 30 kPa
substrates; raster image. Settings for _s8.read_panel: groups left to right, and the evidence items that use them.
"""
from _s8 import read_panel

GROUPS = [
    ("s5d16", "5 kPa, day 16"),
    ("s15d16", "15 kPa, day 16"),
    ("s30d16", "30 kPa, day 16"),
]
ITEMS = {
    "S8C_5_d16vd9": ["s5d16"],
    "S8C_15_d16vd9": ["s15d16"],
    "S8C_30_d16vd9": ["s30d16"],
    "S8C_15v5": ["s15d16", "s5d16"],
    "S8D_5_paced_vs_spont": ["s5d16"],
    "S8D_15_paced_vs_spont": ["s15d16"],
    "S8D_30_paced_vs_spont": ["s30d16"],
}


def read(fig):
    return read_panel(fig, GROUPS, ITEMS)[0]
