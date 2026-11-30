"""Fig. S4A (SI p. 7): maximum RMS contraction velocity (μm/sec) of tissues on three surfaces; raster image.

Settings for _s4.read_panel: y ticks 0-200 by 50. All three groups' markers are read (5, 5, 5).
"""
from _s4 import read_panel

ITEMS = {
    "S4A_ga_vs_u9": ["ga16", "u9"],
    "S4A_ga_vs_ap16": ["ga16", "ap16"],
    "S4A_ap16_vs_u9": ["ap16", "u9"],
}


def read(fig):
    return read_panel(fig, [200, 150, 100, 50, 0], ITEMS)
