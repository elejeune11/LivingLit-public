"""Fig. 5D (relative cell viability): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f5

ITEMS = ["F5D_Viab_Rep_Norm", "F5D_Viab_CsA_Norm", "F5D_Viab_CsA_Rep"]


def read(fig):
    return read_panel_f5(fig, [0, 0.5, 1.0, 1.5], ITEMS)
