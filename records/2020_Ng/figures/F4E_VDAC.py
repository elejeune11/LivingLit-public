"""Fig. 4E: VDAC fold change (F.C.); columns IC, IC+blebbistatin, WC, WC+blebbistatin; y ticks 0.0-2.5."""
from _util import f4_panel


def read(fig):
    return f4_panel(fig, [0.0, 0.5, 1.0, 1.5, 2.0, 2.5])
