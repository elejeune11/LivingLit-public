"""2022_King Fig. 1S (Latency after high freq. pacing, seconds), main.pdf page 4: one panel of the 300 dpi raster Fig. 1.

Prism scatter-dot plot, one dot per datapoint, black mean line with SEM bar and caps per group (CM Only red, CM-EC
yellow, CM-FB green, CM-EC-FB teal). Unlike Fig. 1M-O, several dots sit at 0 s, centred on the x axis, so the colour
masks here reach a dot radius below the axis line (the helper read_points_panel stops above it and would drop them).

Per group: the mean line (_util.mean_line), the upper end of the SEM bar (top of the black vertical run through the
group centre above the mean line), and the points when every dot stands alone, classified as in
_util.read_points_panel (a dot partly hidden by line ink carries half a dot of extra uncertainty). CM-EC-FB has a run
of touching dots at 60 s and CM-FB two touching pairs, so they give the bar only. Tick values are the printed labels,
top to bottom.
"""
import numpy as np

from _util import LINE_PX, UNC_PX, _touches, axes, bridge_both, major_ticks, masks, mean_line
from livinglit.figures.source import blobs, calibrate

TICKS = [60, 40, 20, 0]
ORDER = ("CM", "CM_EC", "CM_FB", "CM_EC_FB")
LABELS = {
    "LAT_CMECFB_vs_CM/CM_EC_FB": "CM_EC_FB",
    "LAT_CMECFB_vs_CM/CM": "CM",
}


def _sem_top(lines, cx, ymean, dot):
    """Row of the upper end of the SEM bar: the topmost line-ink row of the vertical run up from the mean line
    through the group centre (one column either side tolerated)."""
    x0 = int(round(cx))
    y = int(round(ymean))
    top = None
    gap = 0
    while y > 0:
        y -= 1
        if lines[y, x0 - 1: x0 + 2].any():
            top, gap = y, 0
        else:
            gap += 1
            if gap > 1:
                break
    if top is None:
        return None
    # the cap is a horizontal line: take the centre of the wide rows at the top of the run
    rows = [r for r in range(top, top + 4) if lines[r, x0 - dot: x0 + dot + 1].mean() > 0.6]
    return float(np.mean(rows)) if rows else float(top)


def panel(fig):
    img, s = fig.render(300)
    grey, lines, cols = masks(img)
    ax, xr = axes(grey)
    ticks = major_ticks(grey, ax, 0, xr + 3)
    if len(ticks) != len(TICKS):
        raise ValueError(f"found {len(ticks)} major ticks, labels give {len(TICKS)}: {ticks}")
    cal = calibrate([(t[0], v) for t, v in zip(ticks, TICKS)])
    res = cal.residual
    plot = np.zeros(grey.shape, bool)
    plot[: xr + 6, ax + 3:] = True           # down to a dot radius below the x axis: dots at 0 s straddle it
    lp = lines & plot
    lp[xr - 2: xr + 3] |= grey[xr - 2: xr + 3] & plot[xr - 2: xr + 3]   # the axis line itself may cut a dot
    bl_by = {g: blobs(bridge_both(cols[g] & plot, lp), min_area=3) for g in ORDER}
    cxs = {g: float(np.average([b["x"] for b in bl_by[g]], weights=[b["area"] for b in bl_by[g]])) for g in ORDER}
    spacing = float(np.min(np.diff(sorted(cxs.values()))))
    out, diag = {}, {}
    for g in ORDER:
        bl = bl_by[g]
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
        grp = {"points": [], "countable": bool(alone)}
        mc = mean_line(lines, cxs[g], ax, xr, ytop, ybot, 0.8 * spacing)
        if mc is not None:
            ymean, _ = mc
            mv = cal.value(ymean)
            mlo, mhi = cal.interval(ymean, UNC_PX + LINE_PX)
            grp["bar"] = {"mean": [mv, min(mlo, mv) - res, max(mhi, mv) + res]}
            ye = _sem_top(lines, cxs[g], ymean, int(d))
            if ye is not None and ye < ymean - 1:
                ev = cal.value(ye)
                elo, ehi = cal.interval(ye, UNC_PX + LINE_PX)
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
                   "dot_px": d, "alone": alone}
    return out, diag, cal


def read(fig):
    per_group, _, _ = panel(fig)
    return {"groups": {lab: per_group[g] for lab, g in LABELS.items()}}
