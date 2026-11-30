"""Fig. 6c (main text p. 8): one representative HMD. Particle displacement distance
(whole beating cycle, µm) against beating rate (bpm).

Raster (Excel chart image). Tick values as printed; gridlines found in the image.
Dots are assigned by beating rate: the arrows label the slowest No Treatment, then
Iso (10-9 M), then Iso (10-8 M). Uncertainty: the image is embedded at ~300 dpi,
so 0.6 px at 300 dpi, plus the calibration misfit.
"""
from _util import read_panel

YTICKS = [10, 12, 14, 16, 18, 20]
XTICKS = [90, 100, 110, 120, 130]
LABELS = ["no_tx", "iso9", "iso8"]


def read(fig):
    return read_panel(fig, YTICKS, XTICKS, LABELS, unc_px_300=0.6)
