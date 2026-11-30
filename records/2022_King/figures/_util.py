"""Helpers for 2022_King Fig. 1E–K: Prism scatter-dot panels in a 300 dpi raster (page 4 of main.pdf).

Each panel: a y axis with major and minor ticks (labels are raster, so their printed values are given by
the panel script, top to bottom), four colour-coded groups of dots (CM red, CM EC yellow, CM FB green,
CM EC FB teal), and a black mean line with SEM caps per group (the caps are not read; see mean_line).

Points are returned only for a group whose every dot stands alone (one dot per connected blob, after the
black mean/SEM lines drawn over dots are bridged); otherwise the group is not countable and only its mean
line is returned (02-audit, Reading figures).
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate

UNC_PX = 0.6        # raster position uncertainty at 300 dpi (02-audit)
LINE_PX = 1.0       # added for the black mean line: its drawn thickness at 300 dpi

# hue ranges (OpenCV H, 0–179) of the four group colours in this figure
HUES = {"CM": [(0, 8), (170, 179)], "CM_EC": [(14, 30)], "CM_FB": [(50, 85)], "CM_EC_FB": [(86, 100)]}


def _hue(img):
    import cv2
    return cv2.cvtColor(img, cv2.COLOR_RGB2HSV)[:, :, 0].astype(int)


def masks(img):
    a = img.astype(int)
    sat = a.max(2) - a.min(2)
    grey = (sat < 40) & (a.mean(2) < 120)          # axis and tick ink
    lines = (sat < 60) & (a.mean(2) < 140)         # mean/SEM line ink, also where drawn over a dot
    col = sat > 60
    h = _hue(img)
    out = {}
    for g, ranges in HUES.items():
        m = np.zeros(col.shape, bool)
        for lo, hi in ranges:
            m |= (h >= lo) & (h <= hi)
        out[g] = col & m
    return grey, lines, out


def axes(grey):
    H, W = grey.shape
    ax = int(np.argmax(grey[:, : int(W * 0.4)].sum(0)))
    lower = grey[H // 2:, ax + 5:].sum(1)
    xr = H // 2 + int(np.argmax(lower))
    return ax, xr


def major_ticks(grey, ax, top, bottom):
    """Rows of major ticks left of the y axis: (row centre, length in px), top to bottom."""
    runs = []
    for y in range(top, bottom + 1):
        n = 0
        x = ax - 1
        while x >= 0 and grey[y, x] and n < 20:
            n += 1
            x -= 1
        runs.append((y, n))
    ticks, cur = [], []
    for y, n in runs:
        if n >= 2:
            cur.append((y, n))
        elif cur:
            ticks.append(cur)
            cur = []
    if cur:
        ticks.append(cur)
    ticks = [(float(np.mean([y for y, _ in t])), max(n for _, n in t)) for t in ticks]
    longest = max(n for _, n in ticks)
    return [t for t in ticks if t[1] >= 0.75 * longest]


def bridge(colour, lines):
    """Colour mask with black line pixels filled where colour lies within 3 px above and below."""
    m = colour.copy()
    up = np.zeros_like(m)
    dn = np.zeros_like(m)
    for k in range(1, 4):
        up[k:] |= colour[:-k]
        dn[:-k] |= colour[k:]
    m |= lines & up & dn
    return m


def _run(mask, y, x):
    """Left and right ends of the run of mask pixels in row y through column x (None if x is off)."""
    row = mask[y]
    if not row[x]:
        return None
    l = x
    while l > 0 and row[l - 1]:
        l -= 1
    r = x
    while r < len(row) - 1 and row[r + 1]:
        r += 1
    return l, r


def mean_line(lines, cx, ax, xr, ytop, ybot, max_w):
    """Mean line row (px) for a group centred near cx.

    lines: mask of black line ink (including black antialiased over dots). The mean line is the widest run
    through cx, centred on cx, no wider than max_w, within the group's dots (rows ytop..ybot); significance
    brackets lie above the dots.

    The SEM caps are not read: they sit 2-5 px from the mean line among dots of the same colour, and a
    trial found them in some groups only, and asymmetric (2022_King ambiguity log)."""
    best = None
    x0 = int(round(cx))
    for y in range(max(0, int(ytop)), min(xr - 2, int(ybot) + 1)):
        lr = _run(lines, y, x0)
        if lr is None:
            continue
        l, r = lr
        w = r - l + 1
        if w <= max_w and abs((l + r) / 2 - cx) < 12 and (best is None or w > best[1] + 2):
            best = (y, w, l, r)
    if best is None:
        return None
    y0, w, l, r = best
    rows = [y for y in range(max(0, y0 - 3), min(xr, y0 + 4)) if lines[y, l: r + 1].mean() > 0.8]
    ymean = float(np.mean(rows))
    return ymean, w


def read_panel(fig, tick_values, order=("CM", "CM_EC", "CM_FB", "CM_EC_FB")):
    """Read one panel. tick_values: the printed major tick labels, top to bottom."""
    img, s = fig.render(300)
    grey, lines, cols = masks(img)
    ax, xr = axes(grey)
    ticks = major_ticks(grey, ax, 0, xr + 3)
    if len(ticks) != len(tick_values):
        raise ValueError(f"found {len(ticks)} major ticks, labels give {len(tick_values)}: {ticks}")
    cal = calibrate([(t[0], v) for t, v in zip(ticks, tick_values)])
    res = cal.residual
    plot = np.zeros(grey.shape, bool)
    plot[:xr - 1, ax + 3:] = True
    out, diag = {}, {}
    # reference dot size: median bbox of compact blobs over the whole panel
    allb = []
    bl_by = {}
    for g in order:
        m = bridge(cols[g] & plot, lines & plot)
        bl = blobs(m, min_area=6)
        bl_by[g] = bl
        allb += bl
    sizes = sorted(max(b["box"][2], b["box"][3]) for b in allb)
    d = float(np.median(sizes[: max(3, len(sizes) // 3)]))
    ref_area = float(np.median([b["area"] for b in allb if max(b["box"][2], b["box"][3]) <= d + 1]))
    cxs = {g: float(np.average([b["x"] for b in bl_by[g]], weights=[b["area"] for b in bl_by[g]])) for g in order}
    spacing = float(np.min(np.diff(sorted(cxs.values()))))
    for g in order:
        bl = bl_by[g]
        cx = cxs[g]
        # every blob one whole dot: not two touching (area, size) and not a piece cut off by a line (area)
        alone = all(0.5 * ref_area <= b["area"] <= 1.5 * ref_area and max(b["box"][2], b["box"][3]) <= d + 2 for b in bl)
        ytop = min(b["box"][1] for b in bl)
        ybot = max(b["box"][1] + b["box"][3] for b in bl)
        mc = mean_line(lines, cx, ax, xr, ytop, ybot, 0.8 * spacing)
        grp = {"points": [], "countable": bool(alone)}
        if mc is not None:
            ymean, _ = mc
            mlo, mhi = cal.interval(ymean, UNC_PX + LINE_PX)
            mv = cal.value(ymean)
            grp["bar"] = {"mean": [mv, min(mlo, mv) - res, max(mhi, mv) + res]}
        if alone:
            for b in sorted(bl, key=lambda b: (b["y"], b["x"])):
                v = cal.value(b["y"])
                lo, hi = cal.interval(b["y"], UNC_PX)
                grp["points"].append({"value": v, "lo": min(lo, v) - res, "hi": max(hi, v) + res,
                                      "at": list(fig.to_page(b["x"], b["y"], s))})
        out[g] = grp
        diag[g] = {"blobs": len(bl), "max_area": max(b["area"] for b in bl), "ref_area": ref_area, "dot_px": d,
                   "alone": alone}
    return out, diag, cal


def fan_out(per_group, labels):
    """labels: {figures.yaml label: group id}; the same reading serves every item that compares that group."""
    return {"groups": {lab: per_group[g] for lab, g in labels.items()}}


# --- Fig. 1M–O (unit F1lo): points where every dot of a group stands alone -------------------------------

def bridge_both(colour, lines, reach=3):
    """Colour mask with black line pixels filled where colour lies within `reach` px on both sides, either
    above and below (a dot cut by a horizontal mean line or cap) or left and right (a dot cut by the
    vertical SEM bar)."""
    def sides(axis):
        a = np.zeros_like(colour)
        b = np.zeros_like(colour)
        for k in range(1, reach + 1):
            if axis == 0:
                a[k:] |= colour[:-k]
                b[:-k] |= colour[k:]
            else:
                a[:, k:] |= colour[:, :-k]
                b[:, :-k] |= colour[:, k:]
        return a & b
    return colour | (lines & (sides(0) | sides(1)))


def _touches(box, other):
    """True when `other` (line ink) has any pixel within 1 px of the blob's bounding box."""
    x, y, w, h = box
    H, W = other.shape
    return bool(other[max(0, y - 1): min(H, y + h + 1), max(0, x - 1): min(W, x + w + 1)].any())


