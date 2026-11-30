"""Fig. 3F (zbc17659.pdf p. 5): qRT-PCR, Norm. mRNA expression of GATA4 (left) and NKX2.5 (right) at days 4, 8, 10,
12 and 15 of differentiation in WT, PRKAB1-/- and PRKAB2-/- cells.

The figure is one embedded raster image (300 dpi). Two sub-panels, each with its own y axis. Bars are black (WT),
mid grey (PRKAB1-/-) and light grey (PRKAB2-/-) with black outlines, three per day; individual values are grey dots
(grey level ~50-100) drawn over bars, error bars and white. Asterisks are black and are not picked up as dots.

Calibration: per sub-panel, the y tick marks (raster) are short dark horizontal runs just left of the axis line; their
values are the printed tick labels (raster text, top to bottom).

Bars: the WT bar of each day is a black run just above the baseline; the PRKAB1-/- and PRKAB2-/- bars are found from
their black side outlines in the same row (or, where a bar is too low to show them, one bar pitch further right).
Mean = centre of the bar's top outline (median over columns clear of dots and error bar); error = centre of the
error-bar cap above it.

Dots: pixels of the dot grey (40-110, opened 3x3) give one blob per dot; each is assigned to the nearest bar centre.
A dot cut by a black line (outline, error bar, baseline) is located from its uncut edge and one dot diameter, with
1 px more uncertainty. A group with any blob larger than one dot (dots touching each other) is not countable and
returns its bar only.
"""
import numpy as np
import cv2

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
PANELS = [  # (gene, printed tick labels top to bottom); left to right
    ("gata4", [0.08, 0.06, 0.04, 0.02, 0.00]),
    ("nkx25", [0.020, 0.015, 0.010, 0.005, 0.000]),
]
DAYS = [4, 8, 10, 12, 15]       # x-axis labels, left to right, both sub-panels
LINES = ["wt", "ko1", "ko2"]    # legend: WT, PRKAB1-/-, PRKAB2-/- (bar order within each day)
ONE_DOT_MAX_AREA = 70           # a single dot is ~40-60 px at 300 dpi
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


def _axes(g):
    """Columns of the two y-axis lines: the tallest dark columns, one per half... found left to right."""
    dark = g < 80
    cols = dark.sum(axis=0)
    h = g.shape[0]
    cand = [i for i, c in enumerate(cols) if c > 0.7 * h]
    groups = []
    for i in cand:
        if groups and i - groups[-1][-1] <= 1:
            groups[-1].append(i)
        else:
            groups.append([i])
    if len(groups) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {len(groups)}")
    return [grp[0] for grp in groups]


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
    axes = _axes(g)

    m = ((g >= 40) & (g <= 110)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    all_dots = blobs(m, min_area=20)
    single = [b for b in all_dots if b["area"] <= ONE_DOT_MAX_AREA and max(b["box"][2:]) <= ONE_DOT_MAX_BOX]
    full = [b for b in single if min(b["box"][2:]) >= 7]
    D = float(np.median([b["box"][3] for b in full]))  # dot diameter (px)

    groups = {}
    for k, (gene, tick_values) in enumerate(PANELS):
        ax = axes[k]
        x_end = axes[k + 1] - 40 if k + 1 < len(axes) else w
        ticks, line_width = _ticks(g, ax, len(tick_values))
        cal = calibrate([(fig.to_page(0, t, s)[1], v) for t, v in zip(ticks, tick_values)])
        base = int(round(ticks[-1]))
        half = line_width / 2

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
            raise ValueError(f"{gene}: a WT bar run is wider than one bar (a dot beside it): {wt}")
        if len(wt) != len(DAYS):
            raise ValueError(f"{gene}: expected {len(DAYS)} WT bars, found {len(wt)}")
        bw = int(np.median([b - a for a, b in wt]))
        # knock-out bars: thin black outline runs right of each WT bar (row base-5, not under a dot)
        spans_by_day, pitches = [], []
        for a, b in wt:
            outl = [(p, q) for p, q in _runs(g[base - 5, b + 2: b + 80] < 128) if q - p <= 4]
            outl = [(p + b + 2, q + b + 2) for p, q in outl if not m[base - 5, p + b + 2]]
            spans_by_day.append((a, b, outl))
            if len(outl) == 4:
                pitches.append(outl[0][0] - a)
                pitches.append(outl[2][0] - outl[0][0])
        P = float(np.median(pitches))
        bars = []  # (label, x0, x1)
        for d, (a, b, outl) in zip(DAYS, spans_by_day):
            bars.append((f"{gene}/wt/d{d}", a, b, d))
            for j, line in enumerate(LINES[1:], start=1):
                x0 = int(round(a + j * P))
                hit = [p for p, q in outl if abs(p - x0) <= 3]
                x0 = hit[0] if hit else x0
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
        mine = [b for b in all_dots if ax < b["x"] < x_end and b["y"] < base + 2]
        owner = {id(b): int(np.argmin([abs(b["x"] - c) for c in centres])) for b in mine}

        for i, (label, x0, x1, day) in enumerate(bars):
            dots = [b for b in mine if owner[id(b)] == i]
            c = int(round(centres[i]))
            cols = [col for col in range(x0 + 3, x1 - 2) if abs(col - c) > 6]
            edge0 = float(np.median([crossing(col) for col in cols]))
            busy = set()
            for b in dots:
                bx, by, bww, bh = b["box"]
                if by - 3 <= edge0 <= by + bh + 3:
                    busy |= set(range(bx - 2, bx + bww + 3))
            clear = [col for col in cols if col not in busy]
            edge = float(np.median([crossing(col) for col in clear])) if clear else edge0
            mn = val(edge + half, c)
            bar = {"mean": [mn["value"], mn["lo"], mn["hi"]], "x": day}
            # error cap: up the centre column from the bar top through non-white; cap rows have dark c±3 (caps are ~8 px wide),
            # and are not inside a dot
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

            countable = all(b in single for b in dots)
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
    return {"groups": groups}
