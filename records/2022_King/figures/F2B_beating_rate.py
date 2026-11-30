"""2022_King Fig. 2B (Spontaneous Beating Rate, BPM), main.pdf page 6: one panel of the 300 dpi raster Fig. 2.

Prism scatter-dot plot, one marker per dish, black mean line with SEM bar and caps per group, three groups
left to right: CM (filled red dots), CM-EC-FB (Direct) (filled teal dots), CM-EC-FB (Indirect) (hollow light
cyan rings). Tick values are the printed y labels (raster), top to bottom; their rows are found in the raster.

Groups are split by column, halfway between the x-axis tick marks under each group. Direct and Indirect share
a hue, so the column, not the colour, assigns a marker to its group. Hollow rings are closed and filled before
blobs are taken. Black line ink lying between marker pixels is bridged (a marker cut by the mean line or SEM
bar is one marker). A group's markers are countable only when each blob is one whole or partly hidden marker
(_util.read_points_panel rules); otherwise the group gives its mean line and SEM upper cap only
(02-audit, Reading figures: raster counts only when every marker stands alone).
"""
import numpy as np
from scipy import ndimage

from _util import LINE_PX, UNC_PX, _touches, axes, bridge_both, major_ticks, masks, mean_line
from livinglit.figures.source import blobs, calibrate

TICKS = [200, 150, 100, 50, 0]
ORDER = ("CM", "direct", "indirect")
HOLLOW = {"indirect"}
LABELS = {
    "BR_direct_vs_CM/direct": "direct",
    "BR_direct_vs_CM/CM": "CM",
    "BR_indirect_vs_direct/indirect": "indirect",
    "BR_indirect_vs_direct/direct": "direct",
}


def x_ticks(grey, ax, xr):
    """Columns of the x-axis tick marks (short vertical runs just below the axis line), left to right."""
    band = grey[xr + 3: xr + 9, ax + 5:]
    colsum = band.sum(0) >= 4
    lab, n = ndimage.label(colsum)
    return [ax + 5 + float(np.mean(np.nonzero(lab == i)[0])) for i in range(1, n + 1)]


CAP_HALF = 8        # px either side of the group centre tested for the cap (the caps are ~40 px wide)
CAP_COVER = 0.6     # share of that window in black line ink for a row to be cap (dots over it leave gaps)
CAP_REACH = 80      # px above the mean line searched


def upper_cap(lines, xc, ymean):
    """Row of the SEM upper cap: the first run of rows above the mean line whose centred window is mostly
    black line ink. The vertical SEM bar is too thin and faint to follow in the line mask. None if no cap."""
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


def read(fig):
    img, s = fig.render(300)
    grey, lines, _ = masks(img)
    ax, xr = axes(grey)
    ticks = major_ticks(grey, ax, 0, xr + 3)
    if len(ticks) != len(TICKS):
        raise ValueError(f"found {len(ticks)} major ticks, labels give {len(TICKS)}: {ticks}")
    cal = calibrate([(t[0], v) for t, v in zip(ticks, TICKS)])
    res = cal.residual
    xt = x_ticks(grey, ax, xr)
    if len(xt) != len(ORDER):
        raise ValueError(f"found {len(xt)} x ticks, expected {len(ORDER)}: {xt}")
    edges = [ax + 3] + [(a + b) / 2 for a, b in zip(xt, xt[1:])] + [img.shape[1]]
    spacing = float(np.min(np.diff(xt)))
    plot = np.zeros(grey.shape, bool)
    plot[:xr - 1, ax + 3:] = True
    a = img.astype(int)
    colour = (a.max(2) - a.min(2) > 25) & plot
    lp = lines & plot
    out = {}
    for g, cx, lo_e, hi_e in zip(ORDER, xt, edges, edges[1:]):
        col = np.zeros_like(colour)
        col[:, int(lo_e): int(hi_e)] = colour[:, int(lo_e): int(hi_e)]
        m = bridge_both(col, lp)
        if g in HOLLOW:
            m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=1))
        bl = blobs(m, min_area=3)
        # reference marker: the most common blob size (ties: the smaller), and the median area of blobs that size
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
        alone = "bad" not in kinds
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
    return {"groups": {lab: out[g] for lab, g in LABELS.items()}}
