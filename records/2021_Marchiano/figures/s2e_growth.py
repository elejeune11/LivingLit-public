"""Fig. S2E (mmc1.pdf p. 4): multi-step SARS-CoV-2 growth curve in WTC11c hiPSC-CMs at 0.1 MOI, 0-72 hpi.

The panel is part of a raster image (~250 dpi native), rendered here at 600 dpi. Two series share the x axis
(hours post infection, ticks labelled 0, 12, 24, 36, 48, 60, 72; no sample at 60; the left y axis stands at 0 hpi
and the right y axis at 72 hpi):
- intracellular viral RNA, blue filled circles, left blue y axis (%HPRT1; ticks 0, 5x10^5, 1x10^6, 1.5x10^6, 2x10^6);
- extracellular viral particles, red filled squares, right red y axis (PFU/mL; ticks 0, 5x10^4, 1x10^5, 1.5x10^5,
  2x10^5).
Both are sampled at 0, 12, 24, 36, 48 and 72 hpi. The legend says the lines connect the mean of two independent
experiments, so each time point has two markers per series and a line vertex (the mean).

Each series and time point is its own label (e.g. "RNA 72 hpi"). Markers are found as blobs of the series colour
after a morphological opening that removes the thin lines; the plot area stops short of the series' own y axis, so
the PFU squares at 72 hpi, drawn against the red right axis, are separated from it. A time point gives points only
when it shows exactly two blobs, each the size and shape of one whole marker (no merged, truncated or hidden
marker), and their mean agrees with the line vertex; otherwise it gives the mean only (countable false). The mean is
the line vertex: each line segment between neighbouring sampled times is fitted (column centres of the line, away
from markers and segment ends) and evaluated at the time, averaging the segments that meet there; a segment hidden
under the other series or the x axis (too few visible columns) is skipped.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 600
X_TICKS = [0, 12, 24, 36, 48, 60, 72]            # x tick labels, left to right, as printed (hpi)
SAMPLED = [0, 12, 24, 36, 48, 72]                # times with markers (no sample at 60)
RNA_TICKS = [2e6, 1.5e6, 1e6, 5e5, 0.0]          # left axis, top to bottom, as printed (%HPRT1)
PFU_TICKS = [2e5, 1.5e5, 1e5, 5e4, 0.0]          # right axis, top to bottom, as printed (PFU/mL)
BLUE = (30, 20, 160)
RED = (225, 35, 45)
SERIES = {
    "RNA": (BLUE, 70, 2, RNA_TICKS, "left"),
    "PFU": (RED, 80, 0, PFU_TICKS, "right"),
}
N_PER_POINT = 2                                  # "lines connect the mean of two independent experiments"


def _runs(idx, gap=1):
    out, cur = [], []
    for i in idx:
        if cur and i > cur[-1] + gap:
            out.append(cur)
            cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return out


def _tint(img, channel, margin=50):
    """Pixels whose channel (0 red, 2 blue) exceeds both others by margin: catches the darker, compressed tick stubs."""
    a = img.astype(int)
    others = np.delete(a, channel, axis=2).max(axis=2)
    return a[:, :, channel] - others >= margin


def _axis(mask, tint, side, w):
    """Edges of the coloured vertical y axis on one side, and the tick rows drawn outward from it."""
    cols = range(0, w // 4) if side == "left" else range(3 * w // 4, w)
    counts = {c: int(mask[:, c].sum()) for c in cols}
    run = [c for c in cols if counts[c] >= 0.6 * max(counts.values())]
    ax0, ax1 = min(run), max(run)
    # the band stays clear of markers drawn against the axis (the RNA circle at 0 hpi reaches the left axis)
    band = slice(ax0 - 11, ax0 - 3) if side == "left" else slice(ax1 + 3, ax1 + 11)
    rows = [r for r in range(mask.shape[0]) if tint[r, band].sum() >= 4]
    ticks = [float(np.mean(r)) for r in _runs(rows, gap=6)]   # one stub may break into two runs (compression)
    return ax0, ax1, ticks


def read(fig):
    img, scale = fig.render(DPI)
    h, w = img.shape[:2]
    black = img.max(axis=2) < 90
    unc_px = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300

    # x axis: the long black horizontal line; x ticks: black stubs below it, read from their lower part (the RNA
    # circle at 24 hpi covers the upper part of its tick)
    rows = black.sum(axis=1)
    base = int(np.argmax(rows))
    tick_cols = [c for c in range(w) if black[base + 12:base + 20, c].sum() >= 5]
    tick_x = [float(np.mean(r)) for r in _runs(tick_cols)]
    if len(tick_x) != len(X_TICKS):
        raise ValueError(f"expected {len(X_TICKS)} x ticks, found {len(tick_x)}: {tick_x}")
    k_x, c_x = np.polyfit(X_TICKS, tick_x, 1)
    if np.max(np.abs(np.polyval([k_x, c_x], X_TICKS) - tick_x)) > 3:
        raise ValueError(f"x ticks not evenly spaced: {tick_x}")
    half = k_x * 12 / 2

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    groups = {}
    for name, (rgb, tol, channel, tick_values, side) in SERIES.items():
        mask = colour_mask(img, rgb, tol=tol)
        ax0, ax1, ticks = _axis(mask, _tint(img, channel), side, w)
        if len(ticks) != len(tick_values):
            raise ValueError(f"{name}: expected {len(tick_values)} y ticks, found {len(ticks)}: {ticks}")
        cal = calibrate(list(zip(ticks, tick_values)))
        unc = unc_px + cal.residual / abs(cal.slope)

        lo_x, hi_x = (ax1 + 2, w) if side == "left" else (0, ax0 - 1)
        plot = mask.copy()
        plot[:, :lo_x] = False
        plot[:, hi_x:] = False
        # close small compression holes inside the markers, then open to remove the thin lines
        closed = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        opened = cv2.morphologyEx(closed, cv2.MORPH_OPEN, kernel).astype(bool)
        found = [b for b in blobs(opened, min_area=60) if b["y"] <= base + 8]
        # a whole marker: the most common blob size; merged or truncated ones differ from it
        areas = sorted(b["area"] for b in found)
        ref = areas[len(areas) // 2]
        whole = lambda b: (0.8 * ref <= b["area"] <= 1.2 * ref and abs(b["box"][2] - b["box"][3]) <= 3)

        # the line: series pixels away from markers, above the x axis line
        near_marker = cv2.dilate(opened.astype(np.uint8), kernel, iterations=2).astype(bool)
        line = plot & ~near_marker
        txs = {t: float(np.polyval([k_x, c_x], t)) for t in SAMPLED}
        seg = {}
        for t0, t1 in zip(SAMPLED[:-1], SAMPLED[1:]):
            a, b = txs[t0], txs[t1]
            xs, ys = [], []
            for c in range(int(a + 0.2 * (b - a)), int(b - 0.2 * (b - a))):
                r = np.flatnonzero(line[: base + 8, c])
                if len(r) == 0 or r.max() - r.min() > 40:
                    continue
                xs.append(c)
                ys.append((r.min() + r.max()) / 2)
            if len(xs) < 10:
                continue                         # hidden under the other series or the axis
            k, c0 = np.polyfit(xs, ys, 1)
            fit_res = float(np.sqrt(np.mean((np.polyval([k, c0], xs) - ys) ** 2)))
            seg[(t0, t1)] = (k, c0, fit_res)

        for i, t in enumerate(SAMPLED):
            tx = txs[t]
            parts = [seg[s] for s in seg if t in s]
            if not parts:
                continue
            ys_v = [np.polyval(s[:2], tx) for s in parts]
            vy = float(np.mean(ys_v))
            spread = float(np.ptp(ys_v)) / 2
            m_unc = unc + max(s[2] for s in parts) + spread
            mean = point(cal, vy, m_unc, fig.to_page(tx, vy, scale), x=t)

            mine = sorted((b for b in found if abs(b["x"] - tx) < half), key=lambda b: b["y"])
            pts = [point(cal, b["y"], unc, fig.to_page(b["x"], b["y"], scale), x=t) for b in mine]
            countable = len(mine) == N_PER_POINT and all(whole(b) for b in mine)
            if countable:
                pmean = float(np.mean([p["value"] for p in pts]))
                tol_v = abs(cal.slope) * (m_unc + unc)
                countable = abs(pmean - mean["value"]) <= tol_v
            groups[f"{name} {t} hpi"] = {
                "points": pts if countable else [],
                "countable": countable,
                "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "x": t},
            }
    return {"groups": groups}
