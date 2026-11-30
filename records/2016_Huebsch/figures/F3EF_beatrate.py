"""Fig. 3e,f (srep24726.pdf p. 7): spontaneous beat rate (BPM) at 0 hr, 0.5 hr and 2 hr after a 10 μM
isoproterenol pulse; (E) Monolayer, (F) 1 week μHM. Raster panel (one embedded image); the crop holds both panels.

Panels are split by their two y axes (left = E, Monolayer; right = F, 1 week μHM). Each panel is calibrated
from its own six y tick marks, whose raster labels 100/80/60/40/20/0 are taken as printed (top to bottom).
Category columns are the three x tick marks below each x axis (0 hr, 0.5 hr, 2 hr, left to right).

- E (Monolayer): open squares, none touching another. Each is found by matching a hollow-square outline
  (the error-bar and mean lines that cross some squares do not hide the outline). The panel title
  "Monolayer" sits inside the plot frame and its bold letters match the outline too, so candidates in the
  title's row band (rows with ink in the empty gaps between category columns, which only text crosses)
  are dropped. Every square stands alone -> points (countable).
- F (1 week μHM): black circles, red squares and blue triangles overlap one another in every column,
  so markers do not stand alone -> mean and upper error bar only (countable: false).
Mean = the widest line centred on the column's error bar; error = the upper cap (shorter centred line above it).
Lines are read from black ink only (all channels dark), so the red and blue markers do not join them.
"""
import numpy as np
import cv2

from livinglit.figures.source import calibrate, point, RASTER_UNCERTAINTY_PX_300DPI

DPI = 600
TICK_VALUES = [100, 80, 60, 40, 20, 0]  # printed tick labels, top to bottom (both panels)
TIMES = ["0 hr", "0.5 hr", "2 hr"]
PANELS = ["Monolayer", "1 week μHM"]  # left (E), right (F)
SQ = 25  # open-square marker side at 600 dpi (outline ~3-4 px)


def _runs(v):
    """Contiguous True runs of a 1-D bool array as (start, end) inclusive."""
    idx = np.flatnonzero(np.diff(np.concatenate([[0], v.astype(int), [0]])))
    return list(zip(idx[::2], idx[1::2] - 1))


def _groups(rows, gap=1):
    out = []
    for r in rows:
        if out and r - out[-1][-1] <= gap:
            out[-1].append(r)
        else:
            out.append([r])
    return out


def _panel(fig, s, m, x0, x1, unc_pt):
    """Axes, calibration and category columns of the panel whose y axis is at columns x0.. (region to x1)."""
    sub = m[:, x0:x1]
    colsum = sub[:, :40].sum(axis=0)
    ax_cols = np.flatnonzero(colsum >= colsum.max() - 2)
    ax0, ax1 = x0 + int(ax_cols.min()), x0 + int(ax_cols.max())
    rowsum = m[:, ax1:x1].sum(axis=1)
    xa_rows = np.flatnonzero(rowsum >= rowsum.max() - 5)
    xa_top, xa_bot = int(xa_rows.min()), int(xa_rows.max())

    left = m[:, ax0 - 15: ax0 - 1].sum(axis=1)
    ticks = _groups(list(np.flatnonzero(left >= 12)))
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"found {len(ticks)} y ticks, expected {len(TICK_VALUES)}")
    marks = [(fig.to_page(0, float(np.mean(t)), s)[1], v) for t, v in zip(ticks, TICK_VALUES)]
    cal = calibrate(marks)
    unc = unc_pt + cal.residual / abs(cal.slope)

    below = m[xa_bot + 2: xa_bot + 19, ax1 + 5: x1].sum(axis=0)
    centres = [ax1 + 5 + (a + b) / 2 for a, b in _runs(below >= 12)]
    if len(centres) != len(TIMES):
        raise ValueError(f"found {len(centres)} category ticks, expected {len(TIMES)}")
    return dict(ax1=ax1, xa_top=xa_top, cal=cal, unc=unc, centres=centres)


