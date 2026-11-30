"""Fig. 5B (LDH release, % Rep): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f5

ITEMS = ["F5B_LDH_Rep_Norm", "F5B_LDH_CsA_Norm", "F5B_LDH_CsA_Rep"]


def read(fig):
    return read_panel_f5(fig, [0, 50, 100, 150], ITEMS)
