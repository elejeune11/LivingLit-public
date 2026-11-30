"""Fig. S2B (mmc2.sml, a 219 x 141 px GIF of Fig. S2): normalized LDH release of ECFC-ECs alone, +Dox vs +Dox +TZM.

The only copy of Fig. S2 in the paper folder is this small GIF (PyMuPDF opens it as a one-page document of
164.25 x 105.75 pt, 96 px per inch), so the panel is read at its native pixels (DPI = 96). Individual wells are
plotted (blue circles, red squares), but in both groups markers sit under the black mean line, SD whiskers and caps
and touch one another, so they cannot be counted one by one; only the mean line and the upper end of the SD bar are
read, and no points are returned (countable: false).

Darkness of a pixel is 255 minus its largest channel, so black lines are dark and the blue and red markers are not.
Axis: the y axis is the longest dark vertical run in the left third of the crop; its ticks are the dark rows in the
two columns just left of it, read top to bottom as the printed labels 1.5, 1.0, 0.5, 0.0, each placed at its
darkness-weighted row centroid. Group centres are the two x-axis ticks below the axis line (left to right +Dox,
+Dox +TZM). In each group, a black horizontal run through the group centre 8-25 px wide is the mean line (the widest)
or an SD cap; the n.s. bracket is wider and excluded. Each line's row is the darkness-weighted centroid of its rows,
over the run's columns away from the vertical whisker.
"""
import numpy as np

from livinglit.figures.source import calibrate

DPI = 96          # native resolution of the GIF
UNC_PX = 0.6      # native pixels
Y_LABELS = [1.5, 1.0, 0.5, 0.0]  # tick labels as printed, top to bottom
ORDER = [["e_d"], ["e_dt"]]       # x-axis order, left to right -> labels in figures.yaml


def _clusters(idx, gap=1):
    out, cur = [], []
    for i in idx:
        if cur and i - cur[-1] > gap:
            out.append(cur)
            cur = []
        cur.append(int(i))
    if cur:
        out.append(cur)
    return out


def _longest(v):
    best = cur = start = 0
    for i, b in enumerate(v):
        cur = cur + 1 if b else 0
        if cur > best:
            best, start = cur, i - cur + 1
    return best, start


def _centroid(dark, rows, cols):
    rows = list(rows)
    wts = np.array([dark[y, cols].sum() for y in rows], float)
    return float((np.array(rows) * wts).sum() / wts.sum())


def read(fig):
    img, _s = fig.render(DPI)
    dark = 255.0 - img.max(axis=2).astype(float)
    dk = dark > 145
    h, w = dk.shape
    runs = [(_longest(dk[:, x]), x) for x in range(w // 3)]
    (alen, atop), _ = max(runs)
    axis_cols = [x for (ln, _t), x in runs if ln >= alen - 2]
    ax0, ax1 = min(axis_cols), max(axis_cols)
    abot = atop + alen - 1
    # y ticks: dark rows in the two columns just left of the axis
    tcols = np.arange(ax0 - 2, ax0)
    rows = [y for y in range(atop - 2, abot + 2) if dark[y, tcols].sum() >= 150]
    ticks = [_centroid(dark, range(c[0] - 1, c[-1] + 2), tcols) for c in _clusters(rows)]
    if len(ticks) != len(Y_LABELS):
        raise ValueError(f"expected {len(Y_LABELS)} y ticks, found {len(ticks)} at {ticks}")
    cal = calibrate(list(zip(ticks, Y_LABELS)))
    unc = UNC_PX + cal.residual / abs(cal.slope)
    # x ticks: grey marks in the two rows below the x axis line
    cols = [x for x in range(ax1 + 3, w) if dark[abot + 1:abot + 3, x].sum() >= 60]
    gxs = []
    for c in _clusters(cols):
        wts = np.array([dark[abot + 1:abot + 3, x].sum() for x in c])
        gxs.append(float((np.array(c) * wts).sum() / wts.sum()))
    if len(gxs) != len(ORDER):
        raise ValueError(f"expected {len(ORDER)} x ticks, found {gxs}")
    groups = {}
    for gx, labels in zip(gxs, ORDER):
        c = int(round(gx))
        segs = []
        for y in range(atop, abot - 2):
            if not dk[y, c] and not dk[y, c - 1] and not dk[y, c + 1]:
                continue
            x0 = c if dk[y, c] else (c - 1 if dk[y, c - 1] else c + 1)
            l = r = x0
            while l > 0 and dk[y, l - 1]:
                l -= 1
            while r < w - 1 and dk[y, r + 1]:
                r += 1
            if 8 <= r - l + 1 <= 25:
                segs.append((y, l, r))
        bars = []
        for cl in _clusters([y for y, _l, _r in segs]):
            parts = [(l, r) for y, l, r in segs if y in cl]
            l = int(np.median([p[0] for p in parts]))
            r = int(np.median([p[1] for p in parts]))
            side = np.array([x for x in range(l, r + 1) if abs(x - gx) > 1.5])
            ry = _centroid(dark, range(cl[0] - 1, cl[-1] + 2), side)
            bars.append((ry, r - l + 1))
        if len(bars) != 3:
            raise ValueError(f"group at x={gx:.1f}: expected mean line and two caps, found {bars}")
        mean_y = max(bars, key=lambda b: b[1])[0]
        top_y = min(b[0] for b in bars)
        mv, ev = cal.value(mean_y), cal.value(top_y)
        mlo, mhi = cal.interval(mean_y, unc)
        elo, ehi = cal.interval(top_y, unc)
        bar = {"mean": [mv, min(mlo, mv), max(mhi, mv)], "error": [ev, min(elo, ev), max(ehi, ev)]}
        for lab in labels:
            groups[lab] = {"points": [], "countable": False, "bar": dict(bar)}
    return {"groups": groups}
