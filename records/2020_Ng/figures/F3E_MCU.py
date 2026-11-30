"""Fig. 3E: MCU fold change (F.C.), IC (blue circles) vs WC (red triangles); y ticks 0-12 by 4; n = 4 IC, 3 WC."""
from _util import f3_panel


def read(fig):
    return f3_panel(fig, [0, 4, 8, 12], 4, 3)
