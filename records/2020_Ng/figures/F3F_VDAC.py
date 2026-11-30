"""Fig. 3F: VDAC fold change (F.C.), IC (blue circles) vs WC (red triangles); y ticks 0-3; n = 4 IC, 3 WC."""
from _util import f3_panel


def read(fig):
    return f3_panel(fig, [0, 1, 2, 3], 4, 3)
