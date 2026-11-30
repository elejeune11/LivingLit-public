"""2022_King Fig. 1N (Time to Peak, seconds), main.pdf page 4: one panel of the 300 dpi raster Fig. 1.

Read with _util.read_points_panel: per group the mean line, and points only when every dot of the group stands
alone (dots cut by the black mean line, caps or SEM bar are rejoined; a dot partly hidden by them carries half
a dot diameter of extra uncertainty). CM and CM EC have touching dots, so they give the mean line only; CM FB
and CM EC FB give their points. Tick values are the printed labels, top to bottom.
"""
from _util import fan_out, read_points_panel

TICKS = [0.4, 0.3, 0.2, 0.1, 0.0]
GROUP = {"CM": "CM", "CMEC": "CM_EC", "CMFB": "CM_FB", "CMECFB": "CM_EC_FB"}
ITEMS = ["CMEC_vs_CM", "CMFB_vs_CM", "CMFB_vs_CMEC", "CMECFB_vs_CMEC"]
LABELS = {f"TTP_{it}/{GROUP[g]}": GROUP[g] for it in ITEMS for g in it.split("_vs_")}


def read(fig):
    per_group, _, _ = read_points_panel(fig, TICKS)
    return fan_out(per_group, LABELS)
