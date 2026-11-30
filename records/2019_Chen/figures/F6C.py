"""Fig. 6C (LDH release, % Rep): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f6

ITEMS = ["F6C_LDH_Rep_Norm", "F6C_LDH_NAC_Norm", "F6C_LDH_NAC_Rep"]


def read(fig):
    return read_panel_f6(fig, [0, 50, 100, 150], ITEMS)
