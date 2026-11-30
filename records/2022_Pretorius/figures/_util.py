"""Helpers for this paper's Fig. 4 bar panels (one embedded raster image, ~300 dpi, GraphPad style).

Each panel: a y axis with short tick marks left of the axis line, bars with a dark outline, one SEM
whisker with caps, and filled circular markers (~9 px across at 300 dpi) in the bar's colour family
(Control black, Stretch orange, High Voltage light blue). Read at 300 dpi.

- axis: the y axis line is the column with the longest dark vertical run; tick marks are the dark rows
  2-5 px left of it; tick label values are raster text, so each panel script writes them (top to bottom).
- bar top (mean): over the bar's inner columns, the median row profile is non-white from the x axis up to
  the bar's top stroke; the stroke is the dark run (<= 4 px) at the top of that region, and the mean is its
  darkness-weighted centre.
- upper error end: per column within the cap's half-width on either side of the whisker, the nearest
  thin (<= 4 px) run of ink (min channel < 200; the background above a bar is white) above the bar top; the median over columns that agree is the cap's centre.
  The whisker column must be inked between the bar top and the cap (gaps up to one marker), else it fails.
  A panel script marks a bar whose error bar is not visible (error: False); its mean is returned alone.
- markers: a colour mask, restricted to the bar's columns and the plot rows, opened with a 5-px disc
  (removes 1-2 px lines and anti-aliased edges touching a marker; a 9-px marker survives); blobs of one
  marker's size are markers. A group is countable only if exactly n blobs of one marker's area are found.
Intervals: 0.6 px at 300 dpi plus the calibration misfit.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
UNC_PX = 0.6
DARK = 100                 # min channel below this: outline, axis, ticks (bar fills are lighter)
FILLED = 245              # median min channel below this: inside a bar (fills, markers, whisker)
INK = 200                  # min channel below this above a bar (white background): whisker, cap (anti-aliased)
MARKER_AREA = (35, 95)     # px² of one marker at 300 dpi
MARKER_SIDE = (7, 12)      # px, bounding box side of one marker


def runs(flags):
    out, start = [], None
    for i, f in enumerate(flags):
        if f and start is None:
            start = i
        if not f and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(flags) - 1))
    return out


def centre(weights, a, b):
    r = np.arange(a, b + 1)
    w = weights[a:b + 1].astype(float)
    return float((r * w).sum() / w.sum())


def minch(img):
    return img.astype(int).min(axis=2)


def axes(img):
    """(y axis column, x axis row): the longest dark vertical run in the left part; the darkest long row."""
    d = minch(img) < DARK
    best = (0, -1)
    for x in range(img.shape[1] // 2):
        r = runs(d[:, x])
        L = max((b - a + 1 for a, b in r), default=0)
        if L > best[0]:
            best = (L, x)
    ax = best[1]
    rowlen = []
    for y in range(img.shape[0]):
        r = runs(d[y, ax:])
        rowlen.append(max((b - a + 1 for a, b in r if a == 0), default=0))
    return ax, int(np.argmax(rowlen))


def ticks(img, values):
    """(px row, value) for the tick marks left of the y axis, matched top to bottom to values."""
    ax, xrow = axes(img)
    m = minch(img)
    cols = m[:, ax - 5:ax - 1]
    dark = cols.mean(axis=1) < 140
    dark[xrow + 3:] = False
    weights = 255.0 - cols.mean(axis=1)
    r = [(a, b) for a, b in runs(dark) if b - a + 1 <= 5]
    if len(r) != len(values):
        raise ValueError(f"found {len(r)} tick marks, expected {len(values)}")
    return [(centre(weights, a, b), v) for (a, b), v in zip(r, values)]


def bar_top(img, x0, x1):
    """Px row of the centre of the bar's top stroke, and the first non-white row of the bar."""
    ax, xrow = axes(img)
    m = minch(img)
    prof = np.median(m[:, x0 + 4:x1 - 3], axis=1)   # median over the bar's inner columns
    filled = [(a, b) for a, b in runs(prof[:xrow + 1] < FILLED) if b >= xrow - 1]
    if not filled:
        raise ValueError(f"no filled bar found at x={x0}")
    top = filled[-1][0]                              # first row of the non-white region resting on the x axis
    fill = float(np.median(prof[top + 8:top + 24]))  # the bar's fill level below the stroke
    w = np.clip(fill - prof, 0, None)
    stroke = [(a, b) for a, b in runs(w > 25) if top <= a <= top + 3]
    if len(stroke) != 1 or stroke[0][1] - stroke[0][0] + 1 > 4:
        raise ValueError(f"bar top stroke not found at x={x0}")
    a, b = stroke[0]
    return centre(w, a, b), top