def _bar(fig, s, m, p, c):
    """Mean line (widest line centred on the error bar at column c) and the upper cap above it."""
    c = int(round(c))
    lines = []
    for r in range(p["xa_top"] - 3):
        if not m[r, c]:
            continue
        a = c
        while m[r, a - 1]:
            a -= 1
        b = c
        while m[r, b + 1]:
            b += 1
        lines.append((r, min(c - a, b - c)))  # symmetric half width: a marker on one side does not widen it
    mean_hw = max(hw for _, hw in lines)
    mean_g = max(_groups([r for r, hw in lines if hw >= mean_hw - 4]), key=len)
    caps = [r for r, hw in lines if 20 <= hw < mean_hw - 20 and r < mean_g[0]]
    cap_g = max(_groups(caps)[:1] or [[]], key=len)
    if not cap_g:
        raise ValueError(f"no upper cap above the mean at column {c}")
    cal, unc = p["cal"], p["unc"]
    mpos = fig.to_page(0, float(np.mean(mean_g)), s)[1]
    cpos = fig.to_page(0, float(np.mean(cap_g)), s)[1]
    mv, mlo = cal.value(mpos), cal.interval(mpos, unc)
    ev, elo = cal.value(cpos), cal.interval(cpos, unc)
    return {"mean": [mv, min(mlo[0], mv), max(mlo[1], mv)], "error": [ev, min(elo[0], ev), max(elo[1], ev)]}


def _squares(fig, s, m, p, x1):
    """Open squares in a panel: hollow-outline matches, one per marker, outside the title's row band."""
    T = np.zeros((SQ, SQ), np.float32)
    T[:3, :] = T[-3:, :] = T[:, :3] = T[:, -3:] = 1
    T /= T.sum()
    score = cv2.matchTemplate(m.astype(np.float32), T, cv2.TM_CCORR)
    h = SQ // 2
    ys, xs = np.where(score >= 0.85)
    found = []
    for i in np.argsort(-score[ys, xs], kind="stable"):
        y, x = int(ys[i]), int(xs[i])
        cx, cy = x + h, y + h
        if not (p["ax1"] + 5 < cx < x1 and cy < p["xa_top"] - 3):
            continue
        if all(abs(cy - b) > h or abs(cx - a) > h for a, b in found):
            found.append((cx, cy))
    # title band: rows with ink in the gaps between category columns
    cs = p["centres"]
    gaps = [int(round((a + b) / 2)) for a, b in zip(cs, cs[1:])]
    ink = np.zeros(m.shape[0], bool)
    for g in gaps:
        ink |= m[:, g - 15: g + 16].any(axis=1)
    out = []
    for cx, cy in found:
        if ink[max(cy - h - 2, 0): cy + h + 3].any():
            continue
        # refine: centre of the plateau of near-best scores around the peak
        win = score[cy - h - 2: cy - h + 3, cx - h - 2: cx - h + 3]
        yy, xx = np.where(win >= win.max() - 0.02)
        out.append((cx - 2 + float(xx.mean()), cy - 2 + float(yy.mean())))
    return out


def read(fig):
    img, s = fig.render(DPI)
    m = img.astype(int).max(axis=2) < 110  # black ink only
    h, w = m.shape
    unc_pt = RASTER_UNCERTAINTY_PX_300DPI * 72.0 / 300.0

    colsum = m.sum(axis=0)
    axes = [g for g in _groups(list(np.flatnonzero(colsum >= 0.8 * colsum.max())))]
    if len(axes) != 2:
        raise ValueError(f"found {len(axes)} y axes, expected 2")
    starts = [g[0] - 20 for g in axes]
    ends = [axes[1][0] - 300, w - 2]  # left panel ends well before the right panel's tick labels
    out = {}
    for name, x0, x1 in zip(PANELS, starts, ends):
        p = _panel(fig, s, m, x0, x1, unc_pt)
        if name == "Monolayer":
            sq = _squares(fig, s, m, p, x1)
            cs = p["centres"]
            bounds = [(a + b) / 2 for a, b in zip(cs, cs[1:])]
            for i, t in enumerate(TIMES):
                lo = bounds[i - 1] if i else -1
                hi = bounds[i] if i < len(bounds) else w
                pts = []
                for cx, cy in sorted((q for q in sq if lo < q[0] < hi), key=lambda q: q[1]):
                    px, py = fig.to_page(cx, cy, s)
                    pts.append(point(p["cal"], py, p["unc"], (px, py)))
                out[f"{name}, {t}"] = {"points": pts, "countable": True, "bar": _bar(fig, s, m, p, cs[i])}
        else:
            for i, t in enumerate(TIMES):
                out[f"{name}, {t}"] = {"points": [], "countable": False, "bar": _bar(fig, s, m, p, p["centres"][i])}
    return {"groups": out}
