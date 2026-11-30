"""Fig. 3E (JC-1 528:590 nm ratio): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f3

ITEMS = ["F3E_MMP_Rep_Norm", "F3E_MMP_PreC_Norm", "F3E_MMP_PreC_Rep"]


def read(fig):
    return read_panel_f3(fig, [0, 1, 2, 3, 4], ITEMS)
