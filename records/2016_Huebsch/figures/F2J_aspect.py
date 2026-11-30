"""Fig. 2j (srep24726.pdf p. 5): cellular aspect ratio, Monolayer vs 1 week μHM. Raster panel (embedded image).

The panel is an image, so the tick labels (0, 5, 10, 15) are not in the text layer; their values are
taken as printed and matched to the tick marks found left of the y axis, top to bottom.
Markers are found after a morphological opening that removes the thin error-bar, mean and cap lines
(≤ 10 px at 600 dpi) and keeps the markers (squares 30 px, circles 25 px).
- 1 week μHM: every square separates as one component of one marker's size -> points (countable).
- Monolayer: the bottom row of circles is "stacked horizontally" into a fused chain overlapping the mean
  line and error bar, so markers do not stand alone -> mean and upper error bar only (countable: false).
Mean = horizontal line whose half-width is the long mean line; error = upper cap (shorter line) above it.
"""
import numpy as np
import cv2

from livinglit.figures.source import calibrate, point, dark_mask, blobs, RASTER_UNCERTAINTY_PX_300DPI

DPI = 600
TICK_VALUES = [15, 10, 5, 0]  # printed tick labels, top to bottom


def _runs(v):
    """Contiguous True runs of a 1-D bool array as (start, end) inclusive."""
    idx = np.flatnonzero(np.diff(np.concatenate([[0], v.astype(int), [0]])))
    return list(zip(idx[::2], idx[1::2] - 1))


def _groups(rows):
    out = []
    for r in rows:
        if out and r - out[-1][-1] <= 1:
            out[-1].append(r)
        else:
            out.append([r])
    return out


def read(fig):
    img, s = fig.render(DPI)
    m = dark_mask(img, 128)
    h, w = m.shape
    unc_pt = RASTER_UNCERTAINTY_PX_300DPI * 72.0 / 300.0

    # y axis: the longest dark column in the left third
    colsum = m[:, : w // 3].sum(axis=0)
    ax_cols = np.flatnonzero(colsum >= colsum.max() - 2)
    ax0, ax1 = int(ax_cols.min()), int(ax_cols.max())
    # x axis: the row (below the plot) with the longest dark run
    rowsum = m.sum(axis=1)
    xa_rows = np.flatnonzero(rowsum >= rowsum.max() - 5)
    xa_top, xa_bot = int(xa_rows.min()), int(xa_rows.max())

    # y ticks: dark rows just left of the axis
    left = m[:, ax0 - 15: ax0 - 1].sum(axis=1)
    ticks = _groups(list(np.flatnonzero(left >= 12)))
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"found {len(ticks)} y ticks, expected {len(TICK_VALUES)}")
    marks = [(fig.to_page(0, float(np.mean(t)), s)[1], v) for t, v in zip(ticks, TICK_VALUES)]
    cal = calibrate(marks)
    unc = unc_pt + cal.residual / abs(cal.slope)

    # group centres: x-axis tick marks below the axis, right of the y axis
    below = m[xa_bot + 2: xa_bot + 19, ax1 + 5:].sum(axis=0)
    centres = [ax1 + 5 + (a + b) / 2 for a, b in _runs(below >= 12)]
    if len(centres) != 2:
        raise ValueError(f"found {len(centres)} category ticks, expected 2")

    plot = m[: xa_top - 3, ax1 + 3:]
    opened = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_OPEN,
                              cv2.getStructuringElement(cv2.MORPH_RECT, (17, 17))).astype(bool)
    marks_px = [dict(b, x=b["x"] + ax1 + 3) for b in blobs(opened, min_area=50)]

    def bar(c):
        """Mean line (longest symmetric line through the error bar) and upper cap above it."""
        lines = []
        for r in range(xa_top - 3):
            for a, b in _runs(m[r]):
                if a <= c <= b and abs((b - c) - (c - a)) <= 6:  # symmetric about the column: not the p-value bracket
                    lines.append((r, c - a))
        half = [hw for _, hw in lines if hw > 40]
        mean_hw = max(half)
        mean_rows = [r for r, hw in lines if abs(hw - mean_hw) <= 3]
        mean_g = max(_groups(mean_rows), key=len)
        cap_hw = np.median([hw for _, hw in lines if 40 < hw < mean_hw - 30])
        cap_rows = [r for r, hw in lines if abs(hw - cap_hw) <= 3 and r < mean_g[0]]
        cap_g = _groups(cap_rows)[0]  # topmost
        mpos = fig.to_page(0, float(np.mean(mean_g)), s)[1]
        cpos = fig.to_page(0, float(np.mean(cap_g)), s)[1]
        mv, clo = cal.value(mpos), cal.interval(mpos, unc)
        ev, elo = cal.value(cpos), cal.interval(cpos, unc)
        return {"mean": [mv, min(clo[0], mv), max(clo[1], mv)], "error": [ev, min(elo[0], ev), max(elo[1], ev)]}

    mono_c, uhm_c = sorted(centres)

    # 1 week μHM: squares near its column; each must be one marker's size
    sq = [b for b in marks_px if abs(b["x"] - uhm_c) < 120]
    med = float(np.median([b["area"] for b in sq]))
    if any(b["area"] > 1.4 * med or b["area"] < 0.6 * med for b in sq):
        raise ValueError("a μHM marker does not stand alone")
    pts = []
    for b in sorted(sq, key=lambda b: b["y"]):
        px, py = fig.to_page(b["x"], b["y"], s)
        pts.append(point(cal, py, unc, (px, py)))

    return {"groups": {
        "1 week μHM": {"points": pts, "countable": True, "bar": bar(uhm_c)},
        "Monolayer": {"points": [], "countable": False, "bar": bar(mono_c)},
    }}
