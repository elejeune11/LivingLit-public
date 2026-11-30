"""Fig. 5B-I of 2018_Hu (journal_version.pdf p. 10): a 300 dpi greyscale raster with no text layer.

B-F are dot plots (one marker per cell, n=30-50 per group) with a mean line and error whiskers (SD/SEM not stated). The markers overlap
heavily, so no marker stands alone: per the brief only the mean line and the upper whisker cap are read
(countable: false, no points). G-I are bars with error bars (no points): bar top and upper cap are read.

Everything is found in the raster: the y axis line, its tick marks (values as printed beside them, listed below
because the labels are part of the image), the four category ticks under the x axis, then per category the
vertical whisker line, the mean line (wide band across it) and the upper cap (narrow band at its top); for bars,
the top outline of the bar (Prism draws the outline centred on the value) and the cap above it.
Positions are in pixels of the 300 dpi render of the crop; intervals are 0.6 px plus the calibration misfit.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
ORDER = ["GFAM_c", "GFAM_gska", "GFAM_ctm", "FAM_c"]  # left to right, as labelled under every panel

# panel: (kind, approximate y-axis line in page pt (x, top, bottom), tick values as printed bottom to top, items)
PANELS = {
    "B": ("dots", (274.3, 94.6, 180.7), [0, 5, 10, 15, 20, 25],
          {"F5B_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5B_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"],
           "F5B_GFAMctm_vs_FAM": ["GFAM_ctm", "FAM_c"]}),
    "C": ("dots", (405.0, 93.4, 179.5), [0.00, 0.05, 0.10, 0.15, 0.20, 0.25],
          {"F5C_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5C_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]}),
    "D": ("dots", (132.3, 235.2, 321.4), [0.00, 0.05, 0.10, 0.15],
          {"F5D_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5D_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"],
           "F5D_GFAMctm_vs_FAM": ["GFAM_ctm", "FAM_c"]}),
    "E": ("dots", (271.0, 235.7, 322.1), [0, 200, 400, 600, 800],
          {"F5E_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5E_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]}),
    "F": ("dots", (403.6, 235.2, 321.4), [0, 500, 1000, 1500, 2000],
          {"F5F_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5F_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"],
           "F5F_GFAMctm_vs_FAM": ["GFAM_ctm", "FAM_c"]}),
    "G": ("bars", (132.6, 384.0, 473.3), [0.0, 0.1, 0.2, 0.3, 0.4],
          {"F5G_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5G_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]}),
    "H": ("bars", (270.6, 388.1, 473.5), [0, 50, 100, 150, 200, 250],
          {"F5H_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5H_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]}),
    "I": ("bars", (405.5, 387.6, 472.1), [0, 20, 40, 60, 80],
          {"F5I_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "F5I_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]}),
}

MEAN_HALF = 28   # px: the mean line is 59 px wide (cx±29); a row is part of it when cx±28 is all dark
CAP_HALF = 12    # px: the whisker caps are ~30 px wide


def _runs(v):
    out, i, n = [], 0, len(v)
    while i < n:
        if v[i]:
            j = i
            while j < n and v[j]:
                j += 1
            out.append((i, j))
            i = j
        else:
            i += 1
    return out


def _centre(run):
    a, b = run
    return (a + b - 1) / 2.0


def _axis(d, fig, scale, spec):
    """The y axis line (columns), its tick marks (row centres) and the category tick centres (columns)."""
    xpt, top_pt, bot_pt = spec
    x0, y0 = fig.crop[0], fig.crop[1]
    ex = int(round((xpt - x0) * scale))
    top, bot = int(round((top_pt - y0) * scale)), int(round((bot_pt - y0) * scale))
    mid = (top + bot) // 2
    cols = [x for x in range(ex - 15, ex + 16) if d[top + 5:bot - 5, x].all()]
    if not cols:
        raise ValueError(f"no y axis line near x={xpt} pt")
    left, right = min(cols), max(cols)
    ticks = [(a + top - 10, b + top - 10) for a, b in _runs(d[top - 10:bot + 10, left - 6:left - 1].all(axis=1))]
    xaxis = ticks[-1]  # the 0 tick is the x axis line itself
    below = xaxis[1]
    cats = [(a + right + 1, b + right + 1) for a, b in _runs(d[below + 1:below + 6, right + 1:right + 380].all(axis=0))]
    return left, right, mid, ticks, xaxis, cats


def _band(rows):
    return [(a, b) for a, b in _runs(rows)]


def _dots(d, cx, top, base):
    c = int(round(cx))
    wide = d[top:base, c - MEAN_HALF:c + MEAN_HALF + 1].all(axis=1)
    # the mean line is 5 px thick; rows of touching black circles can span cx±28 for up to 3 rows
    # significance brackets cross the plot too: they run on past cx±34 on both sides, the mean line ends at cx±29
    means = [(p + top, q + top) for p, q in _runs(wide) if q - p >= 4
             and not (d[top + (p + q) // 2, c - 34] and d[top + (p + q) // 2, c + 34])]
    if len(means) != 1:
        raise ValueError(f"mean line at x={c}: {len(means)} candidate bands {means}")
    m0 = means[0][0]
    vert = d[:, c - 2:c + 3].sum(axis=1) >= 2  # the whisker line (2 px solid black), near the tick centre
    capr = d[top:m0, c - CAP_HALF:c + CAP_HALF + 1].all(axis=1)
    cands = [(p + top, q + top) for p, q in _runs(capr) if q - p >= 2]
    # the upper cap: the lowest... no, the topmost band whose whisker line runs down from it (6 black rows below)
    caps = [(p, q) for p, q in cands if vert[q:q + 6].all()]
    if not caps:
        raise ValueError(f"no upper cap at x={c}: candidates {cands}")
    return _centre(means[0]), _centre(caps[0]), {"mean": means[0], "cap": caps[0], "cap_candidates": cands}


def _bar_run(col):
    """The top outline of a bar in one column: the first dark run below the last significance bracket. For a grey
    bar it is the outline; for the black bar it runs down to the axis."""
    runs = _runs(col)
    if runs[-1][1] >= len(col) - 1 and runs[-1][1] - runs[-1][0] < 12:
        runs = runs[:-1]  # a grey bar's bottom outline resting on the axis
    return runs[-1]


def _bars(d, black, cx, top, base, border):
    c = int(round(cx))
    side = black[top:base, c + 20]  # inside the bar, clear of the whisker line
    first = _bar_run(side)
    bar_top = first[0] + top + (border - 1) / 2.0
    edge = first[0] + top
    vert = black[:, c - 2:c + 3].sum(axis=1) >= 2
    capr = black[top:edge - 1, c - CAP_HALF:c + CAP_HALF + 1].all(axis=1)
    cands = [(p + top, q + top) for p, q in _runs(capr) if q - p >= 2]
    # the upper cap: the topmost band from which the whisker line runs down to the bar (one anti-aliased row allowed)
    caps = [(p, q) for p, q in cands if vert[q + 1:edge - 1].all()]
    if not caps:
        raise ValueError(f"no upper cap at x={c}: candidates {cands}")
    return bar_top, _centre(caps[0]), {"bar_top_edge": edge, "cap": caps[0], "cap_candidates": cands}


def _cap_slack(band):
    """A cap is 2-4 rows thick in the black mask. A thicker band is a cap merged with touching black markers: the
    cap lies somewhere inside it, so the interval covers the band (centre ± (thickness - 3) / 2)."""
    t = band[1] - band[0]
    return max(0.0, (t - 3) / 2.0) if t > 4 else 0.0


def _value(cal, pos, slack=0.0):
    v = cal.value(pos)
    lo, hi = cal.interval(pos, RASTER_UNCERTAINTY_PX_300DPI + slack)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read(fig, debug=False):
    img, scale = fig.render(DPI)
    g = img.astype(int).mean(axis=2)
    d = g < 100
    black = g < 40  # bar outlines (the darkest bar fill is ~74)
    out, diag = {}, {}
    for panel, (kind, spec, tick_values, items) in PANELS.items():
        left, right, mid, ticks, xaxis, cats = _axis(d, fig, scale, spec)
        if len(ticks) != len(tick_values):
            raise ValueError(f"panel {panel}: {len(ticks)} tick marks for {len(tick_values)} labels")
        if len(cats) != len(ORDER):
            raise ValueError(f"panel {panel}: {len(cats)} category ticks")
        pos = sorted((_centre(t) for t in ticks), reverse=True)  # bottom (0) first
        cal = calibrate(list(zip(pos, tick_values)))
        top = int(round((spec[1] - fig.crop[1]) * scale)) - 5
        base = xaxis[0]
        border = None
        if kind == "bars":
            # outline thickness: dark rows at the top of a grey-filled bar (the black bar shows none)
            th = []
            for a, b in cats[1:]:
                cc = int(round(_centre((a, b))))
                r = _bar_run(black[top:base, cc + 20])
                th.append(r[1] - r[0])
            border = int(np.median(th))
        res = {}
        for grp, cat in zip(ORDER, cats):
            cx = _centre(cat)
            if kind == "dots":
                mpos, epos, info = _dots(black, cx, top, base)  # lines are black; grey markers (~75) drop out
            else:
                mpos, epos, info = _bars(d, black, cx, top, base, border)
            res[grp] = {"bar": {"mean": _value(cal, mpos), "error": _value(cal, epos, _cap_slack(info["cap"]))}}
            diag[(panel, grp)] = dict(cx=cx, **info, value=res[grp]["bar"]["mean"][0], upper=res[grp]["bar"]["error"][0])
        diag[(panel, "axis")] = dict(ticks=ticks, residual=cal.residual, border=border)
        for item, groups in items.items():
            for grp in groups:
                out[f"{item}/{grp}"] = {"points": [], "countable": False, "bar": res[grp]["bar"]}
    if debug:
        return {"groups": out}, diag
    return {"groups": out}
