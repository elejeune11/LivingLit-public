"""Supplemental Fig. 4B (2021_Feaster): contraction amplitude during CCM, % change relative to Before,
against CCM amplitude (0-15 V); one filled marker per voltage (n = 1), with a fitted sigmoid.

The figure is the fourth embedded image of the supplement .docx (word/media/image4.png, after
Figs. S1-S3), a raster with a transparent background. Coordinates below are pixels of that image;
`fig.crop` holds the panel B box in those pixels. The y axis is calibrated from its six tick marks
(labels 20, 15, 10, 5, 0, -5 from top); the x axis from its five (0, 5, 10, 15, 20 V).

Markers touch the fitted curve (2.5, 5, 7.5 V) or the y axis (0 V), so they are isolated by a
morphological opening with a 9 px disc, which removes the 3 px lines and keeps the 12-13 px filled
circles; every marker stands alone from every other marker. The centroid shifts by up to 0.3 px
across opening sizes 7-11 px, so 0.4 px is added to the raster uncertainty.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

from _util import docx_image, tick_cols, tick_rows

MEMBER = "word/media/image4.png"
Y_LABELS = [20, 15, 10, 5, 0, -5]          # top to bottom, as printed
X_LABELS = [0, 5, 10, 15, 20]              # left to right, as printed (Volts)
# group of each marker by its plotted voltage; v0p25 is labelled "0.25" in panel A but plotted at 2.5 V
GROUPS = [(0.0, "v0", 0.0), (2.5, "v0p25", 0.25), (5.0, "v5", 5.0), (7.5, "v7p5", 7.5),
          (10.0, "v10", 10.0), (12.5, "v12p5", 12.5), (15.0, "v15", 15.0)]


def read(fig):
    img = docx_image(fig.pdf, MEMBER)
    x0, y0, x1, y1 = (int(v) for v in fig.crop)
    dark = (img.astype(int).mean(axis=2) < 128).astype(np.uint8)

    # axes: the y axis is the longest dark column, the x axis (y = 0) the longest dark row, in the panel
    sub = dark[y0:y1, x0:x1]
    ax_x = x0 + int(np.argmax(sub.sum(axis=0)))
    ax_y = y0 + int(np.argmax(sub.sum(axis=1)))
    yt = tick_rows(dark, ax_x - 9, ax_x - 2, y0, y1)
    xt = tick_cols(dark, ax_y + 3, ax_y + 9, ax_x - 2, x1)  # right of the y-axis title
    if len(yt) != len(Y_LABELS) or len(xt) != len(X_LABELS):
        raise ValueError(f"tick marks found y={yt} x={xt}")
    ycal = calibrate(list(zip(yt, Y_LABELS)))
    xcal = calibrate(list(zip(xt, X_LABELS)))

    opened = cv2.morphologyEx(dark, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    found = blobs(opened[y0:y1, x0:x1] > 0, min_area=80, max_area=250)
    marks = [(x0 + b["x"], y0 + b["y"]) for b in found if 10 <= b["box"][2] <= 15 and 10 <= b["box"][3] <= 15]
    if len(marks) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} markers, found {len(marks)}")

    unc = RASTER_UNCERTAINTY_PX_300DPI + 0.4 + ycal.residual / abs(ycal.slope)
    out = {}
    for px, py in marks:
        volts = xcal.value(px)
        plotted, label, x = min(GROUPS, key=lambda g: abs(g[0] - volts))
        if abs(plotted - volts) > 0.5 or label in out:
            raise ValueError(f"marker at {volts:.2f} V matches no group")
        out[label] = {"points": [point(ycal, py, unc, (px, py), x=x)], "countable": True}
    return {"groups": out}
