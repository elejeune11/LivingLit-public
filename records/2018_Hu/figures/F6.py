"""Fig. 6E of 2018_Hu (journal_version.pdf p. 11): fractional shortening, a 300 dpi greyscale raster with no text layer.

The panel is printed with the letter "D" (a second D; the legend calls it E). It is a dot plot, one marker per cell,
with a black mean line and whiskers (SD/SEM not stated) for five columns: GFAM Control, GFAM+siRNA Control,
a third column also printed "GFAM+siRNA Control" (recorded as GFAM+siRNA HIF1α, see the record's suspected error),
GFAM+CTM and FAM Control. In every column markers touch one another, the whisker line or the mean line, so not every
marker stands alone: per the brief only the mean line and the upper whisker cap are read (countable: false, no points).
GFAM+CTM is compared by no F6E item and is not returned.

Panels A-D of Fig. 6 are bars with error bars only (no individual points) and are not read.

Everything is found in the raster: the y axis line, its tick marks (values as printed beside them, listed below because
the labels are part of the image), the five category ticks under the x axis, then per column the mean line (a band
spanning centre ± 28 px) and the upper cap (the topmost band spanning centre ± 12 px from which the whisker line runs
down to the mean line). Significance brackets lie above the plotting area and are excluded by starting below them.
Positions are in pixels of the 300 dpi render of the crop (the image's native resolution); intervals are 0.6 px plus
the calibration misfit, widened when a band is thicker than a lone line (a marker touching it).
"""
from __future__ import annotations

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
TICK_VALUES = [0, 5, 10, 15, 20]  # y-axis labels as printed, bottom to top
ORDER = ["GFAM_c", "GFAM_siC", "GFAM_siH", "GFAM_ctm", "FAM_c"]  # left to right
ITEMS = {"F6E_fs_FAMc_vs_GFAMc": ["FAM_c", "GFAM_c"],
         "F6E_fs_GFAMsiC_vs_FAMc": ["GFAM_siC", "FAM_c"],
         "F6E_fs_GFAMsiH_vs_FAMc": ["GFAM_siH", "FAM_c"]}

INK = 170        # grey level below which a pixel is ink (grey whiskers and markers are ~75-105, black lines ~0-35)
MEAN_HALF = 28   # px: mean lines span centre ± 29-30 px
CAP_HALF = 12    # px: caps span centre ± 14-15 px; a lone marker is at most ± 9 px wide
LINE_ROWS = 7    # px: a lone mean line or cap band, anti-aliased rows included, is at most 7 rows thick at INK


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


def _slack(run):
    """A band thicker than a lone line is a line merged with touching markers: the interval covers the excess."""
    t = run[1] - run[0]
    return max(0.0, (t - LINE_ROWS) / 2.0)


def _axis(d):
    """The y axis line (columns), its tick marks (row runs, the last is the x axis) and the category ticks (column runs)."""
    h, w = d.shape
    cols = [x for x in range(w // 3) if d[:, x].sum() > 0.75 * h]
    left, right = min(cols), max(cols)
    ticks = _runs(d[:, left - 6:left - 1].all(axis=1))
    xaxis = max((t for t in ticks if t[1] - t[0] >= 5), key=lambda t: d[t[0]:t[1], right + 1:].sum())
    ticks = [t for t in ticks if t[0] <= xaxis[0]]
    below = xaxis[1]
    cats = [(a + right + 1, b + right + 1) for a, b in _runs(d[below + 1:below + 6, right + 1:].all(axis=0))]
    return left, right, ticks, xaxis, cats


def _column(ink, cx, top, base):
    c = int(round(cx))
    wide = ink[top:base, c - MEAN_HALF:c + MEAN_HALF + 1].all(axis=1)
    means = [(p + top, q + top) for p, q in _runs(wide) if q - p >= 4]
    if len(means) != 1:
        raise ValueError(f"mean line at x={c}: {len(means)} candidate bands {means}")
    m0 = means[0][0]
    stem = ink[:, c - 2:c + 3].sum(axis=1) >= 2
    capr = ink[top:m0, c - CAP_HALF:c + CAP_HALF + 1].all(axis=1)
    cands = [(p + top, q + top) for p, q in _runs(capr) if q - p >= 2]
    caps = [(p, q) for p, q in cands if stem[q:m0].all()]
    if not caps:
        raise ValueError(f"no upper cap at x={c}: candidates {cands}")
    return means[0], caps[0], cands


def _value(cal, pos, slack=0.0):
    v = cal.value(pos)
    lo, hi = cal.interval(pos, RASTER_UNCERTAINTY_PX_300DPI + slack)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read(fig, debug=False):
    img, scale = fig.render(DPI)
    g = img.astype(int).mean(axis=2)
    d = g < 100
    ink = g < INK
    left, right, ticks, xaxis, cats = _axis(d)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"{len(ticks)} tick marks for {len(TICK_VALUES)} labels")
    if len(cats) != len(ORDER):
        raise ValueError(f"{len(cats)} category ticks for {len(ORDER)} columns")
    pos = sorted((_centre(t) for t in ticks), reverse=True)  # bottom (0) first
    cal = calibrate(list(zip(pos, TICK_VALUES)))
    # start below the significance brackets: rows that are ink across most of the plot width
    brackets = [b for a, b in _runs(ink[:, right + 1:].sum(axis=1) > 0.3 * (ink.shape[1] - right)) if b < xaxis[0]]
    top = (max(brackets) if brackets else 0) + 3
    base = xaxis[0]
    res, diag = {}, {"ticks": ticks, "residual": cal.residual, "top": top, "base": base}
    for grp, cat in zip(ORDER, cats):
        cx = _centre(cat)
        mean, cap, cands = _column(ink, cx, top, base)
        res[grp] = {"mean": _value(cal, _centre(mean), _slack(mean)), "error": _value(cal, _centre(cap), _slack(cap))}
        diag[grp] = dict(cx=cx, mean=mean, cap=cap, cap_candidates=cands,
                         value=res[grp]["mean"][0], upper=res[grp]["error"][0])
    out = {}
    for item, groups in ITEMS.items():
        for grp in groups:
            out[f"{item}/{grp}"] = {"points": [], "countable": False, "bar": res[grp]}
    if debug:
        return {"groups": out}, diag
    return {"groups": out}
