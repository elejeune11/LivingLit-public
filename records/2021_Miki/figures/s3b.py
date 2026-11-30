"""Supplementary Fig. 3b of 2021_Miki: mCherry intensity (A.U.) from flow cytometry of hiPSC-CMs treated with DMSO,
PC, Combo or Combo+PC. Bars are the mean ± SEM (n = 4 independent experiments per group), with one open circle per
experiment; DMSO and PC bars are grey, Combo and Combo+PC red. The y axis runs 0 to 4000 in steps of 500.

The supplementary page is one embedded raster image (about 188 dpi), so the panel is read from a 300-dpi render.
- Axis: the y axis has one tick, at its top end, level with the 4000 label; the x axis line is 0. The calibration
  is fitted to the middle rows of these two strokes. The nine tick labels left of the axis (dark glyph rows, read top
  to bottom 4000 ... 0) check it; their largest offset from it (about 3 px: the 500 and 0 labels are 44 px apart, the
  others 41-42) is added to every interval as the calibration misfit.
- Bars: each bar is found from its fill colour just above the x axis. Its mean is the top outline: the row group,
  covering 95 % of the bar's width, where the bar's left side outline ends. Its error is the upper cap of the error
  bar: the topmost row group covering the cap's middle 17 px, reached from the bar top up the error bar's line.
- Points: open dark rings (stroke ≈ 3 px, ≈ 13 px across at 300 dpi). Long horizontal and vertical runs (bar
  outlines, error bars, caps, significance lines) are removed first, so a ring crossed by a line is still found: a ring
  is a place whose middle is clear once lines are removed and where a circle of the stroke's middle radius is dark
  (within 1 px) at ≥ 90 % of 36 angles. Its centre is the centroid of its own (line-free) pixels. A group's points are
  returned only if exactly n = 4 rings are found over its bar and no two touch (centres at least one outer diameter
  apart): every marker then stands alone (02-audit, Reading figures). Otherwise the group is not countable, bar only.
  When written: Combo and Combo+PC each give 4 separate rings (one Combo ring and two Combo+PC rings are crossed by the
  error bar's line or a cap, none touches another ring); DMSO and PC rings overlap one another and the bar top, so the
  finder returns 9 and 11 there (split and merged rings, and glyphs of the p-value labels over PC) and both are bar
  only. The script fails if these counts change.
Each item of the unit compares two bars, so a bar is returned once for each item it is in.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, colour_mask

DPI = 300
N = 4
TICK_VALUES = [4000, 3500, 3000, 2500, 2000, 1500, 1000, 500, 0]
BARS = [("DMSO", (208, 208, 208)), ("PC", (208, 208, 208)), ("Combo", (232, 48, 24)), ("Combo+PC", (232, 48, 24))]
RING_R = 4.8   # radius of the ring stroke's middle, px at 300 dpi
RING_D = 13.0  # outer ring diameter: rings whose centres are closer than this touch
LONG_RUN = 15  # dark runs at least this long are lines, not ring arcs
CAP_HALF = 8   # half width (px) a cap must cover around the bar's centre
# (rings found, all stand alone) when written; the script fails if this evidence changes
EXPECTED = {"DMSO": (9, False), "PC": (11, False), "Combo": (4, True), "Combo+PC": (4, True)}
# each item of the unit compares two bars; a bar is returned once per item it is in (label "<item>: <bar>")
ITEMS = {"pc_dmso": ("PC", "DMSO"), "combo_dmso": ("Combo", "DMSO"), "combo_pc_dmso": ("Combo+PC", "DMSO"),
         "combo_pc": ("Combo", "PC"), "combo_pc_pc": ("Combo+PC", "PC"), "combo_pc_combo": ("Combo+PC", "Combo")}


def _runs(idx):
    idx = np.asarray(idx)
    if len(idx) == 0:
        return []
    cut = np.where(np.diff(idx) > 1)[0] + 1
    return [(int(r[0]), int(r[-1])) for r in np.split(idx, cut)]


def _axes(dark):
    """The y axis column; the middle rows of its top tick (4000) and of the x axis line (0); the x axis line's
    lowest row."""
    h, w = dark.shape
    col = int(np.argmax(dark.sum(0)))  # the y axis line is the longest dark column
    row = max(r for r in range(h) if dark[r].sum() > 0.6 * w)
    rows = [r for r in _runs(np.where(dark[:, col])[0]) if r[0] <= row - 2 <= r[1]]
    if not rows:
        raise ValueError("y axis line not found")
    tick = [r for r in _runs(np.where(dark[:, col + 3])[0]) if abs(r[0] - rows[0][0]) <= 2]
    if not tick or tick[0][1] - tick[0][0] > 4:
        raise ValueError(f"no tick at the y axis top (row {rows[0][0]})")
    axis = [r for r in _runs(np.where(dark[:, col + 30])[0]) if r[0] <= row <= r[1]]
    return col, (tick[0][0] + tick[0][1]) / 2, (axis[0][0] + axis[0][1]) / 2, row


def _label_centres(dark, left, top, bottom):
    band = dark[:, max(0, left - 75): left - 4]
    lines = [r for r in _runs(np.where(band.sum(1) > 0)[0])
             if r[1] - r[0] >= 8 and top - 20 <= (r[0] + r[1]) / 2 <= bottom + 20]
    return [(a + b) / 2 for a, b in lines]


def _strip_lines(dark):
    """The dark mask without runs of LONG_RUN or more pixels along a row or a column."""
    keep = dark.copy()
    for m, k in ((dark, keep), (dark.T, keep.T)):
        for i in range(m.shape[0]):
            for a, b in _runs(np.where(m[i])[0]):
                if b - a + 1 >= LONG_RUN:
                    k[i, a:b + 1] = False
    return keep


def _bars(img, zero):
    band = slice(int(zero) - 12, int(zero) - 4)
    out = []
    for colour in dict.fromkeys(c for _, c in BARS):
        m = colour_mask(img, colour, 30)[band].sum(0) >= 6
        out += [(a, b) for a, b in _runs(np.where(m)[0]) if b - a > 30]
    out.sort()
    if len(out) != len(BARS):
        raise ValueError(f"expected {len(BARS)} bars, found {out}")
    return out


def _bar_top(dark, a, b, axis_row):
    """The bar's top outline: the row group covering 95 % of the fill's width where the bar's left side outline
    (the dark column run rising from the x axis just left of the fill) ends."""
    tops = []
    for c in range(a - 4, a):
        runs = [r for r in _runs(np.where(dark[:, c])[0]) if r[0] < axis_row - 10 <= r[1]]
        if runs:
            tops.append(runs[0][0])
    if not tops:
        raise ValueError(f"bar {a}-{b}: side outline not found")
    start = min(tops)
    rows = [r for r in range(start, start + 6) if dark[r, a:b + 1].sum() >= 0.95 * (b - a + 1)]
    if not rows or rows[0] != start:
        raise ValueError(f"bar {a}-{b}: top outline not found at row {start}")
    return _runs(rows)[0]


def _cap(dark, cx, bar_top_row):
    """The topmost cap row group reached from the bar top up the error bar's line at column cx."""
    y = bar_top_row
    while y > 1 and (dark[y - 1, cx] or dark[y - 2, cx]):
        y -= 1
    rows = [r for r in range(y, bar_top_row) if dark[r, cx - CAP_HALF: cx + CAP_HALF + 1].all()]
    if not rows:
        raise ValueError(f"no cap above column {cx}")
    return _runs(rows)[0]