def read_points_panel(fig, tick_values, order=("CM", "CM_EC", "CM_FB", "CM_EC_FB")):
    """Read one Fig. 1M–O panel: per group the mean line and, when every dot stands alone, its points.

    A merged blob (after bridging black line ink both ways) is
      - one whole dot: area 0.6–1.4 x the reference dot and no side longer than the dot + 2 px;
      - one dot partly hidden by line ink: area 0.3–0.6 x reference, or 0.6–0.85 x reference touching line
        ink; its centre is uncertain by half a dot diameter, which is added to its interval;
      - otherwise (two or more touching dots, or a sliver under 0.3 x reference that could be a dot almost
        wholly hidden or colour fringe) the group is not countable and gives its mean line only.
    Dots wholly hidden under the mean line or caps cannot be seen; counts are of visible dots.
    """
    img, s = fig.render(300)
    grey, lines, cols = masks(img)
    ax, xr = axes(grey)
    ticks = major_ticks(grey, ax, 0, xr + 3)
    if len(ticks) != len(tick_values):
        raise ValueError(f"found {len(ticks)} major ticks, labels give {len(tick_values)}: {ticks}")
    cal = calibrate([(t[0], v) for t, v in zip(ticks, tick_values)])
    res = cal.residual
    plot = np.zeros(grey.shape, bool)
    plot[:xr - 1, ax + 3:] = True
    lp = lines & plot
    bl_by, allb = {}, []
    for g in order:
        bl = blobs(bridge_both(cols[g] & plot, lp), min_area=3)
        bl_by[g] = bl
        allb += bl
    cxs = {g: float(np.average([b["x"] for b in bl_by[g]], weights=[b["area"] for b in bl_by[g]])) for g in order}
    spacing = float(np.min(np.diff(sorted(cxs.values()))))
    out, diag = {}, {}
    for g in order:
        bl = bl_by[g]
        # reference dot per group: the colours' masks differ in size (antialiased edges of dark vs light dots)
        sizes = sorted(max(b["box"][2], b["box"][3]) for b in bl)
        d = float(np.median(sizes))
        ref_area = float(np.median([b["area"] for b in bl if max(b["box"][2], b["box"][3]) == d]))
        kinds = []
        for b in bl:
            r = b["area"] / ref_area
            big = max(b["box"][2], b["box"][3]) > d + 2
            if 0.6 <= r <= 1.4 and not big:
                kinds.append("partial" if r < 0.85 and _touches(b["box"], lp) else "whole")
            elif 0.3 <= r < 0.6 and not big:
                kinds.append("partial")
            else:
                kinds.append("bad")
        alone = "bad" not in kinds
        ytop = min(b["box"][1] for b in bl)
        ybot = max(b["box"][1] + b["box"][3] for b in bl)
        mc = mean_line(lines, cxs[g], ax, xr, ytop, ybot, 0.8 * spacing)
        grp = {"points": [], "countable": bool(alone)}
        if mc is not None:
            ymean, _ = mc
            mlo, mhi = cal.interval(ymean, UNC_PX + LINE_PX)
            mv = cal.value(ymean)
            grp["bar"] = {"mean": [mv, min(mlo, mv) - res, max(mhi, mv) + res]}
        if alone:
            for b, k in sorted(zip(bl, kinds), key=lambda t: (t[0]["y"], t[0]["x"])):
                unc = UNC_PX + (d / 2 if k == "partial" else 0.0)
                v = cal.value(b["y"])
                lo, hi = cal.interval(b["y"], unc)
                grp["points"].append({"value": v, "lo": min(lo, v) - res, "hi": max(hi, v) + res,
                                      "at": list(fig.to_page(b["x"], b["y"], s))})
        out[g] = grp
        diag[g] = {"blobs": len(bl), "kinds": kinds, "areas": [b["area"] for b in bl], "ref_area": ref_area,
                   "dot_px": d, "alone": alone}
    return out, diag, cal


