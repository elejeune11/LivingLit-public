"""Fig. 5D (zbc17659.pdf p. 8): qRT-PCR, Norm. mRNA expression of GATA4 at day 2 (left sub-panel) and NKX2.5 at
day 4 (right sub-panel) in PRKAB1-/- (mid grey bar), PRKAB1-/-_pLV-β1 (dark chequered bar), PRKAB2-/- (light grey
bar) and PRKAB2-/-_pLV-β2 (black-and-white chequered bar); individual values are black dots, drawn over bars,
outlines and error bars. Only the PRKAB2 pair (ko2, ko2_resc) is returned: it is the pair the items F5D_*_b2 compare.

The figure is one embedded raster image (~300 dpi), read at 300 dpi. Each sub-panel has its own y axis: the axis is
a dark column spanning most of the crop height; its tick marks are short dark horizontal runs just left of it, whose
values are the printed tick labels (raster text, top to bottom): GATA4 0.020, 0.015, 0.010, 0.005, 0.000; NKX2.5
0.008, 0.006, 0.004, 0.002, 0.000.

Bars: the four non-white runs of bar width just above the baseline in each sub-panel, in x-label order. Mean = upper
edge of the bar's top outline (first row whose dark fraction across the bar exceeds 0.85; sub-pixel 128 crossing on
the median profile over columns clear of dots and the error bar) plus half the outline width (taken from the tick
marks). Error = centre of the error-bar cap above the bar top, located on the dark mask with dots removed.

Dots: the dark mask (< 128) opened with a 7x7 ellipse removes lines (2 px), the chequer squares and the asterisks,
leaving one blob per dot (diameter ~9-10 px); each is assigned to the bar whose x range holds it. A group is
countable only if every blob is one dot (area and box of one dot) and no dot lies on a chequered fill: there the
pattern's black squares fuse with the dot, so it does not stand alone. Countable groups return their dots; the
others return their bar only.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
PANELS = [("gata4", [0.020, 0.015, 0.010, 0.005, 0.0]), ("nkx25", [0.008, 0.006, 0.004, 0.002, 0.0])]  # left to right
LINES = ["ko1", "ko1_resc", "ko2", "ko2_resc"]  # x labels: PRKAB1-/-, PRKAB1-/-_pLV-β1, PRKAB2-/-, PRKAB2-/-_pLV-β2
KEEP = {"ko2", "ko2_resc"}
ONE_DOT_MAX_AREA = 75
ONE_DOT_MAX_BOX = 11


def _runs(mask_1d):
    out, start = [], None
    for i, v in enumerate(list(mask_1d) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def read(fig):
    img, s = fig.render(DPI)
    g = img.astype(int).mean(axis=2)
    h, w = g.shape
    unc_px = 0.6

    dark = (g < 128).astype(np.uint8)
    opened = cv2.morphologyEx(dark, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    dot_px = cv2.dilate(opened, np.ones((3, 3), np.uint8)).astype(bool)

    # y axes: dark columns spanning most of the crop height that carry tick marks just to their left
    cols = (g < 80).sum(axis=0)
    tall = cols > 0.8 * cols.max()
    axes = [a for a, b in _runs(tall)
            if a > 8 and len(_runs((g[:, a - 6: a - 1] < 80).all(axis=1))) >= 4]
    if len(axes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {axes}")

    groups = {}
    for k, (gene, tick_vals) in enumerate(PANELS):
        ax = axes[k]
        right = axes[k + 1] - 40 if k + 1 < len(axes) else w
        left = (g[:, ax - 6: ax - 1] < 80).all(axis=1)
        runs = _runs(left)
        if len(runs) != len(tick_vals):
            raise ValueError(f"{gene}: expected {len(tick_vals)} y ticks at column {ax}, found {runs}")
        ticks, widths = [], []
        for a, b in runs:
            rows = np.arange(a - 3, b + 4)
            wgt = (255 - g[a - 3: b + 4, ax - 6: ax - 1]).mean(axis=1).astype(float)
            ticks.append(float((rows * wgt).sum() / wgt.sum()))
            widths.append(float(wgt.sum() / 255))
        cal = calibrate([(fig.to_page(0, t, s)[1], v) for t, v in zip(ticks, tick_vals)])
        base = int(round(ticks[-1]))
        half = float(np.median(widths)) / 2

        def val(py, px, extra_px=0.0):
            x, y = fig.to_page(px, py, s)
            p = point(cal, y, (unc_px + extra_px) / s, (x, y))
            p["lo"], p["hi"] = p["lo"] - cal.residual, p["hi"] + cal.residual
            return p

        row = (g[base - 5, ax + 3: right] < 245).astype(np.uint8)
        row = cv2.morphologyEx(row.reshape(1, -1), cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8)).ravel()
        bars_px = [(a + ax + 3, b + ax + 3) for a, b in _runs(row) if 30 <= b - a <= 120]
        if len(bars_px) != len(LINES):
            raise ValueError(f"{gene}: expected {len(LINES)} bars, found {bars_px}")

        dots_all = [b for b in blobs(opened, min_area=20)
                    if ticks[0] - 15 < b["y"] < base + 8 and ax + 3 < b["x"] < right]

        for i, (x0, x1) in enumerate(bars_px):
            line = LINES[i]
            if line not in KEEP:
                continue
            c = int(round((x0 + x1) / 2))
            dots = [b for b in dots_all if x0 - 2 <= b["x"] <= x1 + 2]
            inner = slice(x0 + 3, x1 - 2)
            frac = (g[:, inner] < 80).mean(axis=1)
            top = next(r for r in range(int(ticks[0]) - 10, base) if frac[r] > 0.85)
            busy = set(range(c - 13, c + 14))
            for b in dots:
                bx, by, bww, bh = b["box"]
                busy |= set(range(bx - 2, bx + bww + 3))
            clear = [col for col in range(x0 + 4, x1 - 3) if col not in busy]
            prof = np.median(g[top - 4: top + 2, clear], axis=1)
            kk = int(np.argmax(prof < 128))
            a_, b_ = prof[kk - 1], prof[kk]
            edge = (top - 4) + (kk - 1) + (a_ - 128) / (a_ - b_)
            mn = val(edge + half, c)
            bar = {"mean": [mn["value"], mn["lo"], mn["hi"]]}

            # error bar: the stem is the darkest dot-free column near the centre just above the bar top; walk up it
            # while dark; the cap's upper edge is the stem's top end, its centre half a line width lower. A stem top
            # inside a dot cannot be told from the dot and gives no error.
            seg = slice(max(top - 12, 0), top - 3)
            cand = [col for col in range(c - 4, c + 5) if not dot_px[seg, col].any()]
            if cand and min(g[seg, col].mean() for col in cand) < 128:
                sc = min(cand, key=lambda col: g[seg, col].mean())
                r = top - 3
                while r > 0 and g[r - 1, sc] < 128:
                    r -= 1
                if r < top - 4 and not dot_px[r - 2: r + 1, sc - 1: sc + 2].any():
                    a_, b_ = g[r - 1, sc], g[r, sc]
                    e = val((r - 1) + (a_ - 128) / (a_ - b_) + half, c)
                    bar["error"] = [e["value"], e["lo"], e["hi"]]

            fill = (g[top + 4: base - 3, inner] < 80).mean()
            patterned = 0.25 < fill < 0.75
            on_fill = [b for b in dots if b["box"][1] + b["box"][3] > top + 2]
            single = all(b["area"] <= ONE_DOT_MAX_AREA and max(b["box"][2:]) <= ONE_DOT_MAX_BOX for b in dots)
            countable = single and not (patterned and on_fill)
            pts = []
            if countable:
                for b in dots:
                    bx, by, bww, bh = b["box"]
                    touches = dark[by - 1: by + bh + 1, bx - 1: bx + bww + 1].sum() > b["area"] * 1.6
                    pts.append(val(b["y"], b["x"], 1.0 if touches else 0.0))
            groups[f"{gene}/{line}"] = {"points": pts, "countable": countable, "bar": bar}
    return {"groups": groups}
