"""Fig. 3D (relative cell viability): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f3

ITEMS = ["F3D_Viab_Rep_Norm", "F3D_Viab_PreC_Norm", "F3D_Viab_PreC_Rep"]


def read(fig):
    return read_panel_f3(fig, [0.0, 0.5, 1.0, 1.5], ITEMS)