# --- Fig. 2C–E (unit F2ce): three groups split by column, the Fig. 2B rules -------------------------------

def x_ticks(grey, ax, xr):
    """Columns of the x-axis tick marks (short vertical runs just below the axis line), left to right."""
    from scipy import ndimage
    band = grey[xr + 3: xr + 9, ax + 5:]
    colsum = band.sum(0) >= 4
    lab, n = ndimage.label(colsum)
    return [ax + 5 + float(np.mean(np.nonzero(lab == i)[0])) for i in range(1, n + 1)]


CAP_HALF = 8        # px either side of the group centre tested for the cap (the caps are ~40 px wide)
CAP_COVER = 0.6     # share of that window in black line ink for a row to be cap (dots over it leave gaps)
CAP_REACH = 80      # px above the mean line searched


def upper_cap(lines, xc, ymean):
    """Row of the SEM upper cap: the first run of rows above the mean line whose centred window is mostly
    black line ink. None if no cap is found."""
    x0 = int(round(xc))
    y = int(round(ymean)) - 3
    stop = max(0, int(ymean) - CAP_REACH)
    while y > stop:
        if lines[y, x0 - CAP_HALF: x0 + CAP_HALF + 1].mean() >= CAP_COVER:
            rows = [y]
            while lines[rows[-1] - 1, x0 - CAP_HALF: x0 + CAP_HALF + 1].mean() >= CAP_COVER:
                rows.append(rows[-1] - 1)
            return float(np.mean(rows))
        y -= 1
    return None


