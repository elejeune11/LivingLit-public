"""Fig. 6F (relative 528:590 nm ratio, JC-1): mean and upper SD cap per group; markers overlap, so no points
(see _util)."""
from _util import read_panel_f6

ITEMS = ["F6F_MMP_Rep_Norm", "F6F_MMP_NAC_Norm", "F6F_MMP_NAC_Rep"]


def read(fig):
    return read_panel_f6(fig, [0, 1, 2, 3, 4, 5], ITEMS)
