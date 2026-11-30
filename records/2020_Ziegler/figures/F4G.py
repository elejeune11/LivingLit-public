"""Fig. 4G (zbc17659.pdf p. 7): qRT-PCR at day 2, Rel. mRNA expression of SMAD2, SMAD4, FOXH1, CTNNB1 and YAP1
in WT (black bars) and PRKAB2-/- (grey bars, ~169) hiPSCs; individual values are grey dots (~65) drawn over bars,
outlines and error bars.

The whole page is one embedded raster image (~300 dpi). Calibration: the y axis is the darkest column in the left
part of the crop; its tick marks are short dark horizontal runs just left of it, whose values are the printed tick
labels 1.5, 1.0, 0.5, 0.0 (raster text, top to bottom).

Bars: the ten non-white runs of bar width just above the baseline, in gene order, WT then PRKAB2-/- for each gene.
Mean = the bar's top edge (median over columns clear of dots and the error bar) plus half the outline width;
error = centre of the error-bar cap above the bar top. Only the genes with item groups are returned (SMAD4 is not).

Dots: pixels of the dot grey (40-100, opened 3x3) give one blob per dot; each is assigned to the nearest bar centre
(within one bar width). A dot cut by a black line is located from its uncut edge and one dot diameter, with 1 px
more uncertainty. A group with any blob larger than one dot (touching dots) is not countable and returns its bar only.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
TICKS = [1.5, 1.0, 0.5, 0.0]                         # printed y tick labels, top to bottom
GENES = ["smad2", "smad4", "foxh1", "ctnnb1", "yap1"]  # x-axis labels, left to right
LINES = ["wt", "ko2"]                                # legend: WT, PRKAB2-/- (bar order within each gene)
KEEP = {"smad2", "foxh1", "ctnnb1", "yap1"}
ONE_DOT_MAX_AREA = 115
ONE_DOT_MAX_BOX = 12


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

    cols = (g < 80).sum(axis=0)
    ax = int(np.argmax(cols[: w // 4]))
    while ax > 0 and cols[ax - 1] > 0.9 * cols[ax]:
        ax -= 1
    left = (g[:, ax - 6: ax - 1] < 80).all(axis=1)
    runs = _runs(left)
    if len(runs) != len(TICKS):
        raise ValueError(f"expected {len(TICKS)} y ticks at column {ax}, found {runs}")
    ticks, widths = [], []
    for a, b in runs:
        rows = np.arange(a - 3, b + 4)
        wgt = (255 - g[a - 3: b + 4, ax - 6: ax - 1]).mean(axis=1).astype(float)
        ticks.append(float((rows * wgt).sum() / wgt.sum()))
        widths.append(float(wgt.sum() / 255))
    cal = calibrate([(fig.to_page(0, t, s)[1], v) for t, v in zip(ticks, TICKS)])
    base = int(round(ticks[-1]))
    half = float(np.median(widths)) / 2

    def val(py, px, extra_px=0.0):
        x, y = fig.to_page(px, py, s)
        p = point(cal, y, (unc_px + extra_px) / s, (x, y))
        p["lo"], p["hi"] = p["lo"] - cal.residual, p["hi"] + cal.residual
        return p

    row = g[base - 8, ax + 3:] < 245
    bars_px = [(a + ax + 3, b + ax + 3) for a, b in _runs(row) if 30 <= b - a <= 100]
    if len(bars_px) != len(GENES) * len(LINES):
        raise ValueError(f"expected {len(GENES) * len(LINES)} bars, found {bars_px}")
    bw = int(np.median([b - a for a, b in bars_px]))
    centres = [(a + b) / 2 for a, b in bars_px]

    m = ((g >= 40) & (g <= 100)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    all_dots = [b for b in blobs(m, min_area=20) if b["x"] > ax + 3 and b["y"] < base + 4]
    single = [b for b in all_dots if b["area"] <= ONE_DOT_MAX_AREA and max(b["box"][2:]) <= ONE_DOT_MAX_BOX]
    full = [b for b in single if min(b["box"][2:]) >= 9]
    D = float(np.median([b["box"][3] for b in full]))
    owner = {}
    for b in all_dots:
        dist = [abs(b["x"] - c) for c in centres]
        i = int(np.argmin(dist))
        if dist[i] <= bw / 2 + 4:
            owner[id(b)] = i

    def crossing(col):
        r = base - 1
        while r > 1 and not (g[r, col] >= 245 and g[r - 1, col] >= 245):
            r -= 1
        kk = r + 1
        while kk < base and g[kk, col] >= 128:
            kk += 1
        a_, b_ = g[kk - 1, col], g[kk, col]
        return (kk - 1) + (a_ - 128) / (a_ - b_) if a_ != b_ else float(kk)

    groups = {}
    for i, (x0, x1) in enumerate(bars_px):
        gene, line = GENES[i // 2], LINES[i % 2]
        if gene not in KEEP:
            continue
        dots = [b for b in all_dots if owner.get(id(b)) == i]
        c = int(round(centres[i]))
        busy = set(range(c - 7, c + 8))
        for b in dots:
            bx, by, bww, bh = b["box"]
            busy |= set(range(bx - 2, bx + bww + 3))
        clear = [col for col in range(x0 + 4, x1 - 3) if col not in busy]
        edge = float(np.median([crossing(col) for col in clear]))
        mn = val(edge + half, c)
        bar = {"mean": [mn["value"], mn["lo"], mn["hi"]]}
        dot_rows = set()
        for b in dots:
            bx, by, bww, bh = b["box"]
            if bx - 4 <= c <= bx + bww + 3:
                dot_rows |= set(range(by - 1, by + bh + 1))
        r = int(edge) - 1
        caps = []
        while r > 0 and (g[r, c] < 200 or r in dot_rows):
            if g[r, c - 4] < 100 and g[r, c + 4] < 100 and r not in dot_rows:
                caps.append(r)
            r -= 1
        if caps:
            top_cap = min(caps)
            rows = np.arange(top_cap - 2, top_cap + 4)
            wgt = (255 - g[top_cap - 2: top_cap + 4, c - 5: c + 6]).sum(axis=1).astype(float)
            wgt = np.where(wgt > 0.25 * wgt.max(), wgt, 0.0)
            wgt = wgt * (rows <= top_cap + max(1, int(round(2 * half))))
            e = val(float((rows * wgt).sum() / wgt.sum()), c)
            bar["error"] = [e["value"], e["lo"], e["hi"]]

        countable = all(b in single for b in dots)
        pts = []
        if countable:
            for b in dots:
                bx, by, bww, bh = b["box"]
                cy, extra = b["y"], 0.0
                if bh < D - 0.5:
                    above = np.mean(g[by - 1, bx: bx + bww] < 40)
                    below = np.mean(g[by + bh, bx: bx + bww] < 40)
                    cy = (by + bh - 1) - (D - 1) / 2 if above >= below else by + (D - 1) / 2
                    extra = 1.0
                pts.append(val(cy, b["x"], extra))
        groups[f"{gene}/{line}"] = {"points": pts, "countable": countable, "bar": bar}
    return {"groups": groups}
