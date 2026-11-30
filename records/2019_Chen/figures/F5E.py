"""Fig. 5E (relative 528:590 nm ratio, JC-1): mean and upper SD cap per group; markers overlap, so no points (see
_util). This panel's x axis is shorter, so its mean lines (±104 px) and caps (±51 px at 600 dpi) are narrower."""
from _util import read_panel_f5

ITEMS = ["F5E_MMP_Rep_Norm", "F5E_MMP_CsA_Norm", "F5E_MMP_CsA_Rep"]


def read(fig):
    return read_panel_f5(fig, [0, 0.5, 1.0, 1.5, 2.0, 2.5], ITEMS, mean_half=100, cap_half=46)
