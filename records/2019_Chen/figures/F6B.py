"""Fig. 6B (ROS generation, rel. to Norm): mean and upper SD cap per group; markers overlap, so no points (see _util)."""
from _util import read_panel_f6

ITEMS = ["F6B_ROS_Rep_Norm", "F6B_ROS_NAC_Norm", "F6B_ROS_NAC_Rep"]


def read(fig):
    return read_panel_f6(fig, [0, 0.5, 1.0, 1.5, 2.0], ITEMS)
