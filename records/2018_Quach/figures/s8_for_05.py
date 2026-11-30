"""Fig. S8A, middle panel: fraction of repolarization of individual cells at 0.5 Hz (raster image, mmc1.pdf p. 11).

Gray dashes are controls, orange dots EDC, green dots ODC. Tick labels are part of the image; their printed
values, bottom to top, are TICKS. Helpers and checks in _util.py.
"""
import _util

TICKS = [0.2, 0.3, 0.4, 0.5]


def read(fig):
    return {"groups": _util.s8_groups(fig, TICKS, "05")}
