"""Fig. 7B (2019_Hookway): T50 upstroke, amplitude (F/F0) and Vmax upstroke per microtissue, five groups each.

The figure is one embedded raster image (300 dpi native), so it is read from a 300 dpi render. Axes are calibrated
from the tick marks found on each y axis, matched in order to the tick labels printed beside them (the image has no
text layer, so the label values are written here). For each group:
  * points: colour mask of the group's marker colour joined with the dark mask (so a black mean line or error bar
    crossing a marker does not split it), thin lines removed by a 5x5 opening, connected components that are mostly
    marker colour. Points are returned only when every component is one lone marker (countable); otherwise the group
    gives its mean and error bar only.
  * mean: the row where a long black line (about 80 px) crosses the group centre.
  * error: the upper cap, a short line (about 40 px) of black or the group colour above the mean.
Intervals: 0.6 px at 300 dpi plus the calibration misfit.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, point

DPI = 300
GROUPS = ["CM", "aCF", "DF", "MSC", "iPS_Ftera"]  # x-axis order as printed: CM, +aCF, +DF, +MSC, +iPS-Ftera
COLOURS = {"CM": (140, 140, 140), "aCF": (20, 150, 200), "DF": (110, 170, 70), "MSC": (220, 50, 40),
           "iPS_Ftera": (240, 125, 50)}
COLOUR_TOL = 40
DARK = 100
# panel: plot box in render px (x0, y0, x1, y1) and the tick labels printed on its y axis, top to bottom
PANELS = {
    "T50": {"box": (1365, 55, 2030, 430), "ticks": [400, 300, 200, 100, 0]},
    "amp": {"box": (545, 600, 1250, 975), "ticks": [2.5, 2.0, 1.5, 1.0, 0.5]},
    "vmax": {"box": (1365, 600, 2030, 975), "ticks": [3, 2, 1, 0]},
}
HALF_BAND = 61          # px either side of a group centre (centres are about 124 px apart)
SINGLE_AREA = (35, 75)  # a lone marker after opening, px (markers are about 8 px across)
SINGLE_SIDE = 11


def _runs(idx):
    """Centres of runs of consecutive integers."""
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(sum(cur) / len(cur))
            cur = []
        cur.append(int(i))
    if cur:
        out.append(sum(cur) / len(cur))
    return out


def _axes(dark, box):
    x0, y0, x1, y1 = box
    sub = dark[y0:y1, x0:x1]
    ax = x0 + int(np.argmax(sub.sum(axis=0)))          # y axis: the column with most dark pixels
    xa = y0 + int(np.argmax(sub.sum(axis=1)))          # x axis: the row with most dark pixels
    rows = [y0 + i for i, v in enumerate(dark[y0:y1, ax - 9:ax - 1].sum(axis=1)) if v >= 6]
    ticks_y = _runs(rows)
    cols = [x0 + i for i, v in enumerate(dark[xa + 4:xa + 10, x0:x1].sum(axis=0)) if v >= 5]
    ticks_x = [c for c in _runs(cols) if c > ax + 20]
    return ax, xa, ticks_y, ticks_x


def _filled(mask, y, a, b):
    return mask[y, a:b + 1].mean()


def _line_rows(mask, xc, half, y0, y1, frac):
    """Rows filled across xc±half that do not continue well beyond it on both sides (not a significance bar)."""
    rows = [y for y in range(y0, y1)
            if _filled(mask, y, xc - half, xc + half) >= frac
            and not (mask[y, xc - half - 8] and mask[y, xc + half + 8])]
    return _runs(rows)


def read(fig):
    img, scale = fig.render(DPI)
    im = img.astype(int)
    dark = im.mean(axis=2) < DARK
    unc0 = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300
    out = {}
    for pname, p in PANELS.items():
        x0, y0, x1, y1 = p["box"]
        ax, xa, ticks_y, ticks_x = _axes(dark, p["box"])
        if len(ticks_y) != len(p["ticks"]) or len(ticks_x) != len(GROUPS):
            raise ValueError(f"{pname}: found {len(ticks_y)} y ticks and {len(ticks_x)} categories")
        cal = calibrate(list(zip(ticks_y, p["ticks"])))
        unc = unc0 + cal.residual / abs(cal.slope)
        top = int(min(ticks_y)) - 10
        for g, xcf in zip(GROUPS, ticks_x):
            xc = int(round(xcf))
            colour = np.abs(im - np.array(COLOURS[g])).max(axis=2) <= COLOUR_TOL
            line = colour | dark
            a, b = xc - HALF_BAND, xc + HALF_BAND
            # points
            band = line[top:xa - 2, a:b].astype(np.uint8)
            opened = cv2.morphologyEx(band, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
            n, lab, st, ce = cv2.connectedComponentsWithStats(opened, connectivity=8)
            cband = colour[top:xa - 2, a:b]
            comps = []
            for i in range(1, n):
                if cband[lab == i].mean() < 0.3:
                    continue  # black or grey lines and asterisks, not markers
                comps.append((int(st[i, 4]), int(st[i, 2]), int(st[i, 3]), float(ce[i][0]), float(ce[i][1])))
            single = [c for c in comps if SINGLE_AREA[0] <= c[0] <= SINGLE_AREA[1]
                      and c[1] <= SINGLE_SIDE and c[2] <= SINGLE_SIDE]
            countable = len(single) == len(comps) and len(comps) > 0
            pts = []
            if countable:
                for _, _, _, cx, cy in sorted(single, key=lambda c: (c[4], c[3])):
                    px, py = a + cx, top + cy
                    pts.append(point(cal, py, unc, fig.to_page(px, py, scale)))
            # mean (long black line) and upper cap (short line, black or group colour)
            # markers lying on the mean line hide parts of it: the line mask must fill the row, black at least 40%
            means = [y for y in _line_rows(line, xc, 36, top, xa - 2, 0.9)
                     if _filled(dark, int(round(y)), xc - 36, xc + 36) >= 0.4]
            if len(means) != 1:
                raise ValueError(f"{pname}.{g}: {len(means)} mean lines")
            ym = means[0]
            # a cap counts only when the vertical error line joins it to the mean
            caps = [y for y in _line_rows(line, xc, 18, top, xa - 2, 0.9) if y < ym - 4
                    and line[int(round(y)):int(round(ym)) + 1, xc - 1:xc + 2].any(axis=1).all()]
            if not caps:
                raise ValueError(f"{pname}.{g}: no upper cap")
            yc = min(caps)
            vm, vc = point(cal, ym, unc, (0, 0)), point(cal, yc, unc, (0, 0))
            out[f"{pname}_{g}"] = {"points": pts, "countable": countable,
                                   "bar": {"mean": [vm["value"], vm["lo"], vm["hi"]],
                                           "error": [vc["value"], vc["lo"], vc["hi"]]}}
    return {"groups": out}
