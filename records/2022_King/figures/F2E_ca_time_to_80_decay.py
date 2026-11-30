"""2022_King Fig. 2E (calcium transient Time to 80% Decay, ms), main.pdf page 6: one panel of the 300 dpi raster
Fig. 2.

Prism scatter-dot plot, one marker per dish, black mean line with SEM bar and caps per group, three groups
left to right: CM (filled red dots), CM-EC-FB (Direct) (filled teal dots), CM-EC-FB (Indirect) (hollow light
cyan rings). Tick values are the printed y labels (raster), top to bottom. Read with _util.read_columns
(the Fig. 2B rules: groups split by column; points only when every marker stands alone).
"""
from _util import read_columns

TICKS = [450, 400, 350, 300, 250]
LABELS = {
    "T80_direct_vs_CM/direct": "direct",
    "T80_direct_vs_CM/CM": "CM",
    "T80_indirect_vs_direct/indirect": "indirect",
    "T80_indirect_vs_direct/direct": "direct",
}


def read(fig):
    out, _ = read_columns(fig, TICKS)
    return {"groups": {lab: out[g] for lab, g in LABELS.items()}}
