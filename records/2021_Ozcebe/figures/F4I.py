"""Fig. 4I (main.pdf p. 7): post-ISO beat fold increase (beating rate after 1 μM isoproterenol / before) of young iCM
on fibronectin, young, adult and aged ECM. Mean ± SD with individual points (legend: n ≥ 3).

Fig. 4 is one embedded raster image (no text layer, no vector objects), native at 300 dpi; rendered here at 300 dpi
from the same crop as F4EH (Fig. 4E–I), so the subplot is read by the same routine (`F4EH._subplot`):
- y axis: darkest long column near x 464 px; tick stubs just left of it; tick values are the printed labels
  4, 3, 2, 1, 0 (top to bottom), read off the figure and listed below.
- categories: tick stubs just below the x axis, left to right: Fibronectin, Young ECM, Adult ECM, Aged ECM.
- markers: filled black discs isolated by a morphological opening; a group is countable only if every disc in its
  column stands alone; otherwise only its bar is returned, with countable false.
- bars: mean line = long symmetric horizontal line at the category centre; error = the cap above it.
Intervals: 0.6 px at 300 dpi plus the calibration misfit.
"""
import numpy as np
import cv2

from livinglit.figures.source import dark_mask, RASTER_UNCERTAINTY_PX_300DPI
from F4EH import _subplot

DPI = 300
# approximate y-axis column, tick search rows, x extent (px of the 300 dpi crop render), printed tick labels top to bottom
SUBPLOT = dict(axis=465, rows=(885, 1140), xs=(455, 700), ticks=[4, 3, 2, 1, 0])
# figure label -> column; one label per (item, group) of the record's F4I items
LINKS = {
    "F4I_young_FN/Y_young": "young", "F4I_young_FN/Y_FN": "FN",
    "F4I_aged_young/Y_aged": "aged", "F4I_aged_young/Y_young": "young",
    "F4I_adult_young/Y_adult": "adult", "F4I_adult_young/Y_young": "young",
    "F4I_aged_adult/Y_aged": "aged", "F4I_aged_adult/Y_adult": "adult",
    "F4I_text/Y_aged": "aged",
}


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128).astype(np.uint8)
    op = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    unc = RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72)
    res = _subplot(m, op, SUBPLOT, unc)
    groups = {}
    for label, col in LINKS.items():
        g = res[col]
        if not g["points"] and not g["bar"]:
            continue
        pts = [dict(p, at=list(fig.to_page(p["at"][0], p["at"][1], scale))) for p in g["points"]]
        groups[label] = {"points": pts, "countable": g["countable"], "bar": g["bar"]}
    return {"groups": groups}
