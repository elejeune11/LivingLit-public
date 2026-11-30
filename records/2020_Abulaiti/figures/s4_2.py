"""Supplementary Fig. 4, panel 2 (middle): one HMD. Particle displacement distance
(whole beating cycle, µm) against beating rate (bpm).

Raster (Excel chart image). Tick values as printed; gridlines found in the image.
Dots are assigned by beating rate: the arrows label the slowest No Treatment, then
Iso (10-9 M) (just faster, and higher), then Iso (10-8 M). Uncertainty: the image is
embedded at ~200 dpi, so 0.6 native px = 0.9 px at 300 dpi, plus the calibration misfit.
"""
from _util import read_panel

YTICKS = [6, 7, 8, 9, 10, 11, 12, 13]
XTICKS = [100, 110, 120, 130]
LABELS = ["no_tx", "iso9", "iso8"]


def read(fig):
    return read_panel(fig, YTICKS, XTICKS, LABELS, unc_px_300=0.9)