def _rings(dark, clean, x0, x1, y0, y1):
    ang = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    dx, dy = RING_R * np.cos(ang), RING_R * np.sin(ang)
    h, w = dark.shape
    cands = []
    for cy in range(max(int(y0), 8), min(int(y1), h - 8)):
        for cx in range(max(x0, 8), min(x1, w - 8)):
            if clean[cy - 1: cy + 2, cx - 1: cx + 2].any():
                continue
            xs = np.round(cx + dx).astype(int)
            ys = np.round(cy + dy).astype(int)
            score = float(np.mean([dark[y - 1: y + 2, x - 1: x + 2].any() for x, y in zip(xs, ys)]))
            if score >= 0.9:
                cands.append((score, cx, cy))
    cands.sort(key=lambda c: (-c[0], c[2], c[1]))
    picked = []
    for s, cx, cy in cands:
        if all(np.hypot(cx - px, cy - py) > RING_R for px, py in picked):
            picked.append((cx, cy))
    out = []
    yy, xx = np.mgrid[0:h, 0:w]
    for cx, cy in picked:  # centre: centroid of the ring's own (line-free) pixels in an annulus
        r = np.hypot(xx - cx, yy - cy)
        sel = clean & (r >= RING_R - 2.5) & (r <= RING_R + 2.5)
        c = (float(cx), float(cy)) if sel.sum() < 10 else (float(xx[sel].mean()), float(yy[sel].mean()))
        if all(np.hypot(c[0] - o[0], c[1] - o[1]) > RING_R for o in out):  # two candidates on one ring
            out.append(c)
    return out


def read(fig):
    img, scale = fig.render(DPI)
    dark = img.max(axis=2) < 120
    ycol, top, zero, axis_row = _axes(dark)
    cal = calibrate([(top, TICK_VALUES[0]), (zero, TICK_VALUES[-1])])
    centres = _label_centres(dark, ycol, top, zero)
    if len(centres) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick labels, got {centres}")
    misfit = max(abs(c - (v - cal.intercept) / cal.slope) for c, v in zip(centres, TICK_VALUES))
    if misfit > 4.0:
        raise ValueError(f"tick labels disagree with the axis by {misfit:.1f} px")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit

    def val(pos):
        v = cal.value(pos)
        lo, hi = cal.interval(pos, unc)
        return [v, min(lo, v), max(hi, v)]

    clean = _strip_lines(dark)
    bars = {}
    for (label, _), (a, b) in zip(BARS, _bars(img, zero)):
        cx = (a + b) // 2
        t0, t1 = _bar_top(dark, a, b, axis_row)
        c0, c1 = _cap(dark, cx, t0)
        rings = [r for r in _rings(dark, clean, a - 4, b + 5, top - 8, axis_row - 3) if a - 4 <= r[0] <= b + 4]
        gaps = [np.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(rings) for q in rings[i + 1:]]
        alone = len(rings) == N and min(gaps) >= RING_D
        if (len(rings), alone) != EXPECTED[label]:
            raise ValueError(f"{label}: {len(rings)} rings, stand alone {alone} (closest {sorted(gaps)[:3]}); "
                             f"expected {EXPECTED[label]}: the source or the rendering changed, reread the panel")
        g = {"points": [], "countable": alone, "bar": {"mean": val((t0 + t1) / 2), "error": val((c0 + c1) / 2)}}
        if alone:
            for x, y in sorted(rings, key=lambda r: r[1]):  # top to bottom
                v, lo, hi = val(y)
                g["points"].append({"value": v, "lo": lo, "hi": hi, "at": list(fig.to_page(x, y, scale))})
        bars[label] = g
    return {"groups": {f"{item}: {bar}": bars[bar] for item, pair in ITEMS.items() for bar in pair}}
