"""Fig. 6E (relative cell viability): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f6

ITEMS = ["F6E_Viab_Rep_Norm", "F6E_Viab_NAC_Norm", "F6E_Viab_NAC_Rep"]


def read(fig):
    return read_panel_f6(fig, [0, 0.5, 1.0, 1.5], ITEMS)
