"""Fig. 2D (relative cell viability): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import pair_labels, read_panel

ITEMS = ["F2D_Viab_Isch_Norm", "F2D_Viab_Rep_Norm", "F2D_Viab_Rep_Isch"]


def read(fig):
    return read_panel(fig, [0.0, 0.5, 1.0, 1.5, 2.0], pair_labels(ITEMS))
