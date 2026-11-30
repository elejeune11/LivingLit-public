"""Fig. S9D (SI p. 13): day 16 Ca2+ tau50 at 1.5 Hz pacing (panel title prints "Hz" only; legend gives 1.5 Hz),
y axis "Time (ms)" from 100; raster image. Settings for _s9.read_panel: y ticks, groups left to right, error-bar
colour, and the evidence items that use them.
"""
from _s9 import PACED, read_panel

TICKS = [300, 250, 200, 150, 100]
ITEMS = {
    "S9_50_p30d16vp5d16": ["p30d16", "p5d16"],
    "S9_50_p30d16vp15d16": ["p30d16", "p15d16"],
}


def read(fig):
    return read_panel(fig, TICKS, PACED, ITEMS, "red")[0]
