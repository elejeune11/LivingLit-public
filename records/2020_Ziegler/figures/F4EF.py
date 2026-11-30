"""Fig. 4, E and F (zbc17659.pdf p. 7): qRT-PCR, Norm. mRNA expression of T (E) and MESP1 (F) at days 4, 6, 8, 10,
12 and 15 of differentiation in WT, PRKAB1-/- and PRKAB2-/- cells.

The whole page is one embedded raster image (rendered at 300 dpi). The crop spans both panels; each panel is read inside
its own box (page points, below), which keeps out panel D's dots and panel G's axis title. Bars are black (WT), mid grey
(PRKAB1-/-) and light grey (PRKAB2-/-) with black outlines, three per day; individual values are grey dots (grey level
~40-110) drawn over bars, outlines, error bars and the baseline. Blobs inside the legend box are dropped.

Calibration: per panel, the y axis is the darkest column of the box; its tick marks are short dark horizontal runs just
left of it, whose values are the printed tick labels (raster text, top to bottom).

Bars: from day 6 on almost every bar is no higher than the baseline, so the grid comes from two sources: the three bars
of day 4 (all clear of the baseline) give the bar width and the bar pitch within a day; the day label under each day
(dark text below the baseline, centred on the middle bar) gives each day's centre. A bar's left edge is then moved onto
a black left outline found within 3 px in the row 5 px above the baseline, if there is one. Mean = centre of the bar's
top outline (median over columns clear of dots and error bar; a bar no higher than the baseline reads about the
baseline thickness); error = centre of the error-bar cap above it, if one is found.

Dots: pixels of the dot grey (40-110, opened 3x3) give one blob per dot; each is assigned to the nearest bar centre
(blobs farther than one bar width from every bar centre are dropped). A dot cut by a black line is located from its uncut
edge and one dot diameter, with 1 px more uncertainty. A group with any blob larger than one dot (dots touching each
other, common from day 6 on along the baseline) is not countable and returns its bar only. So is a group whose bar top
is less than half a dot above the baseline: its dots all lie at about 0 and can cover one another exactly (T WT day 12
shows two blobs where n is 3/4).
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
PANELS = [  # (gene, panel box (x0, top, x1, bottom), legend box to ignore, printed tick labels top to bottom), page points
    ("t", (315, 395, 522, 532), (446, 397, 516, 433), [0.0006, 0.0004, 0.0002, 0.0000]),
    ("mesp1", (75, 565, 296, 712), (224, 566, 296, 604), [0.0008, 0.0006, 0.0004, 0.0002, 0.0000]),
]
DAYS = [4, 6, 8, 10, 12, 15]    # x-axis labels, left to right
LINES = ["wt", "ko1", "ko2"]    # legend: WT, PRKAB1-/-, PRKAB2-/- (bar order within each day)
ONE_DOT_MAX_AREA = 110          # a single dot is ~80-96 px (10-11 px across) at 300 dpi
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


def _ticks(g, ax, n):
    dark = g < 80
    left = dark[:, ax - 6: ax - 1].all(axis=1)
    runs = _runs(left)
    if len(runs) != n:
        raise ValueError(f"expected {n} y ticks at column {ax}, found {len(runs)}")
    ticks, widths = [], []
    for a, b in runs:
        rows = np.arange(a - 3, b + 4)
        wgt = (255 - g[a - 3: b + 4, ax - 6: ax - 1]).mean(axis=1).astype(float)
        ticks.append(float((rows * wgt).sum() / wgt.sum()))
        widths.append(float(wgt.sum() / 255))
    return ticks, float(np.median(widths))


def _day_labels(g, ax, base, n):
    """Centres (px) of the x-axis day labels: dark text columns in a band below the baseline, grouped by gaps."""
    band = (g[base + 12: base + 50, ax + 3:] < 100).any(axis=0)
    cols = [i + ax + 3 for i, v in enumerate(band) if v]
    groups, cur = [], []
    for c in cols:
        if cur and c - cur[-1] > 20:  # the digits of one label are closer than this
            groups.append(cur)
            cur = []
        cur.append(c)
    if cur:
        groups.append(cur)
    if len(groups) != n:
        raise ValueError(f"expected {n} day labels below the baseline, found {len(groups)}")
    return [(gr[0] + gr[-1]) / 2 for gr in groups]


def _panel(fig, img, s, gene, box, legend, tick_values):
    ox = int(round((box[0] - fig.crop[0]) * s))
    oy = int(round((box[1] - fig.crop[1]) * s))
    sub = img[oy: int(round((box[3] - fig.crop[1]) * s)), ox: int(round((box[2] - fig.crop[0]) * s))]
    g = sub.astype(int).mean(axis=2)
    h, w = g.shape
    unc_px = 0.6

    cols = (g < 80).sum(axis=0)
    ax = int(np.argmax(cols[: w // 2]))
    while ax > 0 and cols[ax - 1] > 0.9 * cols[ax]:
        ax -= 1  # left edge of the axis line
    ticks, line_width = _ticks(g, ax, len(tick_values))
    cal = calibrate([(fig.to_page(0, t + oy, s)[1], v) for t, v in zip(ticks, tick_values)])
    base = int(round(ticks[-1]))
    half = line_width / 2

    def val(py, px, extra_px=0.0):
        x, y = fig.to_page(px + ox, py + oy, s)
        p = point(cal, y, (unc_px + extra_px) / s, (x, y))
        p["lo"], p["hi"] = p["lo"] - cal.residual, p["hi"] + cal.residual
        return p

    lx0, ly0 = (legend[0] - box[0]) * s, (legend[1] - box[1]) * s
    lx1, ly1 = (legend[2] - box[0]) * s, (legend[3] - box[1]) * s

    m = ((g >= 40) & (g <= 110)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    all_dots = [b for b in blobs(m, min_area=20) if b["x"] > ax + 3 and b["y"] < base + 4
                and not (lx0 <= b["x"] <= lx1 and ly0 <= b["y"] <= ly1)]
    single = [b for b in all_dots if b["area"] <= ONE_DOT_MAX_AREA and max(b["box"][2:]) <= ONE_DOT_MAX_BOX]
    full = [b for b in single if min(b["box"][2:]) >= 9]
    D = float(np.median([b["box"][3] for b in full]))  # dot diameter (px)

    # bar width and pitch from the three bars of day 4 (non-white runs of bar width, 8 px above the baseline)
    row = g[base - 8, ax + 3:] < 245
    runs = [(a + ax + 3, b + ax + 3) for a, b in _runs(row) if 20 <= b - a <= 45]
    if len(runs) < 3:
        raise ValueError(f"{gene}: expected the three bars of day 4, found {runs}")
    first = runs[:3]
    bw = int(np.median([b - a for a, b in first]))
    P = float(np.mean([first[1][0] - first[0][0], first[2][0] - first[1][0]]))
    if not (bw < P < 1.5 * bw):
        raise ValueError(f"{gene}: bar pitch {P} does not fit bar width {bw}")
    centres_day = _day_labels(g, ax, base, len(DAYS))
    day4_mid = (first[1][0] + first[1][1]) / 2
    if abs(centres_day[0] - day4_mid) > 4:
        raise ValueError(f"{gene}: day 4 label at {centres_day[0]} is not over the middle bar at {day4_mid}")
    black_rows = g[base - 5] < 100
    bars = []  # (label, x0, x1, day)
    for k, d in enumerate(DAYS):
        for j, line in enumerate(LINES):
            if k == 0:
                x0 = first[j][0]
            else:
                x0 = int(round(centres_day[k] + (j - 1) * P - bw / 2))
                near = [x for x in range(x0 - 3, x0 + 4)
                        if black_rows[x] and not black_rows[x - 1] and not m[base - 5, x]]
                if near:
                    x0 = min(near, key=lambda x: abs(x - x0))
            bars.append((f"{gene}/{line}/d{d}", x0, x0 + bw, d))

    def crossing(col):
        # up the bar body to the first two white rows (the light fill, ~235, has near-white JPEG pixels
        # just under its outline, so one bright pixel does not end the body)
        r = base - 1
        while r > 1 and not (g[r, col] >= 245 and g[r - 1, col] >= 245):
            r -= 1
        kk = r + 1
        while kk < base and g[kk, col] >= 128:
            kk += 1
        a_, b_ = g[kk - 1, col], g[kk, col]
        return (kk - 1) + (a_ - 128) / (a_ - b_) if a_ != b_ else float(kk)

    centres = [(x0 + x1) / 2 for _, x0, x1, _ in bars]
    owner = {}
    for b in all_dots:
        dist = [abs(b["x"] - c) for c in centres]
        i = int(np.argmin(dist))
        if dist[i] <= bw:
            owner[id(b)] = i
    mine = [b for b in all_dots if id(b) in owner]

    groups = {}
    for i, (label, x0, x1, day) in enumerate(bars):
        dots = [b for b in mine if owner[id(b)] == i]
        c = int(round(centres[i]))
        cols_ = [col for col in range(x0 + 3, x1 - 2) if abs(col - c) > 6]
        edge0 = float(np.median([crossing(col) for col in cols_]))
        busy = set()
        for b in dots:
            bx, by, bww, bh = b["box"]
            if by - 3 <= edge0 <= by + bh + 3:
                busy |= set(range(bx - 2, bx + bww + 3))
        clear = [col for col in cols_ if col not in busy]
        edge = float(np.median([crossing(col) for col in clear])) if clear else edge0
        mn = val(edge + half, c)
        bar = {"mean": [mn["value"], mn["lo"], mn["hi"]], "x": day}
        # error cap: up the centre column from the bar top through non-white; cap rows have dark c±3
        dot_rows = set()
        for b in dots:
            bx, by, bww, bh = b["box"]
            if bx - 1 <= c <= bx + bww:
                dot_rows |= set(range(by - 1, by + bh + 1))
        r = int(edge) - 1
        caps = []
        while r > 0 and g[r, c] < 200:
            if g[r, c - 3] < 120 and g[r, c + 3] < 120 and r not in dot_rows:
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

        # dots of a bar that sits on the baseline all lie at ~0 and can cover one another exactly
        on_baseline = base - (edge + half) < D / 2
        countable = all(b in single for b in dots) and not on_baseline
        pts = []
        if countable:
            for b in dots:
                bx, by, bww, bh = b["box"]
                cy, extra = b["y"], 0.0
                if bh < D - 0.5:  # cut by a black line: locate from the uncut edge
                    above = np.mean(g[by - 1, bx: bx + bww] < 40)
                    below = np.mean(g[by + bh, bx: bx + bww] < 40)
                    cy = (by + bh - 1) - (D - 1) / 2 if above >= below else by + (D - 1) / 2
                    extra = 1.0
                p = val(cy, b["x"], extra)
                p["x"] = day
                pts.append(p)
        groups[label] = {"points": pts, "countable": countable, "bar": bar}
    return groups


def read(fig):
    img, s = fig.render(DPI)
    groups = {}
    for gene, box, legend, tick_values in PANELS:
        groups.update(_panel(fig, img, s, gene, box, legend, tick_values))
    return {"groups": groups}
