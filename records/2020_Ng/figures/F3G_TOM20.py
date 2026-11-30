"""Fig. 3G: TOM20 fold change (F.C.), IC (blue circles) vs WC (red triangles); y ticks 0-2; n = 4 IC, 3 WC."""
from _util import f3_panel


def read(fig):
    return f3_panel(fig, [0, 1, 2], 4, 3)
