"""2022_King Fig. 2C (calcium transient Amplitude, F/F0), main.pdf page 6: one panel of the 300 dpi raster Fig. 2.

Prism scatter-dot plot, one marker per dish, black mean line with SEM bar and caps per group, three groups
left to right: CM (filled red dots), CM-EC-FB (Direct) (filled teal dots), CM-EC-FB (Indirect) (hollow light
cyan rings). Tick values are the printed y labels (raster), top to bottom. Read with _util.read_columns
(the Fig. 2B rules: groups split by column; points only when every marker stands alone).
"""
from _util import read_columns

TICKS = [1.25, 1.20, 1.15, 1.10, 1.05, 1.00]
LABELS = {
    "AMP_direct_vs_CM/direct": "direct",
    "AMP_direct_vs_CM/CM": "CM",
}


def read(fig):
    out, _ = read_columns(fig, TICKS)
    return {"groups": {lab: out[g] for lab, g in LABELS.items()}}
