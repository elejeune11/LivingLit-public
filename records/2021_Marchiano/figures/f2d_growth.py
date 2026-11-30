"""Fig. 2D (main.pdf p. 4): multi-step SARS-CoV-2 growth curve in H7 hESC-CMs at 0.1 MOI, 0-72 hpi.

The panel is part of a raster image (~300 dpi native), rendered here at 600 dpi. Two series share the x axis
(hours post infection, ticks labelled 0, 12, 24, 36, 48, 60, 72; no sample at 60):
- intracellular viral RNA, magenta filled circles, left magenta y axis (%HPRT1; ticks 0, 1x10^7 ... 4x10^7),
  sampled at 0, 12, 24, 36, 48 and 72 hpi;
- extracellular viral particles, green filled squares, right green y axis (PFU/mL; ticks 0, 1x10^6 ... 4x10^6),
  sampled at 12, 24, 36, 48 and 72 hpi (the green line starts at 12 hpi; no square or line is drawn at 0).
The legend says the lines connect the means of two independent experiments, so each time point has two markers
per series and a line vertex (the mean).

Each series and time point is its own label (e.g. "RNA 48 hpi"). Markers are found as blobs of the series colour
after a morphological opening that removes the thin lines. A time point gives points only when it shows exactly two
blobs, each the size and shape of one whole marker (no merged or truncated marker), and their mean agrees with the
line vertex; otherwise it gives the mean only (countable false). The mean is the line vertex: each line segment
between neighbouring sampled times is fitted (column centres of the line, away from markers and segment ends) and
evaluated at the time, averaging the segments that meet there; a segment hidden under the other series or the x
axis (too few visible columns) is skipped, and a time point with no fitted segment gives no group.
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 600
X_TICKS = [0, 12, 24, 36, 48, 60, 72]            # x tick labels, left to right, as printed (hpi)
RNA_TICKS = [4e7, 3e7, 2e7, 1e7, 0.0]            # left axis, top to bottom, as printed (%HPRT1)
PFU_TICKS = [4e6, 3e6, 2e6, 1e6, 0.0]            # right axis, top to bottom, as printed (PFU/mL)
MAGENTA = (230, 0, 140)
GREEN = (0, 165, 75)
SERIES = {
    "RNA": (MAGENTA, RNA_TICKS, "left", [0, 12, 24, 36, 48, 72]),
    "PFU": (GREEN, PFU_TICKS, "right", [12, 24, 36, 48, 72]),
}
N_PER_POINT = 2                                  # "lines connect the means of two independent experiments"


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
    tick_cols = [c for c in range(w) if black[base + 10:base + 22, c].sum() >= 6]
    tick_x = [float(np.mean(r)) for r in _runs(tick_cols)]
    if len(tick_x) != len(X_TICKS):
        raise ValueError(f"expected {len(X_TICKS)} x ticks, found {len(tick_x)}: {tick_x}")
    k_x, c_x = np.polyfit(X_TICKS, tick_x, 1)
    if np.max(np.abs(np.polyval([k_x, c_x], X_TICKS) - tick_x)) > 3:
        raise ValueError(f"x ticks not evenly spaced: {tick_x}")
    half = k_x * 12 / 2

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    groups = {}
    for name, (rgb, tick_values, side, times) in SERIES.items():
        mask = colour_mask(img, rgb, tol=70)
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
        txs = [float(np.polyval([k_x, c_x], t)) for t in times]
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

        for i, (t, tx) in enumerate(zip(times, txs)):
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
                tol = abs(cal.slope) * (m_unc + unc)
                countable = abs(pmean - mean["value"]) <= tol
            groups[f"{name} {t} hpi"] = {
                "points": pts if countable else [],
                "countable": countable,
                "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "x": t},
            }
    return {"groups": groups}
