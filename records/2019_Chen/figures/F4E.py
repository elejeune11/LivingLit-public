"""Fig. 4E (relative cell viability): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f4

ITEMS = ["F4E_Viab_Rep74_Norm", "F4E_Viab_Rep64_Norm", "F4E_Viab_Rep64_Rep74"]


def read(fig):
    return read_panel_f4(fig, [0, 0.5, 1.0, 1.5], ITEMS)