def upper_error(img, cx, a_top, cap_half=9):
    """Px row of the upper cap's centre; a_top is the first non-white row of the bar."""
    m = minch(img)
    d = m < INK
    # whisker: a dark column within cx +/- 2 just above the bar top
    wx = [x for x in range(int(cx) - 2, int(cx) + 3) if d[a_top - 3:a_top, x].all()]
    if not wx:
        raise ValueError(f"no whisker above the bar top at cx={cx}")
    cands = []
    for x in range(int(cx) - cap_half + 2, int(cx) + cap_half - 1):   # the whisker's columns fail the thin test
        col = d[:a_top - 1, x]
        rr = [(a, b) for a, b in runs(col) if b < a_top - 3]   # runs touching the bar top are its stroke
        if not rr:
            continue
        a, b = rr[-1]                      # nearest dark run above the bar top
        if b - a + 1 <= 4:
            cands.append(centre(255.0 - m[:, x], a, b))
    if len(cands) < 4:
        raise ValueError(f"upper cap not found at cx={cx}")
    med = float(np.median(cands))
    agree = [c for c in cands if abs(c - med) <= 1.0]
    if len(agree) < 4:
        raise ValueError(f"upper cap columns disagree at cx={cx}: {cands}")
    cap = float(np.mean(agree))
    # the whisker joins cap and bar top (markers drawn over it may hide up to one marker's height)
    col = d[int(round(cap)):a_top, wx].any(axis=1)
    gaps = [b - a + 1 for a, b in runs(~col)]
    if gaps and max(gaps) > 10:
        raise ValueError(f"whisker does not join cap and bar top at cx={cx}")
    return cap


def colour(img, kind):
    I = img.astype(int)
    R, G, B = I[..., 0], I[..., 1], I[..., 2]
    if kind == "orange":
        return (R > 200) & (G > 120) & (G < 190) & (B < 140)
    if kind == "blue":
        return (B - R > 35) & (R > 110) & (R < 185) & (B > 180)
    if kind == "black":
        return I.max(axis=2) < 70
    raise ValueError(kind)


def markers(img, kind, x0, x1, y_top, y_bottom):
    m = colour(img, kind)
    m[:y_top] = False
    m[y_bottom:] = False
    m[:, :x0] = False
    m[:, x1 + 1:] = False
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k).astype(bool)
    return blobs(m, min_area=10)


def span(cal, pos, unc):
    lo, hi = cal.interval(pos, unc)
    v = cal.value(pos)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read_bars(fig, tick_values, bars, n):
    """bars: label -> (x0, x1, marker kind, error bar visible). Returns read()'s groups for every label."""
    img, scale = fig.render(DPI)
    tk = ticks(img, tick_values)
    cal = calibrate(tk)
    ax, xrow = axes(img)
    y_top = int(min(p for p, _ in tk)) - 6
    groups = {}
    for label, (x0, x1, kind, has_error) in bars.items():
        found = markers(img, kind, x0, x1, y_top, xrow - 1)
        ok = len(found) == n and all(
            MARKER_AREA[0] <= b["area"] <= MARKER_AREA[1]
            and MARKER_SIDE[0] <= b["box"][2] <= MARKER_SIDE[1]
            and MARKER_SIDE[0] <= b["box"][3] <= MARKER_SIDE[1] for b in found)
        pts = []
        if ok:
            for b in sorted(found, key=lambda b: b["y"]):
                p = point(cal, b["y"], UNC_PX, fig.to_page(b["x"], b["y"], scale))
                p["lo"] -= cal.residual
                p["hi"] += cal.residual
                pts.append(p)
        mean, first = bar_top(img, x0, x1)
        bar = {"mean": span(cal, mean, UNC_PX)}
        if has_error:
            bar["error"] = span(cal, upper_error(img, (x0 + x1) / 2, first), UNC_PX)
        groups[label] = {"points": pts, "countable": ok, "bar": bar}
    return groups
