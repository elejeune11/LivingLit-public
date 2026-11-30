"""Fig. 2D (zbc17659.pdf p. 4): qRT-PCR, Norm. mRNA levels (x10^-5) of T, SOX17 and PAX6 in WT, PRKAB1-/- and
PRKAB2-/- hiPSCs, undifferentiated (black bars) and differentiated (grey bars).

The figure is one embedded raster image (~300 dpi). The crop holds three panels (T, SOX17, PAX6, left to right), each
with a broken y axis: the upper segment carries the differentiated (grey) bars, the lower one the undifferentiated
(black) bars. Only the differentiated groups are read (the items listed for this unit compare differentiated groups);
they are calibrated on the upper axis segment alone.

Calibration: per panel, the y axis is a tall dark column; its upper segment is the topmost dark run in that column.
Tick marks are short dark horizontal runs just left of that segment; their values are the printed tick labels
(raster text): T 2500..500, SOX17 1000..200, PAX6 2000..500 (top to bottom).

Dots: dark grey dots (grey level ~45, the same image as Fig. 2C) found as pixels 30-60, opened 3x3; a dot stands
alone only if its blob in a looser mask (25-62) is the size of one dot. A group with any dot that touches another is
not countable and returns its bar only.
Bars: mean = centre of the bar's top outline (median over columns clear of the error bar and of dots on the edge);
error = centre of the black cap at the top of the error bar.

A WT group belongs to two items (the PRKAB1-/- and the PRKAB2-/- comparison), so it is returned under two labels.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
PANELS = [  # left to right: gene, upper-segment tick values (top to bottom)
    ("t", [2500, 2000, 1500, 1000, 500]),
    ("sox17", [1000, 800, 600, 400, 200]),
    ("pax6", [2000, 1500, 1000, 500]),
]
LINES = ["wt_di", "ko1_di", "ko2_di"]  # grey bars left to right: WT, PRKAB1-/-, PRKAB2-/- (differentiated)
LABELS = {  # label -> (gene, line); a WT group serves both items of its gene
    "{g}_ko2/ko2_di": "ko2_di", "{g}_ko2/wt_di": "wt_di", "{g}_ko1/wt_di": "wt_di", "{g}_ko1/ko1_di": "ko1_di",
}
ONE_DOT_MAX_AREA = 70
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


def _axes(g):
    """x of the three y-axis lines: the tallest dark columns, at least 300 px apart."""
    cols = (g < 80).sum(axis=0)
    out = []
    for c in np.argsort(cols)[::-1]:
        if all(abs(int(c) - a) > 300 for a in out):
            out.append(int(c))
        if len(out) == 3:
            break
    return sorted(out)


def read(fig):
    img, s = fig.render(DPI)
    g = img[:, :, 0].astype(int)
    h, w = g.shape
    unc_pt = 0.6 / s
    dark = g < 80
    axes = _axes(g)
    tight = _dot_blobs(g, 30, 60)
    loose = _dot_blobs(g, 25, 62)

    def alone(b):
        for L in loose:
            x0, y0, bw, bh = L["box"]
            if x0 <= b["x"] <= x0 + bw and y0 <= b["y"] <= y0 + bh:
                return L["area"] <= ONE_DOT_MAX_AREA and max(bw, bh) <= ONE_DOT_MAX_BOX
        return False

    groups = {}
    for k, (gene, tick_values) in enumerate(PANELS):
        ax = axes[k]
        right = axes[k + 1] - 150 if k + 1 < len(axes) else w
        # upper axis segment: topmost long dark run in the axis column (either of its two px columns)
        col = dark[:, ax] | dark[:, ax + 1]
        segs = [(a, b) for a, b in _runs(col) if b - a > 40]
        top, bot = segs[0]
        left = dark[:, ax - 6: ax - 1].all(axis=1)
        runs = [(a, b) for a, b in _runs(left) if top - 4 <= a and b <= bot + 4]
        # where the axis is broken by a printed break mark (SOX17, PAX6), that mark is one more short horizontal run
        # at the segment's lower end; the ticks are the first runs from the top, and must be evenly spaced
        if len(runs) < len(tick_values):
            raise ValueError(f"{gene}: expected {len(tick_values)} upper ticks, found {len(runs)}")
        runs = runs[: len(tick_values)]
        gaps = np.diff([(a + b) / 2 for a, b in runs])
        if gaps.max() - gaps.min() > 2:
            raise ValueError(f"{gene}: upper ticks not evenly spaced: {gaps}")
        ticks, widths = [], []
        for a, b in runs:
            rows = np.arange(a - 3, b + 4)
            wgt = (255 - g[a - 3: b + 4, ax - 6: ax - 1]).mean(axis=1).astype(float)
            ticks.append(float((rows * wgt).sum() / wgt.sum()))
            widths.append(float(wgt.sum() / 255))
        half = float(np.median(widths)) / 2
        cal = calibrate([(fig.to_page(0, t, s)[1], v) for t, v in zip(ticks, tick_values)])
        ref = bot - 4  # a row inside the grey bars just above the segment's lower end, below every bar top

        row = g[ref, ax + 4: right] < 245
        bars = [(a + ax + 4, b + ax + 4) for a, b in _runs(row) if b - a > 20]
        if len(bars) != len(LINES):
            raise ValueError(f"{gene}: expected 3 grey bars, found {len(bars)}")

        def val(py_px, px_px):
            x, y = fig.to_page(px_px, py_px, s)
            p = point(cal, y, unc_pt, (x, y))
            p["lo"], p["hi"] = p["lo"] - cal.residual, p["hi"] + cal.residual
            return p

        def crossing(c):
            r = ref
            while r > 0 and g[r, c] < 245:
                r -= 1
            kk = r + 1
            while kk < ref and g[kk, c] >= 128:
                kk += 1
            a, b = g[kk - 1, c], g[kk, c]
            return (kk - 1) + (a - 128) / (a - b) if a != b else float(kk)

        for i, (x0, x1) in enumerate(bars):
            dots = sorted((b for b in tight if x0 <= b["x"] <= x1 and top - 10 <= b["y"] < ref),
                          key=lambda b: b["y"])
            c = (x0 + x1) // 2
            cols = [cc for cc in range(x0 + 3, x1 - 2) if abs(cc - c) > 6]
            edge0 = float(np.median([crossing(cc) for cc in cols]))
            busy = set()
            for b in dots:
                bx, by, bw, bh = b["box"]
                if by - 3 <= edge0 <= by + bh + 3:
                    busy |= set(range(bx - 2, bx + bw + 3))
            clear = [cc for cc in cols if cc not in busy]
            edge = float(np.median([crossing(cc) for cc in clear])) if clear else edge0
            m = val(edge + half, c)
            bar = {"mean": [m["value"], m["lo"], m["hi"]]}
            # error cap: up the centre column through non-white pixels; cap rows are black at c-4 or c+4 (a dot,
            # grey ~45, may cover one end of the cap; the whisker alone is ~3 px wide and black at neither)
            r = int(edge) - 1
            caps = []
            while r > 0 and g[r, c] < 200:
                if g[r, c] < 30 and (g[r, c - 4] < 30 or g[r, c + 4] < 30):
                    caps.append(r)
                r -= 1
            if caps:
                top_cap = min(caps)
                rows = np.arange(top_cap - 2, top_cap + 4)
                wgt = (255 - g[top_cap - 2: top_cap + 4, c - 4: c + 5]).sum(axis=1).astype(float)
                wgt = np.where(wgt > 0.25 * wgt.max(), wgt, 0.0)
                wgt = wgt * (rows <= top_cap + max(1, int(round(2 * half))))
                e = val(float((rows * wgt).sum() / wgt.sum()), c)
                bar["error"] = [e["value"], e["lo"], e["hi"]]
            countable = bool(dots) and all(alone(b) for b in dots)
            line = LINES[i]
            for pattern, ln in LABELS.items():
                if ln == line:
                    groups[pattern.format(g=gene)] = {
                        "points": [val(b["y"], b["x"]) for b in dots] if countable else [],
                        "countable": countable,
                        "bar": dict(bar),
                    }
    return {"groups": groups}
