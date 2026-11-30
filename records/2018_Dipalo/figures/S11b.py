"""Supplementary Fig. S11b (41565_2018_222_MOESM1_ESM.pdf p. 19): APD50 (sec) of 21 single spikes after poration
for REF, 50 nM and 500 nM dofetilide, plotted against spike number (1-21); inset: bars of the mean with SD error bars
and overlapping diamonds (the same spikes, not countable).

The figure is one embedded raster image (about 154 dpi). Everything is located by code in a 300 dpi render:
- main axes: the longest dark column (left axis) and row (bottom axis); tick marks are the short dark lines just
  outside the axes, matched in order to the printed labels 0.10-0.35 (y) and 0, 5, 10, 15, 20 (x);
- markers: one colour mask per group (legend colours), connected blobs outside the legend box and the inset;
  centre = bounding-box centre; the interval also covers the area centroid (triangle convention) and, for a marker
  cut by a neighbour of another colour, the centre rebuilt from its free edge and the group's usual marker height;
- inset: its own left axis and major ticks (0.00-0.25; the 0.15 tick renders too faintly to find, so labels are
  matched by position on the tick grid); bar mean = top of each bar's outline (outer edge columns, which the diamonds do not cover); error = the
  black cap above a bar, read only where it is visible (500 nM); the REF and 50 nM caps are hidden under diamonds.
"""
import numpy as np

from livinglit.figures.source import calibrate, point, colour_mask, blobs

Y_LABELS = [0.35, 0.30, 0.25, 0.20, 0.15, 0.10]   # main y ticks, top to bottom, as printed
X_LABELS = [0, 5, 10, 15, 20]                      # main x ticks, left to right, as printed
INSET_LABELS = [0.25, 0.20, 0.15, 0.10, 0.05, 0.00]  # inset y ticks, top to bottom, as printed
GROUPS = {"500 nM": (150, 38, 38), "50 nM": (255, 128, 0), "REF": (10, 72, 118)}  # legend marker colours
INSET_BARS = ["REF", "50 nM", "500 nM"]           # inset categories, left to right
RULE_PX = 0.6


