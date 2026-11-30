"""Fig. 3G (zbc17659.pdf p. 5): qRT-PCR, Norm. mRNA expression of PPARGC1A at days 0, 4, 8, 10, 12 and 15 of
differentiation in WT, PRKAB1-/- and PRKAB2-/- cells.

Same embedded raster image (300 dpi) and drawing style as Fig. 3F; this reader follows figures/F3F.py with one
y axis and six days. Bars are black (WT), mid grey (PRKAB1-/-) and light grey (PRKAB2-/-) with black outlines,
three per day; individual values are grey dots (grey level ~50-100) drawn over bars, error bars and white. Asterisks
are black and are not picked up as dots.

Labels: every group is returned as ppargc1a/<line>/d<day> (item F3G_ppargc1a). WT and PRKAB2-/- from day 8 on are
returned a second time as ko2_vs_wt/<line>/d<day> (item F3G_ko2_vs_wt, whose context is "day 8 onward").

Calibration: the y tick marks (raster) are short dark horizontal runs just left of the axis line; their values are
the printed tick labels (raster text, top to bottom).

Bars: the WT bar of each day is a black run just above the baseline; the PRKAB1-/- and PRKAB2-/- bars are found from
their black side outlines in the same row (or one bar pitch further right). Mean = centre of the bar's top outline
(median over columns clear of dots and error bar); error = centre of the error-bar cap above it.

Dots: pixels of the dot grey (40-110, opened 3x3) give one blob per dot; each is assigned to the nearest bar centre.
A dot cut by a black line (outline, error bar, baseline) is located from its uncut edge and one dot diameter, with
1 px more uncertainty. A group with any blob larger than one dot (dots touching each other) is not countable and
returns its bar only.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
GENE = "ppargc1a"
TICKS = [0.004, 0.003, 0.002, 0.001, 0.000]   # printed y tick labels, top to bottom
DAYS = [0, 4, 8, 10, 12, 15]                   # x-axis labels, left to right
LINES = ["wt", "ko1", "ko2"]                   # legend: WT, PRKAB1-/-, PRKAB2-/- (bar order within each day)
COMPARE = {"lines": ["wt", "ko2"], "from_day": 8}  # item F3G_ko2_vs_wt: "from day 8 onward"
ONE_DOT_MAX_AREA = 70                          # a single dot is ~40-60 px at 300 dpi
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


def _axis(g):
    """Column of the y-axis line: the leftmost run of tall dark columns."""
    cols = (g < 80).sum(axis=0)
    cand = [i for i, c in enumerate(cols) if c > 0.6 * g.shape[0]]
    if not cand:
        raise ValueError("no y axis found")
    return cand[0]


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


def read(fig):
    img, s = fig.render(DPI)
    g = img[:, :, 0].astype(int)
    h, w = g.shape
    unc_px = 0.6
    ax = _axis(g)

    m = ((g >= 40) & (g <= 110)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    all_dots = blobs(m, min_area=20)
    single = [b for b in all_dots if b["area"] <= ONE_DOT_MAX_AREA and max(b["box"][2:]) <= ONE_DOT_MAX_BOX]
    full = [b for b in single if min(b["box"][2:]) >= 7]
    D = float(np.median([b["box"][3] for b in full]))  # dot diameter (px)

    ticks, line_width = _ticks(g, ax, len(TICKS))
    cal = calibrate([(fig.to_page(0, t, s)[1], v) for t, v in zip(ticks, TICKS)])
    base = int(round(ticks[-1]))
    half = line_width / 2
    x_end = w

    def val(py, px, extra_px=0.0):
        x, y = fig.to_page(px, py, s)
        p = point(cal, y, (unc_px + extra_px) / s, (x, y))
        p["lo"], p["hi"] = p["lo"] - cal.residual, p["hi"] + cal.residual
        return p

    # WT bars: black runs a few px above the baseline
    row = (g[base - 5, ax + 3: x_end] < 60) | (m[base - 5, ax + 3: x_end] > 0)  # a dot on a bar must not split it
    blk = g[base - 5, ax + 3: x_end] < 60
    wt = [(a + ax + 3, b + ax + 3) for a, b in _runs(row) if b - a > 20 and blk[a: b + 1].mean() > 0.6]
    if any(b - a > 34 for a, b in wt):
        raise ValueError(f"a WT bar run is wider than one bar (a dot beside it): {wt}")
    if len(wt) != len(DAYS):
        raise ValueError(f"expected {len(DAYS)} WT bars, found {len(wt)}: {wt}")
    bw = int(np.median([b - a for a, b in wt]))
    # knock-out bars: thin black outline runs right of each WT bar (row base-5, not under a dot)
    spans_by_day, pitches = [], []
    for a, b in wt:
        outl = [(p, q) for p, q in _runs(g[base - 5, b + 2: b + 80] < 128) if q - p <= 4]
        outl = [(p + b + 2, q + b + 2) for p, q in outl if not m[base - 5, p + b + 2]]
        spans_by_day.append((a, b, outl))
        if len(outl) >= 4:
            pitches.append(outl[0][0] - a)
            pitches.append(outl[2][0] - outl[0][0])
    P = float(np.median(pitches))
    bars = []  # (line, x0, x1, day)
    for d, (a, b, outl) in zip(DAYS, spans_by_day):
        bars.append(("wt", a, b, d))
        for j, line in enumerate(LINES[1:], start=1):
            x0 = int(round(a + j * P))
            hit = [p for p, q in outl if abs(p - x0) <= 3]
            x0 = hit[0] if hit else x0
            bars.append((line, x0, x0 + bw, d))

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
        pos = (kk - 1) + (a_ - 128) / (a_ - b_) if a_ != b_ else float(kk)
        # a dot on the bar top: dot pixels right under the found edge (the scan ended on the dot, not the outline)
        through_dot = bool(m[max(int(pos) - 1, 0): min(int(pos) + int(D) + 2, base), col].any())
        return pos, through_dot

    def _points(dots, countable, day):
        pts = []
        if not countable:
            return pts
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
        return pts

    def _compare(groups, line, day):
        if line in COMPARE["lines"] and day >= COMPARE["from_day"]:
            src = groups[f"{GENE}/{line}/d{day}"]
            groups[f"ko2_vs_wt/{line}/d{day}"] = {"points": [dict(p) for p in src["points"]],
                                                  "countable": src["countable"], "bar": dict(src["bar"])}

    centres = [(x0 + x1) / 2 for _, x0, x1, _ in bars]
    mine = [b for b in all_dots if ax < b["x"] < x_end and b["y"] < base + 2]
    owner = {id(b): int(np.argmin([abs(b["x"] - c) for c in centres])) for b in mine}

    groups = {}
    for i, (line, x0, x1, day) in enumerate(bars):
        dots = [b for b in mine if owner[id(b)] == i]
        c = int(round(centres[i]))
        countable = all(b in single for b in dots)
        cols = [col for col in range(x0 + 3, x1 - 2) if abs(col - c) > 6]
        clean = [pos for pos, hit in map(crossing, cols) if not hit]
        bar = {"x": day}
        if len(clean) < 3:  # the bar top is covered by dots: no mean or error is read
            groups[f"{GENE}/{line}/d{day}"] = {"points": _points(dots, countable, day), "countable": countable,
                                               "bar": bar}
            _compare(groups, line, day)
            continue
        edge = float(np.median(clean))
        mn = val(edge + half, c)
        bar["mean"] = [mn["value"], mn["lo"], mn["hi"]]
        # error cap: up the centre column from the bar top through non-white; cap rows have dark c±3 and are not
        # inside a dot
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

        groups[f"{GENE}/{line}/d{day}"] = {"points": _points(dots, countable, day), "countable": countable,
                                           "bar": bar}
        _compare(groups, line, day)
    return {"groups": groups}
