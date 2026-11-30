"""Helpers for 2019_Chen Fig. 2B–F: raster scatter plots (one embedded ~600 dpi image) with a mean line and
SD caps drawn in each group's own colour over its markers.

Markers in every group touch each other or the same-coloured mean/SD lines, so no group's markers all stand
alone: each group returns its bar only (mean line and upper SD cap), countable False, no points.

Geometry found by profiling the panels at 600 dpi: the y axis and its ticks are ~8 px dark lines; the mean line
is ~216 px wide and 8 px thick; each SD cap is ~108 px wide and ~13 px thick; the whisker is ~13 px wide. A
mean (cap) is a band of rows filled with the group colour across the full mean (cap) width, centred on the
group's x tick.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import calibrate, colour_mask, dark_mask

DPI = 600
UNC_PX = 0.6 * DPI / 300  # 0.6 px at 300 dpi
COLOURS = {"Norm": (40, 80, 160), "Isch": (225, 25, 30), "Rep": (40, 175, 70)}
ORDER = ["Norm", "Isch", "Rep"]
MEAN_HALF, CAP_HALF = 105, 48  # half widths tested for full fill, a little inside the drawn lines (108, 54)
CAP_ROWS = (10, 17)  # rows a cap band may span (drawn 13; markers touching it may add a few)
MAX_ASYM_PX = 3.0
DIAG = []  # (group, mean band, upper cap band, asymmetry px) for the reader's own checks; not a result


def _runs(idx):
    out = []
    for i in idx:
        i = int(i)
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def axes(img, x_tick_rows=10):
    """Y-axis column run, x-axis row run, y tick row centres (bottom first) and x tick column centres.
    x_tick_rows: dark rows (of 12 below the axis) a column needs to count as part of an x tick."""
    dk = dark_mask(img, 110)
    cols, rows = dk.sum(0), dk.sum(1)
    ycol = _runs(np.where(cols > 0.8 * cols.max())[0])[0]
    xrow = _runs(np.where(rows > 0.8 * rows.max())[0])[-1]
    left = dk[:, ycol[0] - 14:ycol[0] - 2].sum(1)
    yt = [(a + b) / 2 for a, b in _runs(np.where(left >= 10)[0]) if b - a >= 5]
    below = dk[xrow[1] + 2:xrow[1] + 14, :].sum(0)
    xt = [(a + b) / 2 for a, b in _runs(np.where(below >= x_tick_rows)[0]) if b - a >= 5 and a > ycol[1]]
    return ycol, xrow, sorted(yt, reverse=True), xt


def _bands(mask, c, half, y0, y1):
    full = [y for y in range(y0, y1) if mask[y, c - half:c + half + 1].all()]
    return _runs(full)


def pair_labels(items, order=ORDER):
    """{group: [item/group, ...]} for items named <prefix>_<A>_<B> comparing groups A and B."""
    out = {g: [] for g in order}
    for it in items:
        a, b = it.split("_")[-2:]
        out[a].append(f"{it}/{a}")
        out[b].append(f"{it}/{b}")
    return out


def read_panel(fig, tick_values, labels, order=ORDER, colours=COLOURS, cap_rows=CAP_ROWS, mean_half=MEAN_HALF,
               cap_half=CAP_HALF, x_tick_rows=10):
    """tick_values: the printed y tick labels, bottom to top. labels: {group: [label, ...]} for figures.yaml.
    order: groups left to right on the x axis; colours: {group: RGB} of each group's markers and lines;
    cap_rows: (min, max) rows an SD cap band may span; mean_half, cap_half: half widths (px) a mean line or cap must
    fill (narrower where a panel's x axis is shorter, as the lines scale with it); x_tick_rows: see axes()."""
    CAP_ROWS = cap_rows
    img, scale = fig.render(DPI)
    ycol, xrow, yt, xt = axes(img, x_tick_rows)
    if len(yt) != len(tick_values) or len(xt) != 3:
        raise ValueError(f"found {len(yt)} y ticks and {len(xt)} x ticks")
    cal = calibrate(list(zip(yt, tick_values)))
    res = cal.residual

    def val(pos):
        v = cal.value(pos)
        lo, hi = cal.interval(pos, UNC_PX)
        return [v, min(lo, v) - res, max(hi, v) + res]

    out = {}
    for g, cx in zip(order, xt):
        m = colour_mask(img, colours[g], 60)
        c = int(round(cx))  # the whisker is centred on the group's x tick
        means = [b for b in _bands(m, c, mean_half, 0, xrow[0]) if CAP_ROWS[0] - 4 <= b[1] - b[0] + 1 <= CAP_ROWS[1]]
        if len(means) != 1:
            raise ValueError(f"{g}: {len(means)} mean-line bands")
        mt, mb = means[0]
        mean_px = (mt + mb) / 2
        bands = _bands(m, c, cap_half, 0, xrow[0])
        up = [b for b in bands if b[1] < mt and CAP_ROWS[0] <= b[1] - b[0] + 1 <= CAP_ROWS[1]]
        down = [b for b in bands if b[0] > mb and b[1] - b[0] + 1 >= CAP_ROWS[0]]
        if not up or not down:
            raise ValueError(f"{g}: SD caps not found above and below the mean")
        # the upper cap is the one whose top edge is mirrored about the mean by a lower band's bottom edge (SD bars
        # are symmetric; markers touching the lower cap from above may thicken its band but not move its bottom)
        asym, (ut, ub) = min((abs((mean_px - u[0]) - (d[1] - mean_px)), u) for u in up for d in down)
        if asym > MAX_ASYM_PX:
            raise ValueError(f"{g}: SD caps asymmetric by {asym} px")
        cap_px = (ut + ub) / 2
        DIAG.append((g, (mt, mb), (ut, ub), asym))
        bar = {"mean": val(mean_px), "error": val(cap_px)}
        for label in labels[g]:
            out[label] = {"points": [], "countable": False, "bar": bar}
    return {"groups": out}


# ---- Fig. 3B–E: the same plot style and line geometry as Fig. 2B–F (one embedded ~600 dpi image), groups Norm,
# Rep and PreC (magenta triangles) left to right. Every group's colour mask is one large connected piece (mean
# line, caps and whisker with the markers touching them) plus a few lone markers, so no group is countable.
F3_COLOURS = {"Norm": (40, 80, 160), "Rep": (20, 175, 70), "PreC": (235, 5, 125)}
F3_ORDER = ["Norm", "Rep", "PreC"]


def read_panel_f3(fig, tick_values, items):
    """Fig. 3 panel: bars only (mean line and upper SD cap) for each group of the named pair items."""
    return read_panel(fig, tick_values, pair_labels(items, F3_ORDER), F3_ORDER, F3_COLOURS)


# ---- Supplementary Fig. 3A–D (Supp_Fig3.pdf): one embedded ~150 dpi raster image, Norm (blue circles) and Rep
# (green squares) with a mean line and SD caps in each group's colour. Rendered at 600 dpi, one source pixel is
# ~4 px. Mean lines are ~460 px wide and ~2 source px thick; caps ~228 px wide and ~3 source px thick. Markers touch
# the mean line, caps or whisker in every group, so each group returns its bar only (countable False, no points).
# Each line's centre is the median, over the columns it spans (whisker excluded), of the colour-weighted row
# centroid of that column's band; columns whose band is thicker than the line's own (a marker on it) are left out.

S3_COLOURS = {"Norm": (65, 88, 165), "Rep": (55, 181, 85)}
S3_ORDER = ["Norm", "Rep"]
S3_MEAN_HALF, S3_CAP_HALF = 200, 100  # half widths tested for full fill, inside the drawn lines (~230, ~114)
S3_WHISKER_HALF = 24  # columns left out around the whisker
MIN_CLEAN_COLS = 16  # 4 source pixels of the line free of markers
EDGE_AGREE_PX = 1.0  # clean columns must agree on an edge within this
EDGE_TOL = 6  # rows between a clean edge and the full-fill band's edge (a marker extends a run by ~40)
EDGE_SPAN = 20  # rows summed from the line's middle row out past its edge
S3_DIAG = []  # (group, mean px, upper cap px, lower cap px, columns used, asymmetry px); not a result


def _coverage(img, rgb):
    """Per-pixel fraction of the way from white to the colour (1 = full colour)."""
    w = np.array((255.0, 255.0, 255.0))
    d = np.array(rgb, float) - w
    return np.clip(((img.astype(float) - w) @ d) / (d @ d), 0.0, 1.2)


def _s3_x_ticks(img, ycol, xrow):
    dk = dark_mask(img, 110)
    below = dk[xrow[1] + 4:xrow[1] + 10, :].all(0)
    return [(a + b) / 2 for a, b in _runs(np.where(below)[0]) if b - a >= 2 and a > ycol[1] + 20]


def _line_centre(cov, band, cols):
    """Median over columns of the coverage-weighted centroid of the band's rows; thicker bands (markers) left out."""
    t, b = band
    mid = (t + b) // 2
    tops, bottoms = [], []
    for c in cols:
        on = cov[:, c] > 0.5
        if not on[mid]:
            continue
        s = mid
        while s > 0 and on[s - 1]:
            s -= 1
        e = mid
        while e < len(on) - 1 and on[e + 1]:
            e += 1
        # an edge is the line's own when the run ends near the full-fill band and nothing else lies just beyond it
        # (a marker on the line extends the run by ~40 rows). The edge, in pixel-boundary coordinates, is mid minus
        # (plus) the colour coverage summed from mid out to EDGE_SPAN rows, so partly covered rows count by their share.
        cv = np.clip(cov[:, c], 0, 1)
        if abs(s - t) <= EDGE_TOL and s - EDGE_SPAN > 0 and cv[mid - EDGE_SPAN:s - 4].max(initial=0) < 0.1:
            tops.append(mid - float(cv[mid - EDGE_SPAN:mid].sum()))
        if abs(e - b) <= EDGE_TOL and cv[e + 5:mid + EDGE_SPAN + 1].max(initial=0) < 0.1:
            bottoms.append(mid + 1 + float(cv[mid + 1:mid + EDGE_SPAN + 1].sum()))
    # a marker's antialiased edge just beyond a line can only add colour outside it, moving a top edge up (smaller)
    # and a bottom edge down (larger); so the edge is the 75th (top) or 25th (bottom) percentile, and at least
    # MIN_CLEAN_COLS columns must agree with it within EDGE_AGREE_PX
    edge = {}
    for name, edges, q in (("top", tops, 75), ("bottom", bottoms, 25)):
        if not edges:
            raise ValueError(f"line at rows {band}: no column shows a clean {name} edge")
        edge[name] = float(np.percentile(edges, q))
        agree = sum(abs(x - edge[name]) <= EDGE_AGREE_PX for x in edges)
        if agree < MIN_CLEAN_COLS:
            raise ValueError(f"line at rows {band}: only {agree} of {len(cols)} columns agree on its {name} edge")
    # boundary coordinates to pixel-centre coordinates (as the tick centres): subtract half a row
    return (edge["top"] + edge["bottom"]) / 2 - 0.5, (len(tops), len(bottoms))


def read_panel_s3(fig, tick_values, labels):
    """tick_values: printed y tick labels, bottom to top. labels: {group: [label, ...]} for figures.yaml."""
    img, scale = fig.render(DPI)
    ycol, xrow, yt, _ = axes(img)
    xt = _s3_x_ticks(img, ycol, xrow)
    if len(yt) != len(tick_values) or len(xt) != 2:
        raise ValueError(f"found {len(yt)} y ticks and {len(xt)} x ticks")
    cal = calibrate(list(zip(yt, tick_values)))
    res = cal.residual

    def val(pos):
        v = cal.value(pos)
        lo, hi = cal.interval(pos, UNC_PX)
        return [v, min(lo, v) - res, max(hi, v) + res]

    out = {}
    for g, cx in zip(S3_ORDER, xt):
        m = colour_mask(img, S3_COLOURS[g], 60)
        cov = _coverage(img, S3_COLOURS[g])
        c = int(round(cx))
        means = _bands(m, c, S3_MEAN_HALF, 0, xrow[0])
        if len(means) != 1:
            raise ValueError(f"{g}: {len(means)} mean-line bands")
        mt, mb = means[0]
        caps = [bd for bd in _bands(m, c, S3_CAP_HALF, 0, xrow[0]) if bd != (mt, mb) and bd[1] - bd[0] >= 6]
        up = [bd for bd in caps if bd[1] < mt]
        down = [bd for bd in caps if bd[0] > mb]
        if len(up) != 1 or len(down) != 1:
            raise ValueError(f"{g}: {len(up)} upper and {len(down)} lower SD caps")
        mean_cols = [x for x in range(c - S3_MEAN_HALF, c + S3_MEAN_HALF + 1) if abs(x - c) > S3_WHISKER_HALF]
        cap_cols = [x for x in range(c - S3_CAP_HALF, c + S3_CAP_HALF + 1) if abs(x - c) > S3_WHISKER_HALF]
        mean_px, nm = _line_centre(cov, (mt, mb), mean_cols)
        up_px, nu = _line_centre(cov, up[0], cap_cols)
        lo_px, nl = _line_centre(cov, down[0], cap_cols)
        asym = abs((mean_px - up_px) - (lo_px - mean_px))
        if asym > MAX_ASYM_PX:
            raise ValueError(f"{g}: SD caps asymmetric by {asym:.1f} px")
        S3_DIAG.append((g, mean_px, up_px, lo_px, (nm, nu, nl), asym))
        bar = {"mean": val(mean_px), "error": val(up_px)}
        for label in labels[g]:
            out[label] = {"points": [], "countable": False, "bar": bar}
    return {"groups": out}


# ---- Fig. 4C–F: the same plot style and line geometry as Fig. 2B–F (one embedded ~600 dpi image on page 7), groups
# Norm (blue circles), Rep (pH 7.4) (green squares) and Rep (pH 6.4) (orange triangles) left to right. In every group
# markers touch each other or the group's own mean line, SD caps or whisker, so no group is countable.
# Lines are drawn thinner than in Fig. 2: at 600 dpi the mean line is 6–7 rows and each SD cap 9–10 rows.
F4_COLOURS = {"Norm": (40, 80, 160), "Rep74": (40, 175, 70), "Rep64": (245, 90, 35)}
F4_ORDER = ["Norm", "Rep74", "Rep64"]
F4_CAP_ROWS = (8, 14)


def read_panel_f4(fig, tick_values, items):
    """Fig. 4 panel: bars only (mean line and upper SD cap) for each group of the named pair items."""
    return read_panel(fig, tick_values, pair_labels(items, F4_ORDER), F4_ORDER, F4_COLOURS, F4_CAP_ROWS)


# ---- Fig. 5B–E: the same plot style as Fig. 4C–F (one embedded ~600 dpi image on page 8, thin lines), groups Norm
# (blue circles), Rep (green squares) and CsA (purple triangles, sampled (112, 40, 136)–(104, 40, 136)) left to right.
# In every group markers touch each other or the group's own mean line, SD caps or whisker, so no group is countable.
F5_COLOURS = {"Norm": (40, 80, 160), "Rep": (40, 175, 70), "CsA": (110, 42, 138)}
F5_ORDER = ["Norm", "Rep", "CsA"]


def read_panel_f6(fig, tick_values, items):
    """Fig. 6B–F panel (one embedded ~600 dpi image on page 9): groups Norm (blue circles), Rep (green squares;
    triangles in 6B) and NAC (grey triangles) left to right, line geometry as Fig. 2 (mean line 8–10 rows, SD caps
    13–15 rows at 600 dpi). In every group markers touch each other or the group's own mean line, SD caps or whisker
    (each group's colour mask is one large connected piece), so no group is countable: bars only. Grey NAC markers
    sit over the NAC x tick in 6B, so x ticks are found from 3 dark rows below the axis rather than 10."""
    return read_panel(fig, tick_values, pair_labels(items, F6_ORDER), F6_ORDER, F6_COLOURS, x_tick_rows=3)


F6_COLOURS = {"Norm": (58, 83, 165), "Rep": (47, 180, 74), "NAC": (129, 129, 129)}  # median sampled pixels
F6_ORDER = ["Norm", "Rep", "NAC"]


def read_panel_f5(fig, tick_values, items, mean_half=MEAN_HALF, cap_half=CAP_HALF):
    """Fig. 5 panel: bars only (mean line and upper SD cap) for each group of the named pair items. Fig. 5E's x axis
    is ~5% shorter than 5B–D's (x ticks 316 px apart at 600 dpi, not 334), so its lines are narrower (the mean line
    fills only ~±102 px): it passes smaller half widths."""
    return read_panel(fig, tick_values, pair_labels(items, F5_ORDER), F5_ORDER, F5_COLOURS, F4_CAP_ROWS,
                      mean_half, cap_half)
