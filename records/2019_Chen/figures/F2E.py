"""Fig. 2E (relative 528:590 nm JC-1 ratio): mean and upper SD cap per group; markers overlap, so no points
(see _util)."""
from _util import pair_labels, read_panel

ITEMS = ["F2E_MMP_Isch_Norm", "F2E_MMP_Rep_Norm", "F2E_MMP_Rep_Isch"]


def read(fig):
    return read_panel(fig, [0, 1, 2, 3, 4], pair_labels(ITEMS))
