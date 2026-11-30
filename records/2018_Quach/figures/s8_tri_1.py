"""Fig. S8B, right panel: triangulation (msec) of individual cells at 1 Hz (raster image, mmc1.pdf p. 11).

Gray dashes are controls, orange dots EDC, green dots ODC. Tick labels are part of the image; their printed
values, bottom to top, are TICKS. Helpers and checks in _util.py.
"""
import _util

TICKS = [100, 200, 300, 400]


def read(fig):
    return {"groups": _util.s8_groups(fig, TICKS, "1")}
