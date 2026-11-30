"""Fig. 3B: acute testing work (nJ), IC (blue circles) vs WC (red triangles); y ticks 0-150 by 50; n = 7 each."""
from _util import f3_panel


def read(fig):
    return f3_panel(fig, [0, 50, 100, 150], 7, 7)
