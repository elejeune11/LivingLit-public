"""Fig. 4B (page 6, raster): APD80 per microtissue at 0 uM E4031 (black circles) and 2 uM E4031
(blue squares: no EAD; red stars: EAD), each with a mean +/- SD bar ("Values shown by lines in (B)
are means +/- SD").

The figure is an embedded 300 dpi JPEG, read from a 300 dpi render of the crop.
No group's markers all stand alone: the black circles at 0 uM merge into one band, red stars touch
and overlap, and several blue squares sit under red stars or under the blue bar. So no points are
counted (countable: false) and only the bars are read.

Y axis: major ticks are the long tick rows left of the y axis line (minor ticks are shorter),
labelled 1000, 800, 600, 400, 200, 0 from top to bottom. Category columns: the tick marks under
the x axis line.

Bars: a bar line is a run of rows where the bar's colour fills both side segments of the line
around the category column. Mean lines are wide (side segments CENTRE_SEG away from the column);
SD caps are narrower (CAP_SEG); a red star is narrower than either window pair, so a single star
cannot fill both sides. The upper error is the nearest cap row-run above the mean line.
The 0 uM bar is drawn in light grey over the black circles (a dark line just below the grey lower
cap is not read).
"""
import numpy as np

from livinglit.figures.source import calibrate, colour_mask, point

DPI = 300
UNC_PX = 0.6
TICK_MAJOR = 5         # px: a major tick sticks out 5-7 px left of the axis line (minor: 2-3)
CENTRE_SEG = (14, 28)  # px from the category column: both sides filled -> mean line
CAP_SEG = (7, 13)      # px from the category column: both sides filled -> cap (or mean)
FILL = 0.7
MIN_ROWS = 3           # bar lines are 3-4 px thick; two stars side by side fill both segments for 2 rows at most


def _black(img):
    a = img.astype(int)
    return (a.max(axis=2) < 110) & ((a.max(axis=2) - a.min(axis=2)) < 40)


def _grey(img):
    a = img.astype(int)
    return (a.max(axis=2) > 150) & (a.max(axis=2) < 236) & ((a.max(axis=2) - a.min(axis=2)) < 25)


def _runs(rows):
    out, cur = [], []
    for r in rows:
        if cur and r != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    return out


def _axes(img):
    blk = _black(img)
    cols = blk[:, : img.shape[1] // 3].sum(0)
    full = np.nonzero(cols >= 0.8 * cols.max())[0]
    ax_left = int(full.min())
    left = blk[:, ax_left - TICK_MAJOR - 3: ax_left].sum(1)
    majors = _runs([int(r) for r in np.nonzero(left >= TICK_MAJOR)[0]])
    centres = [float(np.mean(r)) for r in majors]
    labels = [1000.0, 800.0, 600.0, 400.0, 200.0, 0.0]
    if len(centres) != len(labels):
        raise ValueError(f"expected 6 major y ticks, found {len(centres)}: {centres}")
    cal = calibrate(list(zip(centres, labels)))
    base = int(np.argmax(blk.sum(1)))
    while blk[base + 1].sum() > 0.8 * blk[base].sum():
        base += 1
    below = blk[base + 2: base + 8, int(full.max()) + 5:].sum(0)
    xt = [int(full.max()) + 5 + float(np.mean(r)) for r in _runs([int(c) for c in np.nonzero(below >= 4)[0]])]
    if len(xt) != 2:
        raise ValueError(f"expected 2 category ticks, found {xt}")
    top = base
    while blk[top - 1].sum() > 0.8 * blk[base].sum():
        top -= 1
    return cal, xt, top


def _filled(mask, cx, seg):
    c = int(round(cx))
    lo, hi = seg
    left = mask[:, c - hi: c - lo + 1].mean(1)
    right = mask[:, c + lo: c + hi + 1].mean(1)
    return (left >= FILL) & (right >= FILL)


def _bar(mask, cx):
    mean_runs = [r for r in _runs([int(r) for r in np.nonzero(_filled(mask, cx, CENTRE_SEG))[0]])
                 if len(r) >= MIN_ROWS]
    if len(mean_runs) != 1:
        raise ValueError(f"expected one mean line, found {mean_runs}")
    m = mean_runs[0]
    caps = [r for r in _runs([int(r) for r in np.nonzero(_filled(mask, cx, CAP_SEG))[0]])
            if r[-1] < m[0] and len(r) >= MIN_ROWS]
    if not caps:
        raise ValueError("no upper SD cap found")
    up = caps[-1]
    return float(np.mean(m)), float(np.mean(up)), (cx, float(np.mean(m)))


def read(fig):
    img, scale = fig.render(DPI)
    cal, (x0, x2), floor = _axes(img)
    unc = UNC_PX + cal.residual / abs(cal.slope)
    plot = np.zeros(img.shape[:2], bool)
    plot[: floor - 2, int(x0) - 60:] = True  # inside the plotting area: no tick labels, no axis line edges
    bars = {
        "0 uM": (_grey(img) & plot, x0),
        "2 uM no EAD": (colour_mask(img, (0, 0, 255), 110) & plot, x2),
        "2 uM EAD": (colour_mask(img, (255, 0, 0), 110) & plot, x2),
    }
    groups = {}
    for label, (mask, cx) in bars.items():
        my, ey, _ = _bar(mask, cx)
        groups[label] = {
            "points": [],
            "countable": False,
            "bar": {"mean": [cal.value(my), *cal.interval(my, unc)],
                    "error": [cal.value(ey), *cal.interval(ey, unc)]},
        }
    return {"groups": groups}
