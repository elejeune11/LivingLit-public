"""Fig. S2D (mmc1.pdf p. 4): one-step SARS-CoV-2 growth curve in WTC11c hiPSC-CMs at 5 MOI, 24-120 hpi.

The panel is part of a raster image (~250 dpi native), rendered here at 600 dpi. Two series share the x axis
(hours post infection, ticks labelled 24, 48, 72, 96, 120; the left y axis stands at 24 hpi):
- intracellular viral RNA, blue filled circles, left blue y axis (%HPRT1; ticks 0, 5x10^6, 1x10^7, 1.5x10^7, 2x10^7);
- extracellular viral particles, red filled squares, right red y axis (PFU/mL; ticks 0, 5x10^4, 1x10^5, 1.5x10^5).
Both are sampled at every x tick. The legend says the lines connect the mean of two independent experiments, so each
time point has two markers per series and a line vertex (the mean).

Each series and time point is its own label (e.g. "RNA 72 hpi"). Markers are found as blobs of the series colour
after a morphological opening that removes the thin lines. A time point gives points only when it shows exactly two
blobs, each the size and shape of one whole marker (no merged, truncated or hidden marker), and their mean agrees
with the line vertex; otherwise it gives the mean only (countable false). The mean is the line vertex: each line
segment between neighbouring times is fitted (column centres of the line, away from markers and segment ends) and
evaluated at the time, averaging the segments that meet there; a segment with too few visible columns is skipped.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 600
X_TICKS = [24, 48, 72, 96, 120]                  # x tick labels, left to right, as printed (hpi)
RNA_TICKS = [2e7, 1.5e7, 1e7, 5e6, 0.0]          # left axis, top to bottom, as printed (%HPRT1)
PFU_TICKS = [1.5e5, 1e5, 5e4, 0.0]               # right axis, top to bottom, as printed (PFU/mL)
BLUE = (30, 20, 160)
RED = (225, 35, 45)
SERIES = {
    "RNA": (BLUE, 70, RNA_TICKS, "left"),
    "PFU": (RED, 80, PFU_TICKS, "right"),
}
N_PER_POINT = 2                                  # "lines connect the mean of two independent experiments"


def _runs(idx):
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return out


def _axis(mask, side, w):
    """Column of the coloured vertical y axis on one side, and the tick rows drawn outward from it."""
    cols = range(0, w // 4) if side == "left" else range(3 * w // 4, w)
    counts = {c: int(mask[:, c].sum()) for c in cols}
    run = [c for c in cols if counts[c] >= 0.6 * max(counts.values())]
    ax0, ax1 = min(run), max(run)
    band = slice(ax0 - 14, ax0 - 2) if side == "left" else slice(ax1 + 3, ax1 + 15)
    rows = [r for r in range(mask.shape[0]) if mask[r, band].sum() >= 8]
    ticks = [float(np.mean(r)) for r in _runs(rows)]
    return (ax0 + ax1) / 2, ticks


def read(fig):
    img, scale = fig.render(DPI)
    h, w = img.shape[:2]
    black = img.max(axis=2) < 90
    unc_px = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300

    # x axis: the long black horizontal line; x ticks: black stubs below it
    rows = black.sum(axis=1)
    base = int(np.argmax(rows))
    tick_cols = [c for c in range(w) if black[base + 6:base + 16, c].sum() >= 6]
    tick_x = [float(np.mean(r)) for r in _runs(tick_cols)]
    if len(tick_x) != len(X_TICKS):
        raise ValueError(f"expected {len(X_TICKS)} x ticks, found {len(tick_x)}: {tick_x}")
    k_x, c_x = np.polyfit(X_TICKS, tick_x, 1)
    if np.max(np.abs(np.polyval([k_x, c_x], X_TICKS) - tick_x)) > 3:
        raise ValueError(f"x ticks not evenly spaced: {tick_x}")
    half = k_x * 24 / 2

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    groups = {}
    for name, (rgb, tol, tick_values, side) in SERIES.items():
        mask = colour_mask(img, rgb, tol=tol)
        ax_x, ticks = _axis(mask, side, w)
        if len(ticks) != len(tick_values):
            raise ValueError(f"{name}: expected {len(tick_values)} y ticks, found {len(ticks)}: {ticks}")
        cal = calibrate(list(zip(ticks, tick_values)))
        unc = unc_px + cal.residual / abs(cal.slope)

        lo_x, hi_x = (ax_x + 6, w) if side == "left" else (0, ax_x - 6)
        plot = mask.copy()
        plot[:, : int(lo_x)] = False
        plot[:, int(hi_x):] = False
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
        txs = [float(np.polyval([k_x, c_x], t)) for t in X_TICKS]
        seg = {}
        for j, (a, b) in enumerate(zip(txs[:-1], txs[1:])):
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
            seg[j] = (k, c0, fit_res)

        for i, (t, tx) in enumerate(zip(X_TICKS, txs)):
            parts = [seg[j] for j in (i - 1, i) if j in seg]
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
