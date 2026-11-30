"""Fig. S4C (SI p. 7): maximum twitch force (μN) of tissues on three surfaces; raster image.

Settings for _s4.read_panel: y ticks 0-25 by 5. The PDMS-APTES blue squares overlap one another at the left of
the bar (two squares stacked into one 11 x 23 px block), so that group is not countable and gives its bar only;
its upper error cap is partly drawn under a square, with a 1 px antialiased seam that is bridged (gap 2 px).
"""
from _s4 import read_panel

ITEMS = {
    "S4C_ga_vs_u9": ["ga16", "u9"],
    "S4C_ga_vs_ap16": ["ga16", "ap16"],
}


def read(fig):
    return read_panel(fig, [25, 20, 15, 10, 5, 0], ITEMS, cap_gap={"ap16": 2})
