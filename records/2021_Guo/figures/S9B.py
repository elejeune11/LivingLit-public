"""Fig. S9B (SI p. 13): day 16 Ca2+ tau30 at 1.5 Hz pacing, y axis "Time (ms)"; raster image.
Settings for _s9.read_panel: y ticks, groups left to right, error-bar colour, and the evidence items that use them.
"""
from _s9 import PACED, read_panel

TICKS = [200, 150, 100, 50, 0]
ITEMS = {
    "S9_30_p30d16vp5d16": ["p30d16", "p5d16"],
    "S9_30_p30d16vp15d16": ["p30d16", "p15d16"],
}


def read(fig):
    return read_panel(fig, TICKS, PACED, ITEMS, "red")[0]
