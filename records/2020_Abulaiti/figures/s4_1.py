"""Supplementary Fig. 4, panel 1 (left): one HMD. Particle displacement distance
(whole beating cycle, µm) against beating rate (bpm).

Raster (Excel chart image). Tick values as printed; gridlines found in the image.
Dots are assigned by beating rate: the arrows label the slowest No Treatment, then
Iso (10-9 M), then Iso (10-8 M). Uncertainty: the image is embedded at ~200 dpi,
so 0.6 native px = 0.9 px at 300 dpi, plus the calibration misfit.
"""
from _util import read_panel

YTICKS = [9.0, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6]
XTICKS = [110, 115, 120, 125]
LABELS = ["no_tx", "iso9", "iso8"]


def read(fig):
    return read_panel(fig, YTICKS, XTICKS, LABELS, unc_px_300=0.9)
