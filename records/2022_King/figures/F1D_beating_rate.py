"""2022_King Fig. 1D (Spontaneous Beating Rate), main.pdf page 4: one panel of the 300 dpi raster Fig. 1.

Prism scatter-dot plot, one dot per datapoint, black mean line with SEM caps per group. Tick values are the
printed y labels (Beats Per Minute), top to bottom; their rows are found in the raster. Points are returned
only for a group whose every dot stands alone (see _util.read_panel); otherwise the mean line only. The same
group reading serves every item that compares that group.
"""
from _util import fan_out, read_panel

TICKS = [100, 80, 60, 40, 20, 0]
LABELS = {
    "BR_CMFB_vs_CM/CM_FB": "CM_FB",
    "BR_CMFB_vs_CM/CM": "CM",
    "BR_CMECFB_vs_CM/CM_EC_FB": "CM_EC_FB",
    "BR_CMECFB_vs_CM/CM": "CM",
    "BR_CMECFB_vs_CMFB/CM_EC_FB": "CM_EC_FB",
    "BR_CMECFB_vs_CMFB/CM_FB": "CM_FB",
}


def read(fig):
    per_group, _, _ = read_panel(fig, TICKS)
    return fan_out(per_group, LABELS)
