"""Fig. 2C (AK release, % Rep): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import pair_labels, read_panel

ITEMS = ["F2C_AK_Isch_Norm", "F2C_AK_Rep_Norm", "F2C_AK_Rep_Isch"]


def read(fig):
    return read_panel(fig, [0, 50, 100, 150], pair_labels(ITEMS))
