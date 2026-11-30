"""Fig. 3C (AK release, % Rep): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f3

ITEMS = ["F3C_AK_Rep_Norm", "F3C_AK_PreC_Norm", "F3C_AK_PreC_Rep"]


def read(fig):
    return read_panel_f3(fig, [0, 50, 100, 150], ITEMS)
