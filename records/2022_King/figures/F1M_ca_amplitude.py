"""2022_King Fig. 1M (Calcium transient amplitude, F1/F0), main.pdf page 4: one panel of the 300 dpi raster Fig. 1.

Read with _util.read_points_panel: per group the mean line, and points only when every dot of the group stands
alone. In this panel every group has dots touching other dots (and CM EC a cluster), so no group is countable
and each gives its mean line only. Tick values are the printed labels, top to bottom; their rows are found in
the raster. The same group reading serves every item that compares that group.
"""
from _util import fan_out, read_points_panel

TICKS = [6, 5, 4, 3, 2, 1, 0]
GROUP = {"CM": "CM", "CMEC": "CM_EC", "CMFB": "CM_FB", "CMECFB": "CM_EC_FB"}
ITEMS = ["CMECFB_vs_CM", "CMECFB_vs_CMEC", "CMFB_vs_CM", "CMFB_vs_CMEC", "CMECFB_vs_CMFB"]
LABELS = {f"AMP_{it}/{GROUP[g]}": GROUP[g] for it in ITEMS for g in it.split("_vs_")}


def read(fig):
    per_group, _, _ = read_points_panel(fig, TICKS)
    return fan_out(per_group, LABELS)
