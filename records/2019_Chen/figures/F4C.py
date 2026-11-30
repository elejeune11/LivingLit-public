"""Fig. 4C (LDH release, % Rep): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f4

ITEMS = ["F4C_LDH_Rep74_Norm", "F4C_LDH_Rep64_Norm", "F4C_LDH_Rep64_Rep74"]


def read(fig):
    return read_panel_f4(fig, [0, 50, 100, 150], ITEMS)
