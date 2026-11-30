"""2022_King Fig. 1G (Diastolic Depolarisation), main.pdf page 4: one panel of the 300 dpi raster Fig. 1.

Dots overlap in every group (no group has every dot standing alone), so no points are returned; each group
gives its mean line only (countable: false). Tick values are the printed labels, top to bottom; their rows
are found in the raster. The same group reading serves every item that compares that group.
"""
from _util import fan_out, read_panel

TICKS = [40, 30, 20, 10, 0]
LABELS = {
    "DD_CMEC_vs_CM/CM_EC": "CM_EC",
    "DD_CMEC_vs_CM/CM": "CM",
    "DD_CMFB_vs_CM/CM_FB": "CM_FB",
    "DD_CMFB_vs_CM/CM": "CM",
    "DD_CMFB_vs_CMEC/CM_FB": "CM_FB",
    "DD_CMFB_vs_CMEC/CM_EC": "CM_EC",
    "DD_CMECFB_vs_CMEC/CM_EC_FB": "CM_EC_FB",
    "DD_CMECFB_vs_CMEC/CM_EC": "CM_EC",
}


def read(fig):
    per_group, _, _ = read_panel(fig, TICKS)
    return fan_out(per_group, LABELS)
