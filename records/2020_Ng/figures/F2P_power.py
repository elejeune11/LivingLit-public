"""Fig. 2P: max power (nW), IC (blue circles) vs WC (red triangles); y ticks 0-1000 by 200."""
from _util import read_panel


def read(fig):
    return read_panel(fig, [0, 200, 400, 600, 800, 1000])
