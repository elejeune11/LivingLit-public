"""Fig. 4B: PGC1a fold change (F.C.); columns IC, IC+blebbistatin, WC, WC+blebbistatin; y ticks 0-3."""
from _util import f4_panel


def read(fig):
    return f4_panel(fig, [0, 1, 2, 3])
