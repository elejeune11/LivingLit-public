"""Fig. 4E (post rest APD50, %) and 4F (post rest RT50, %), page 7: d75 and d90 scatters with mean line and SEM bar.

The figure is a raster image (no vector objects, no text layer). Markers (diamonds) overlap heavily in every group
(119 to 251 cells per group), so no single marker stands alone and no point is read: each group returns its mean
line and the upper end of its error bar only, countable False.

Axis: the y axis is the long dark column of each panel; its major ticks (the 9 longest tick marks, -100 to 100 in
steps of 25 as printed) are located as darkness-weighted row centroids and calibrated linearly.
Mean: the long horizontal line right of each group, its row found as a darkness-weighted centroid in the line's end
columns where no marker touches it.
Error (upper end): the top cap of the bar, a short horizontal segment centred on the stem; its row is the minimum
of the grey profile over the cap columns above the mean line, refined by a three-row parabola.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import calibrate, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
TICK_VALUES = [100, 75, 50, 25, 0, -25, -50, -75, -100]  # printed tick labels, top to bottom (both panels)
PANELS = {"E": (150.0, 275.0), "F": (305.0, 430.0)}       # page-x extent of each panel inside the crop
GROUPS = ["d75", "d90"]                                   # left to right, as printed under the x axis


def _runs(mask: np.ndarray) -> list[tuple[int, int]]:
    """(start, end) inclusive index ranges of True runs."""
    out, start = [], None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        if not v and start is not None:
            out.append((start, i - 1)); start = None
    if start is not None:
        out.append((start, len(mask) - 1))
    return out


def _panel(g: np.ndarray, x_off: int, scale: float, top: float):
    H, W = g.shape
    # y axis: the column with most grey (<200) pixels in the left half of the panel
    counts = (g[:, : W // 2] < 200).sum(axis=0)
    ax = int(np.argmax(counts))
    # major ticks: rows whose dark run left of the axis is at least 5 px long
    run_len = np.zeros(H, int)
    for y in range(H):
        n, x = 0, ax - 1
        while x >= 0 and g[y, x] < 200:
            n += 1; x -= 1
        run_len[y] = n
    ticks = []
    for a, b in _runs(run_len >= 5):
        rows = np.arange(max(a - 1, 0), min(b + 2, H))
        w = (255 - g[rows, ax - 5:ax]).sum(axis=1)
        ticks.append(float((rows * w).sum() / w.sum()))
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} major ticks, found {len(ticks)}")
    to_page = lambda py: top + py / scale
    cal = calibrate([(to_page(t), v) for t, v in zip(ticks, TICK_VALUES)])

    # mean lines: rows with a run of >60 px of non-white pixels right of the axis
    right = g[:, ax + 5:] < 230
    line_rows = []
    for y in range(int(ticks[0]) + 3, int(ticks[-1]) - 3):  # inside the plot, above the x axis line
        rs = [r for r in _runs(right[y]) if r[1] - r[0] + 1 > 60]
        if rs:
            line_rows.append((y, rs[0][0] + ax + 5, rs[0][1] + ax + 5))
    lines = []
    for a, b in _runs(np.isin(np.arange(H), [r[0] for r in line_rows])):
        seg = [r for r in line_rows if a <= r[0] <= b]
        xa, xb = max(r[1] for r in seg), min(r[2] for r in seg)
        lines.append((a, b, xa, xb))
    lines.sort(key=lambda L: (L[2] + L[3]) / 2)
    if len(lines) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} mean lines, found {len(lines)}")

    out = {}
    for label, (a, b, xa, xb) in zip(GROUPS, lines):
        rows = np.arange(a - 3, b + 4)
        # end columns of the line that no marker touches: white just above and below the line
        free = [x for x in list(range(xa, xa + 15)) + list(range(xb - 14, xb + 1))
                if (g[a - 5:a - 2, x] > 240).all() and (g[b + 3:b + 6, x] > 240).all()]
        if len(free) < 6:
            raise ValueError(f"{label}: too few marker-free line columns ({len(free)})")
        w = np.clip(250 - g[np.ix_(rows, free)], 0, None).sum(axis=1)
        line_y = float((rows * w).sum() / w.sum())
        # stem: the darkest column in the middle third of the line, summed over the rows just above and below
        # the line (the bar is black, the markers mid grey or light grey)
        mid = np.arange(xa + (xb - xa) // 3, xb - (xb - xa) // 3)
        near = [y for y in range(int(line_y) - 7, int(line_y) + 8) if abs(y - line_y) > 1.5]
        band = g[np.ix_(near, mid)].sum(axis=0)
        stem = int(mid[int(np.argmin(band))])
        cap_cols = [stem + d for d in (-6, -5, -4, -3, -2, 2, 3, 4, 5, 6)]
        prof = {y: float(g[y, cap_cols].mean()) for y in range(int(line_y) - 14, int(np.ceil(line_y - 1.5)) + 1)}
        ys = sorted(prof)
        y0 = min(ys[1:-1], key=lambda y: prof[y])  # interior minimum, so the parabola has both neighbours
        p_, c_, n_ = prof[y0 - 1], prof[y0], prof[y0 + 1]
        den = p_ - 2 * c_ + n_
        cap_y = y0 + (0.5 * (p_ - n_) / den if den > 0 else 0.0)

        unc = RASTER_UNCERTAINTY_PX_300DPI / scale  # in page points
        def reading(py):
            pos = to_page(py)
            v = cal.value(pos)
            lo, hi = cal.interval(pos, unc)
            return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]
        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": reading(line_y), "error": reading(cap_y)}}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    g = img.astype(int).mean(axis=2)
    groups = {}
    for panel, (px0, px1) in PANELS.items():
        c0 = int(round((px0 - fig.crop[0]) * scale))
        c1 = int(round((px1 - fig.crop[0]) * scale))
        for label, val in _panel(g[:, c0:c1], c0, scale, fig.crop[1]).items():
            groups[f"{panel}_{label}"] = val
    return {"groups": groups}
