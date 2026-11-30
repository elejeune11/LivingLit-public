"""Shared reading of Fig. 6C, E and H (main text p. 12); F6C.py, F6E.py and F6H.py give each panel's settings.

The figure is one embedded image at 300 dpi, rendered at its native resolution. Each panel has three open black bars
(5, 15, 30 kPa) with one blue disc per sample drawn over them and red SD error bars drawn over the discs, the same
drawing style as Fig. 5G-J, so the axis, bar side lines, bar top and upper cap are found by _f5's helpers (see _f5.py).

Markers differ from _f5 in one respect: some discs lie partly under the black bar-top line, and the feasible centres of
such a disc (where the disc holds no white pixel) slide up into the line, so the cluster's mean sits above the disc.
Here each cluster of feasible centres is read at the centres that cover the most marker colour (within COVER_TOL of the
cluster's best), and the whole cluster's half-extent is still added to the interval. A group is countable only when
its discs stand alone: no two centres closer than size - 1, no cluster wider than MAX_EXTENT, and every core
blue pixel inside a fitted disc (grown by 1.5 px).

A group whose bar top line is hidden under its markers (the topmost filled row then lies above the upper cap) gives no
bar; the panel lists it in NO_BAR and it is returned with neither points nor bar only if countable.
"""
import cv2
import numpy as np

from _f5 import MIN_FILL, bar_top, masks, side_lines, upper_cap, CORE_MARGIN
from _util import UP, _kernel, ink, neutral_ink, unexplained, y_axis_ticks
from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate

DPI = 300
MAX_EXTENT = 8.0
COVER_TOL = 0.01


def fit_discs(colour, white, size, region):
    """Disc centres in px: [(x, y, half_extent_y, extent)] within region (x0, y0, x1, y1), read at the best-covered
    feasible centres of each cluster (see the module docstring)."""
    x0, y0, x1, y1 = region
    pad = int(np.ceil(size)) + 2
    sl = (slice(max(y0 - pad, 0), y1 + pad), slice(max(x0 - pad, 0), x1 + pad))
    oy, ox = sl[0].start, sl[1].start
    up = lambda m: np.kron(m[sl].astype(np.float32), np.ones((UP, UP), np.float32))
    C, W = up(colour), up(white)
    full, inner = _kernel("disc", size, 0.0), _kernel("disc", size, 1.2)
    w_in = cv2.filter2D(W, -1, inner, borderType=cv2.BORDER_CONSTANT)
    c_in = cv2.filter2D(C, -1, full, borderType=cv2.BORDER_CONSTANT) / full.sum()
    feas = (w_in < 0.5) & (c_in >= MIN_FILL)
    yy, xx = np.mgrid[0:feas.shape[0], 0:feas.shape[1]]
    px, py = ox + (xx + 0.5) / UP - 0.5, oy + (yy + 0.5) / UP - 0.5
    feas &= (px >= x0) & (px <= x1) & (py >= y0) & (py <= y1)
    n, lab = cv2.connectedComponents(feas.astype(np.uint8), connectivity=8)
    out = []
    for i in range(1, n):
        m = lab == i
        xs, ys, cs = px[m], py[m], c_in[m]
        best = cs >= cs.max() - COVER_TOL
        ext = max(xs.max() - xs.min(), ys.max() - ys.min())
        half_y = max(ys.max() - ys[best].mean(), ys[best].mean() - ys.min())
        out.append((float(xs[best].mean()), float(ys[best].mean()), float(half_y), float(ext)))
    return sorted(out, key=lambda t: t[1])


def read_panel(fig, ticks_values, groups, items, no_bar=()):
    """ticks_values: y tick values top to bottom; groups: [(group id, label, size)] left to right; items: {item id:
    [group ids]}; no_bar: group ids whose bar top is hidden under markers."""
    img, scale = fig.render(DPI)
    ticks, axis_x = y_axis_ticks(img, len(ticks_values), x_max_frac=0.3)
    cal = calibrate(list(zip(ticks, ticks_values)))
    cal_px = cal.residual / abs(cal.slope)
    zero_y = ticks[-1]
    m, core = masks(img), masks(img, CORE_MARGIN)
    white, line = ~ink(img), neutral_ink(img)
    sides = side_lines(line, axis_x, zero_y)
    if len(sides) != 2 * len(groups):
        raise ValueError(f"expected {2 * len(groups)} bar side lines, found {len(sides)}: {sides}")
    bars = [(sides[2 * i][0], sides[2 * i + 1][1]) for i in range(len(groups))]
    centres = [(a + b) / 2 for a, b in bars]
    half = min(np.diff(centres)) / 2 - 2
    per_group = {}
    for (gid, label, size), (lft, rgt), cx in zip(groups, bars, centres):
        region = (int(cx - half), int(ticks[0]) - 5, int(cx + half), int(round(zero_y)) - 2)
        found = fit_discs(m["blue"] | m["red"], white, size, region)
        left = unexplained(core["blue"], found, "disc", size, region)
        gap = min((np.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(found) for q in found[i + 1:]),
                  default=np.inf)
        countable = bool(found) and left == 0 and gap >= size - 1 and all(e <= MAX_EXTENT for *_, e in found)
        pts = []
        if countable:
            for x, y, hy, _ in found:
                unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px + hy
                v = cal.value(y)
                lo, hi = cal.interval(y, unc)
                pts.append({"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": list(fig.to_page(x, y, scale))})
        g = {"points": pts, "countable": countable}
        diag = {"found": len(found), "unexplained": left, "extents": [round(t[3], 2) for t in found],
                "bar": (lft, rgt), "min_gap": round(float(gap), 1)}
        if gid not in no_bar:
            top = bar_top(~white, lft, rgt, zero_y)
            cap_y, cap = upper_cap(m["red"], ~white, cx, top[0])
            unc = RASTER_UNCERTAINTY_PX_300DPI + cal_px
            bar_y = top[0] - 0.5
            mv, ev = cal.value(bar_y), cal.value(cap_y)
            mlo, mhi = cal.interval(bar_y, unc)
            elo, ehi = cal.interval(cap_y, unc)
            g["bar"] = {"mean": [mv, min(mlo, mv), max(mhi, mv)], "error": [ev, min(elo, ev), max(ehi, ev)]}
            diag |= {"top_rows": top, "cap_rows": cap}
        per_group[gid] = (label, g, diag)
    out = {}
    for item, gids in items.items():
        for gid in gids:
            label, g, _ = per_group[gid]
            if "bar" in g or g["points"]:
                out[f"{item}: {label}"] = g | {"points": [dict(p) for p in g["points"]]}
    return {"groups": out}, per_group


def diagnose(result):
    _, per_group = result
    for gid, (label, g, d) in per_group.items():
        pts = [p["value"] for p in g["points"]]
        bar = "mean %.4g err %.4g" % (g["bar"]["mean"][0], g["bar"]["error"][0]) if "bar" in g else "no bar"
        print(gid, label, "countable" if g["countable"] else "NOT countable", d, bar,
              "| n=%d pts mean %.4g sd %.4g" % (len(pts), np.mean(pts), np.std(pts, ddof=1)) if len(pts) > 1 else "")
