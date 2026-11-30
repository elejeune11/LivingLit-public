"""2022_Floy Fig. 2D (journal version p. 148, one raster image at 300 dpi).

Percentage of cells in four reporter categories (GFP-RFP-, GFP-RFP+, GFP+RFP-, GFP+RFP+), each with three bars
(CPC, EpiC, Coculture): bars are the average across 3 differentiations, error bars the SD, dots are well replicates
coloured by differentiation. In every group dots overlap one another (pairs at one value, dots hidden under caps or
the bar's top edge, near-zero groups a single cluster), so no group's dots each stand alone: bars only, countable false.
The category is returned as x (1-4, printed order) so that the four categories of one group are never pooled.
Panel C (schematic) and Fig. S4 (gating examples) hold no values.
Pixel positions are in the 300-dpi render of the crop (the image's own resolution).
"""
import numpy as np

from livinglit.figures.source import calibrate, RASTER_UNCERTAINTY_PX_300DPI
from _util import runs, upper_cap, bar

# the y-axis line is at x = 119-121 px; the major tick marks (light grey) lie at x = 110-116, the minor ones only
# right of x = 116; labels printed 0, 20, ..., 100 (6 major ticks)
TICK_WINDOW = (110, 117)
TICK_LABELS = (0, 20, 6)
FRAME_TOP, AXIS_ZERO_SEARCH = 38, 490  # inside the frame (top line at y = 35-37, bottom line at y = 490-492)
# bar slots, printed order left to right: 12 bars spaced about 74.9 px; nominal centres, refined from the bar sides
SLOT0, PITCH = 151.8, 74.9
CATS = ("GFP-RFP-", "GFP-RFP+", "GFP+RFP-", "GFP+RFP+")
GROUPS = ("CPCmono", "EpiCmono", "Co")


def _ticks(grey):
    x0, x1 = TICK_WINDOW
    dark = (grey[:, x0:x1] < 240).sum(1) >= 4
    found = []
    for s, e in runs(dark):
        s, e = s - 1, e + 1
        w = (255 - grey[s:e, x0:x1]).sum(1).astype(float)
        found.append(float((np.arange(s, e) * w).sum() / w.sum()))
    first, step, count = TICK_LABELS
    if len(found) != count:
        raise ValueError(f"expected {count} y ticks, found {len(found)}: {found}")
    found.sort(reverse=True)
    return [(y, first + i * step) for i, y in enumerate(found)]


def _centre(line, xn):
    """Centre of the bar near nominal centre xn: the middle of the horizontal run of its top edge (found in the
    column 17 px right of xn, outside the caps), which spans the bar from side to side."""
    x = int(round(xn)) + 17
    rs = runs(line[FRAME_TOP:AXIS_ZERO_SEARCH, x])
    if not rs:
        raise ValueError(f"no bar top near x={xn}")
    y = FRAME_TOP + (rs[0][0] + rs[0][1] - 1) // 2
    for s, e in runs(line[y]):
        if s <= x < e:
            if not 40 <= e - s <= 60:
                raise ValueError(f"top edge near x={xn} is {e - s} px long, not a bar's 40-60")
            return (s + e - 1) / 2
    raise ValueError(f"no top edge run through x={x}")


def _top(line, x, thick):
    """Centre of the bar's top edge in column x: the first dark row met scanning down from the frame top, plus half
    a line's thickness. None when the top edge is not a run of its own, apart from the bottom edge (y = 482-483):
    a near-zero bar's edges, caps and dots merge into one band that cannot be read."""
    rs = runs(line[FRAME_TOP:AXIS_ZERO_SEARCH, x])
    if len(rs) < 2:
        return None
    return FRAME_TOP + rs[0][0] + (thick - 1) / 2


def read(fig):
    img, scale = fig.render(300)
    grey = img.astype(int).mean(2)
    sat = img.max(2).astype(int) - img.min(2).astype(int)
    # bar outlines, error bars and caps are black/grey and unsaturated; the dots are coloured (red, green, blue)
    line = (grey < 170) & (sat < 60)

    marks = [(fig.to_page(0, y, scale)[1], v) for y, v in _ticks(grey)]
    cal = calibrate(marks)
    unc = RASTER_UNCERTAINTY_PX_300DPI / scale + cal.residual / abs(cal.slope)

    # line thickness from the tallest bar's top edge (slot 4, CPC GFP-RFP+): length of its first run
    xn4 = SLOT0 + 3 * PITCH
    rs = runs(line[FRAME_TOP:AXIS_ZERO_SEARCH, int(xn4) + 18])
    thick = rs[0][1] - rs[0][0]

    out = {}
    for k in range(12):
        cat, grp = CATS[k // 3], GROUPS[k % 3]
        xn = SLOT0 + k * PITCH
        xc = int(round(_centre(line, xn)))
        # the top edge read 17 px either side of the centre (outside the caps, which reach about 11 px, and the dots);
        # the two must agree within a pixel
        tl, tr = _top(line, xc - 17, thick), _top(line, xc + 17, thick)
        if tl is None or tr is None:
            continue  # a near-zero bar: not readable (listed in figures.yaml, no readings)
        if abs(tl - tr) > 1:
            raise ValueError(f"{cat}/{grp}: bar top differs either side ({tl}, {tr})")
        mean_y = (tl + tr) / 2
        # the upper cap: a horizontal run through the centre 15-30 px long, above the bar top; none for bars whose
        # error bar is hidden in the bar's top edge
        cap_y = upper_cap(line, xc, (15, 30), FRAME_TOP, int(mean_y) - 2)
        b = bar(fig, scale, cal, unc, mean_y, cap_y)
        b["x"] = CATS.index(cat) + 1
        out[f"{cat}/{grp}"] = {"points": [], "countable": False, "bar": b}
    return {"groups": out}