def read_columns(fig, tick_values, order=("CM", "direct", "indirect"), hollow=("indirect",), floor=None,
                 max_dot=None):
    """Read one Fig. 2 panel with the Fig. 2B rules: groups split by column halfway between the x-axis ticks
    (Direct and Indirect share a hue); hollow rings closed and filled; black line ink between marker pixels
    bridged; a group gives points only when every blob is one whole or partly hidden marker (read_points_panel
    rules), and always its mean line and SEM upper cap. Returns ({group: reading}, diag).

    floor (axis units, optional): colour below this value is ignored (Fig. 3H–J print coloured group-name
    text inside the axes, below every marker).
    max_dot (px, optional): the largest side one marker can have; a group whose reference blob (the most
    common blob size) is larger is a cluster of touching markers, so it is not countable (Fig. 3H–J, where
    some groups are one or two clusters and no blob is a lone marker)."""
    from scipy import ndimage
    img, s = fig.render(300)
    grey, lines, _ = masks(img)
    ax, xr = axes(grey)
    ticks = major_ticks(grey, ax, 0, xr + 3)
    if len(ticks) != len(tick_values):
        raise ValueError(f"found {len(ticks)} major ticks, labels give {len(tick_values)}: {ticks}")
    cal = calibrate([(t[0], v) for t, v in zip(ticks, tick_values)])
    res = cal.residual
    xt = x_ticks(grey, ax, xr)
    if len(xt) != len(order):
        raise ValueError(f"found {len(xt)} x ticks, expected {len(order)}: {xt}")
    edges = [ax + 3] + [(a + b) / 2 for a, b in zip(xt, xt[1:])] + [img.shape[1]]
    spacing = float(np.min(np.diff(xt)))
    plot = np.zeros(grey.shape, bool)
    plot[:xr - 1, ax + 3:] = True
    if floor is not None:
        yf = (floor - cal.intercept) / cal.slope
        plot[int(np.floor(yf)):, :] = False
    a = img.astype(int)
    colour = (a.max(2) - a.min(2) > 25) & plot
    lp = lines & plot
    out, diag = {}, {}
    for g, cx, lo_e, hi_e in zip(order, xt, edges, edges[1:]):
        col = np.zeros_like(colour)
        col[:, int(lo_e): int(hi_e)] = colour[:, int(lo_e): int(hi_e)]
        m = bridge_both(col, lp)
        if g in hollow:
            m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=1))
        bl = blobs(m, min_area=3)
        sizes = [max(b["box"][2], b["box"][3]) for b in bl]
        d = float(min(set(sizes), key=lambda z: (-sizes.count(z), z)))
        ref_area = float(np.median([b["area"] for b, z in zip(bl, sizes) if z == d]))
        kinds = []
        for b in bl:
            r = b["area"] / ref_area
            big = max(b["box"][2], b["box"][3]) > d + 2
            if 0.6 <= r <= 1.4 and not big:
                kinds.append("partial" if r < 0.85 and _touches(b["box"], lp) else "whole")
            elif 0.3 <= r < 0.6 and not big:
                kinds.append("partial")
            else:
                kinds.append("bad")
        alone = "bad" not in kinds and (max_dot is None or d <= max_dot)
        ytop = min(b["box"][1] for b in bl)
        ybot = max(b["box"][1] + b["box"][3] for b in bl)
        grp = {"points": [], "countable": bool(alone)}
        mc = mean_line(lines, cx, ax, xr, ytop, ybot, 0.8 * spacing)
        if mc is not None:
            ymean, _ = mc
            mlo, mhi = cal.interval(ymean, UNC_PX + LINE_PX)
            mv = cal.value(ymean)
            grp["bar"] = {"mean": [mv, min(mlo, mv) - res, max(mhi, mv) + res]}
            yc = upper_cap(lines, cx, ymean)
            if yc is not None:
                elo, ehi = cal.interval(yc, UNC_PX + LINE_PX)
                ev = cal.value(yc)
                grp["bar"]["error"] = [ev, min(elo, ev) - res, max(ehi, ev) + res]
        if alone:
            for b, k in sorted(zip(bl, kinds), key=lambda t: (t[0]["y"], t[0]["x"])):
                unc = UNC_PX + (d / 2 if k == "partial" else 0.0)
                v = cal.value(b["y"])
                lo, hi = cal.interval(b["y"], unc)
                grp["points"].append({"value": v, "lo": min(lo, v) - res, "hi": max(hi, v) + res,
                                      "at": list(fig.to_page(b["x"], b["y"], s))})
        out[g] = grp
        diag[g] = {"blobs": len(bl), "kinds": kinds, "areas": [b["area"] for b in bl], "ref_area": ref_area,
                   "dot_px": d, "alone": alone, "cal_residual": res}
    return out, diag
