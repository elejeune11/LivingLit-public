"""Fig. 4G: PINK1 fold change (F.C.); columns IC, IC+blebbistatin, WC, WC+blebbistatin; y ticks 0.0-1.5.
All four columns also feed the interaction item. The panel draws 3 markers in each WC column against the legend's
n = 4 (no overlapping or hidden duplicate drawings found); the drawn count is checked, the shortfall is logged."""
from _util import F4_LABELS, f4_panel

LABELS = {**F4_LABELS, "interaction/IC": "IC", "interaction/IC_bleb": "IC_bleb", "interaction/WC": "WC",
          "interaction/WC_bleb": "WC_bleb"}


def read(fig):
    return f4_panel(fig, [0.0, 0.5, 1.0, 1.5], LABELS, drawn={"WC": 3, "WC_bleb": 3})
