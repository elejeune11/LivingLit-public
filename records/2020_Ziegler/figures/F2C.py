"""Fig. 2C (zbc17659.pdf p. 4): qRT-PCR, Rel. mRNA expression of OCT4, SOX2, NANOG in WT, PRKAB1-/-, PRKAB2-/-.

The figure is one embedded raster image (~300 dpi). Bars are black (WT), mid grey (PRKAB1-/-) and light grey
(PRKAB2-/-) with black outlines; individual values are dark grey dots (grey level ~45) drawn over bars and error bars.

Calibration: the y-axis tick marks (raster) are found as short dark horizontal runs left of the axis line; their
values 0.0, 0.5, 1.0, 1.5, 2.0 are the printed tick labels (raster text, top to bottom 2.0 ... 0.0).

Dots: pixels of the dot grey (30-60, morphologically opened to drop 1-px antialiased edges) give one blob per dot.
A dot stands alone only if its blob in a looser mask (25-62) is the size of one dot; a group with any dot that
touches another is not countable and returns its bar only.
Bars: the mean is the centre of the bar's top outline (median over columns clear of dots and error bar); the
error is the centre of the error-bar cap above it.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
TICK_VALUES = [2.0, 1.5, 1.0, 0.5, 0.0]  # printed labels, top to bottom
GENES = ["oct4", "sox2", "nanog"]        # x-axis labels, left to right
LINES = ["wt", "ko1", "ko2"]             # legend: WT, PRKAB1-/-, PRKAB2-/- (bar order within each gene)
ONE_DOT_MAX_AREA = 70                    # a single dot is ~40-60 px at 300 dpi
ONE_DOT_MAX_BOX = 10


def _runs(mask_1d):
    out, start = [], None
    for i, v in enumerate(list(mask_1d) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def _dot_blobs(g, lo, hi):
    m = ((g >= lo) & (g <= hi)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return blobs(m, min_area=20)


def read(fig):
    img, s = fig.render(DPI)
    g = img[:, :, 0].astype(int)
    h, w = g.shape
    unc_pt = 0.6 / s  # 0.6 px at 300 dpi, in page points

    # y axis: the tallest dark column in the left third
    dark = g < 80
    cols = dark[:, : w // 3].sum(axis=0)
    ax = int(np.argmax(cols))
    # tick marks: dark runs in the columns just left of the axis line
    left = dark[:, ax - 6: ax - 1].all(axis=1)
    runs = _runs(left)
    if len(runs) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(runs)}")
    # tick centre: darkness-weighted row over the tick's neighbourhood; line width: darkness integral (px)
    ticks, widths = [], []
    for a, b in runs:
        rows = np.arange(a - 3, b + 4)
        wgt = (255 - g[a - 3: b + 4, ax - 6: ax - 1]).mean(axis=1).astype(float)
        ticks.append(float((rows * wgt).sum() / wgt.sum()))
        widths.append(float(wgt.sum() / 255))
    line_width = float(np.median(widths))
    cal = calibrate([(fig.to_page(0, t, s)[1], v) for t, v in zip(ticks, TICK_VALUES)])
    base = int(round(ticks[-1]))

    # bars: non-white runs a few px above the baseline, right of the axis
    row = g[base - 6, ax + 3:] < 245
    bars = [(a + ax + 3, b + ax + 3) for a, b in _runs(row) if b - a > 20]
    if len(bars) != len(GENES) * len(LINES):
        raise ValueError(f"expected 9 bars, found {len(bars)}")

    tight = _dot_blobs(g, 30, 60)
    loose = _dot_blobs(g, 25, 62)

    def alone(b):
        for L in loose:
            x0, y0, bw, bh = L["box"]
            if x0 <= b["x"] <= x0 + bw and y0 <= b["y"] <= y0 + bh:
                return L["area"] <= ONE_DOT_MAX_AREA and max(bw, bh) <= ONE_DOT_MAX_BOX
        return False

    def widen(lo, hi):
        return lo - cal.residual, hi + cal.residual

    def val(py_px, px_px):
        x, y = fig.to_page(px_px, py_px, s)
        p = point(cal, y, unc_pt, (x, y))
        p["lo"], p["hi"] = widen(p["lo"], p["hi"])
        return p

    def crossing(col):
        """Sub-pixel row where the bar body's top edge crosses grey level 128 (going down), and the body top row."""
        r = base - 1
        while r > 0 and g[r, col] < 245:  # bar body (fill or outline) up from the baseline
            r -= 1
        k = r + 1
        while k < base and g[k, col] >= 128:
            k += 1
        a, b = g[k - 1, col], g[k, col]
        return (k - 1) + (a - 128) / (a - b) if a != b else float(k), k

    # per bar: top-edge crossings over columns clear of the error bar and of dots that reach the bar top
    # (a dot sitting on the edge shifts its columns; dots above the bar are cut off by white and do not)
    per_bar = []
    for i, (x0, x1) in enumerate(bars):
        dots = sorted((b for b in tight if x0 <= b["x"] <= x1 and b["y"] < base - 3), key=lambda b: b["y"])
        c = (x0 + x1) // 2
        cols = [col for col in range(x0 + 3, x1 - 2) if abs(col - c) > 6]
        edge0 = float(np.median([crossing(col)[0] for col in cols]))
        busy = set()
        for b in dots:
            bx, by, bw, bh = b["box"]
            if by - 3 <= edge0 <= by + bh + 3:
                busy |= set(range(bx - 2, bx + bw + 3))
        clear = [col for col in cols if col not in busy]
        edge = float(np.median([crossing(col)[0] for col in clear])) if clear else edge0
        per_bar.append((x0, x1, c, dots, edge, len(clear)))
    half = line_width / 2  # the outline's centre lies half a line width below its top edge

    groups = {}
    for i, (x0, x1, c, dots, edge, n_clear) in enumerate(per_bar):
        label = f"{GENES[i // 3]}/{LINES[i % 3]}"
        countable = all(alone(b) for b in dots)
        m = val(edge + half, c)
        bar = {"mean": [m["value"], m["lo"], m["hi"]]}
        # error cap: in the centre column go up from the bar top through non-white pixels; cap rows are rows
        # whose neighbours c±4 are dark too; the cap centre is the darkness-weighted row over c-4..c+4
        r = int(edge) - 1
        caps = []
        while r > 0 and g[r, c] < 200:
            if g[r, c - 4] < 120 and g[r, c + 4] < 120:
                caps.append(r)
            r -= 1
        if caps:
            top_cap = min(caps)
            rows = np.arange(top_cap - 2, top_cap + 4)
            wgt = (255 - g[top_cap - 2: top_cap + 4, c - 4: c + 5]).sum(axis=1).astype(float)
            wgt = np.where(wgt > 0.25 * wgt.max(), wgt, 0.0)
            # keep only the cap's own contiguous rows from top_cap downwards
            keep = rows <= top_cap + max(1, int(round(2 * half)))
            wgt = wgt * keep
            e = val(float((rows * wgt).sum() / wgt.sum()), c)
            bar["error"] = [e["value"], e["lo"], e["hi"]]
        groups[label] = {
            "points": [val(b["y"], b["x"]) for b in dots] if countable else [],
            "countable": countable,
            "bar": bar,
        }
    return {"groups": groups}
