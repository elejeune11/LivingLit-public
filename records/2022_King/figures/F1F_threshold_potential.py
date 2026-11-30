"""2022_King Fig. 1F (Threshold Potential), main.pdf page 4: one panel of the 300 dpi raster Fig. 1.

Dots overlap in every group (no group has every dot standing alone), so no points are returned; each group
gives its mean line only (countable: false). Tick values are the printed labels, top to bottom; their rows
are found in the raster. The same group reading serves every item that compares that group.
"""
from _util import fan_out, read_panel

TICKS = [0, -50, -100, -150]
LABELS = {
    "THR_CMEC_vs_CM/CM_EC": "CM_EC",
    "THR_CMEC_vs_CM/CM": "CM",
    "THR_CMFB_vs_CMEC/CM_FB": "CM_FB",
    "THR_CMFB_vs_CMEC/CM_EC": "CM_EC",
    "THR_CMECFB_vs_CMEC/CM_EC_FB": "CM_EC_FB",
    "THR_CMECFB_vs_CMEC/CM_EC": "CM_EC",
}


def read(fig):
    per_group, _, _ = read_panel(fig, TICKS)
    return fan_out(per_group, LABELS)