def _runs(idx):
    """Group sorted integer indices into runs of consecutive values -> list of (first, last)."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def _tick_centres(profile, min_count):
    return [(a + b) / 2 for a, b in _runs([i for i, v in enumerate(profile) if v >= min_count])]


def read(fig):
    img, scale = fig.render(300)
    h, w = img.shape[:2]
    dark = img.astype(int).mean(axis=2) < 100
    black = img.max(axis=2) < 70

    # native resolution of the embedded image: half a native pixel, in 300 dpi pixels
    info = fig.page.get_image_info()[0]
    native_px_per_pt = info["width"] / (info["bbox"][2] - info["bbox"][0])
    unc_px = max(RULE_PX, 0.5 * scale / native_px_per_pt)

    # main frame: left axis = the darkest column in the left half, bottom axis = darkest row in the lower half
    colsum = dark.sum(axis=0)
    left = int(np.argmax(colsum[: w // 2]))
    right = left + 10 + int(np.argmax(colsum[left + 10:]))       # right frame line
    rowsum = dark[:, left:right].sum(axis=1)
    top = int(np.argmax(rowsum[: h // 2]))
    bottom = h // 2 + int(np.argmax(rowsum[h // 2:]))

    # main y ticks: short lines left of the left axis
    yt = _tick_centres(dark[top - 5: bottom + 5, left - 10: left - 1].sum(axis=1), 5)
    yt = [top - 5 + t for t in yt]
    assert len(yt) == len(Y_LABELS), f"main y ticks found {len(yt)}"
    cal_y = calibrate(list(zip(yt, Y_LABELS)))
    # main x ticks: short lines below the bottom axis
    xt = _tick_centres(dark[bottom + 2: bottom + 12, left - 5: right + 5].sum(axis=0), 5)
    xt = [left - 5 + t for t in xt]
    assert len(xt) == len(X_LABELS), f"main x ticks found {len(xt)}"
    cal_x = calibrate(list(zip(xt, X_LABELS)))

    # legend box: frame row below the top that runs from the left axis; frame column closing it
    leg_bottom = next(y for y in range(top + 5, bottom) if dark[y, left + 2: left + 100].all())
    leg_right = max(x for x in range(left + 5, right) if dark[top + 2: leg_bottom - 1, x].mean() > 0.9)
    # inset: its left axis is the long dark column between the legend and the right frame
    inner = dark[top + 2: bottom - 2, leg_right + 5: right - 5].sum(axis=0)
    in_left = leg_right + 5 + int(np.argmax(inner))
    in_rows = dark[top + 2: bottom, in_left + 2: right - 2].sum(axis=1)
    in_bottom = top + 2 + int(np.argmax(in_rows))               # inset x axis

    excluded = np.zeros((h, w), bool)
    excluded[:, : left + 2] = True
    excluded[:, right - 1:] = True
    excluded[: top + 2] = True
    excluded[bottom - 1:] = True
    excluded[: leg_bottom + 2, : leg_right + 2] = True
    excluded[: in_bottom + 15, in_left - 60:] = True             # inset, its tick labels and axis title

    masks = {g: colour_mask(img, rgb, 60) & ~excluded for g, rgb in GROUPS.items()}
    found = {g: blobs(m, min_area=40, max_area=400) for g, m in masks.items()}
    out = {}
    for g, bs in found.items():
        nominal_h = float(np.median([b["box"][3] for b in bs]))
        others = np.zeros((h, w), bool)
        for g2, m2 in masks.items():
            if g2 != g:
                others |= m2
        pts = []
        for b in sorted(bs, key=lambda b: b["x"]):
            x0, y0, bw, bh = b["box"]
            cx, cy = x0 + (bw - 1) / 2, y0 + (bh - 1) / 2
            extra_y = abs(b["y"] - cy)
            if bh < nominal_h - 1:  # cut by a neighbour: rebuild the centre from the free edge
                below = others[y0 + bh: y0 + bh + 3, x0: x0 + bw].any()
                est = (y0 + (nominal_h - 1) / 2) if below else (y0 + bh - 1 - (nominal_h - 1) / 2)
                extra_y = max(extra_y, abs(est - cy))
                cy = (cy + est) / 2
                extra_y = max(extra_y, abs(est - cy))
            spike = cal_x.value(cx)
            n = int(round(spike))
            assert abs(spike - n) < 0.25, f"{g}: marker at spike {spike:.2f} is off the integer grid"
            at = fig.to_page(cx, cy, scale)
            p = point(cal_y, cy, unc_px + extra_y, at, x=n)
            p["lo"] -= cal_y.residual
            p["hi"] += cal_y.residual
            pts.append(p)
        out[g] = {"points": pts, "countable": True}

    # inset ticks: short lines left of the inset axis
    # major ticks are 3 px long (minor ones 1 px); the 0.15 major tick renders faintly, so labels are matched by
    # position: index = round((y - first) / step), step = the smallest gap between found major ticks
    it = _tick_centres(dark[top + 3: in_bottom + 3, in_left - 4: in_left - 1].sum(axis=1), 2)
    it = [top + 3 + t for t in it]
    step = float(np.min(np.diff(it)))
    ks = [(y - it[0]) / step for y in it]
    assert all(abs(k - round(k)) < 0.15 for k in ks) and len(it) >= 4, f"inset ticks off grid {ks}"
    cal_in = calibrate([(y, INSET_LABELS[int(round(k))]) for y, k in zip(it, ks)])
    in_unc = 1.5  # outline thickness of the bar top / cap (px)
    # bars: runs of non-white columns just above the inset x axis
    base = (img[in_bottom - 25: in_bottom - 5, in_left + 2: right - 2].min(axis=2) < 200).mean(axis=0) > 0.8
    bars = [(in_left + 2 + a, in_left + 2 + b) for a, b in _runs([i for i, v in enumerate(base) if v]) if b - a > 30]
    assert len(bars) == len(INSET_BARS), f"inset bars found {len(bars)}"
    for g, (bx0, bx1) in zip(INSET_BARS, bars):
        # the outline's vertical sides lie one column inside the run; first black row of each side column
        firsts = [next(y for y in range(top + 3, in_bottom) if black[y, x]) for x in (bx0 + 1, bx0 + 2, bx1 - 2, bx1 - 1)]
        ytop = float(np.median(firsts)) + 0.5   # centre of the outline line (about two rows thick)
        lo, hi = cal_in.interval(ytop, in_unc + cal_in.residual / abs(cal_in.slope))
        bar = {"mean": [cal_in.value(ytop), lo, hi]}
        # error cap: a black run of >= 5 px centred on the bar, above the bar top
        cx = (bx0 + bx1) // 2
        cap = [y for y in range(top + 2, int(ytop) - 3) if black[y, cx - 6: cx + 7].sum() >= 5]
        if cap:
            ycap = (min(cap) + _runs(cap)[0][1]) / 2
            lo, hi = cal_in.interval(ycap, in_unc + cal_in.residual / abs(cal_in.slope))
            bar["error"] = [cal_in.value(ycap), lo, hi]
        out[g]["bar"] = bar
    return {"groups": out}
