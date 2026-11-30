"""Fig. 4H (p. 9): day 16 peak traction force (μN) of spontaneously beating μHM on 5, 15 and 30 kPa substrates;
raster image. Settings for _f4.read_panel: groups left to right, and the evidence items that use them.
"""
from _f4 import read_panel

GROUPS = [
    ("s5d16", "5 kPa, day 16"),
    ("s15d16", "15 kPa, day 16"),
    ("s30d16", "30 kPa, day 16"),
]
ITEMS = {
    "F4GH_30_d16vd9": ["s30d16"],
    "F4H_15v5": ["s15d16", "s5d16"],
}


def read(fig):
    return read_panel(fig, GROUPS, ITEMS)[0]
