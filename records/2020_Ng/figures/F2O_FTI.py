"""Fig. 2O: normalized force-time integral, IC (blue circles) vs WC (red triangles); y ticks 0-400 by 100."""
from _util import read_panel


def read(fig):
    return read_panel(fig, [0, 100, 200, 300, 400])
