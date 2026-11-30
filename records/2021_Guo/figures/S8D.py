"""Fig. S8D (SI p. 12): day 16 traction over tissue area (Pa) of μHM under 1.5 Hz field pacing on 5, 15 and 30 kPa
substrates; raster image. Settings for _s8.read_panel: groups left to right, and the evidence items that use them.
"""
from _s8 import read_panel

GROUPS = [
    ("p5d16", "5 kPa, day 16, 1.5 Hz pacing"),
    ("p15d16", "15 kPa, day 16, 1.5 Hz pacing"),
    ("p30d16", "30 kPa, day 16, 1.5 Hz pacing"),
]
ITEMS = {
    "S8D_omnibus": ["p5d16", "p15d16", "p30d16"],
    "S8D_5_paced_vs_spont": ["p5d16"],
    "S8D_15_paced_vs_spont": ["p15d16"],
    "S8D_30_paced_vs_spont": ["p30d16"],
}


def read(fig):
    return read_panel(fig, GROUPS, ITEMS)[0]
