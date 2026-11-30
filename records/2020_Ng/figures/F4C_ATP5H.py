"""Fig. 4C: ATP5H fold change (F.C.); columns IC, IC+blebbistatin, WC, WC+blebbistatin; y ticks 0-5."""
from _util import f4_panel


def read(fig):
    return f4_panel(fig, [0, 1, 2, 3, 4, 5])
