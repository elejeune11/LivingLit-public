"""Fig. 6D (AK release, % Rep): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f6

ITEMS = ["F6D_AK_Rep_Norm", "F6D_AK_NAC_Norm", "F6D_AK_NAC_Rep"]


def read(fig):
    return read_panel_f6(fig, [0, 50, 100, 150], ITEMS)
