"""Fig. 4F: TOM20 fold change (F.C.); columns IC, IC+blebbistatin, WC, WC+blebbistatin; y ticks 0-8 by 2."""
from _util import f4_panel


def read(fig):
    return f4_panel(fig, [0, 2, 4, 6, 8])
