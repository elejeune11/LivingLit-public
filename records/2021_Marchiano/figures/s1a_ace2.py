"""Fig. S1A, ACE2 sub-panel (mmc1.pdf p. 3): ACE2 RT-qPCR (%HK, HPRT1) during WTC11c hiPSC-CM differentiation.

The panel is part of a raster image (~250 dpi native), rendered here at 600 dpi. Each stage shows two open
circles (two independent experiments) over a blue bar (mean) with an SEM bar. Every circle stands alone, so the
points are found as the enclosed white interiors of the open circles. The y axis is calibrated from the tick
marks found in the pixels, whose labels read 0%, 5%, 10%, 15%, 20% from bottom to top. The bar mean and the
upper end of the SEM bar are read for CM only: the iPSC, ME and CP bar tops merge with the circles drawn on them.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 600
TICK_VALUES = [20, 15, 10, 5, 0]  # top to bottom, as printed (%)
LABELS = ["iPSC", "ME", "CP", "CM"]  # left to right, as printed


def _runs(idx):
    """Group consecutive integers into runs; return their centres."""
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return [float(np.mean(r)) for r in out], out


def read(fig):
    img, scale = fig.render(DPI)
    black = img.max(axis=2) < 110          # black ink (axis, outlines, circles), not the blue bars
    white = img.min(axis=2) > 200

    # y axis: the leftmost column that is black over most of the crop height
    h, w = black.shape
    axis_x = int(np.argmax(black.sum(axis=0) / h > 0.6))
    # y ticks: black pixels just left of the axis line
    tick_rows = [r for r in range(h) if black[r, axis_x - 14:axis_x - 2].sum() >= 8]
    tick_y, _ = _runs(tick_rows)
    if len(tick_y) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(tick_y)}")
    cal = calibrate(list(zip(tick_y, TICK_VALUES)))
    base_y = tick_y[-1]
    # x ticks: short black stubs just below the x axis line
    below = int(round(base_y)) + 4
    tick_cols = [c for c in range(axis_x + 6, w) if black[below:below + 3, c].sum() >= 3]
    tick_x, _ = _runs(tick_cols)
    if len(tick_x) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} x ticks, found {len(tick_x)}")
    half = (tick_x[1] - tick_x[0]) / 2

    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    # open circles: small, round, enclosed white regions inside the plot area
    circles = []
    for b in blobs(white, min_area=30, max_area=150):
        bw, bh = b["box"][2], b["box"][3]
        if not (6 <= bw <= 12 and 6 <= bh <= 12 and abs(bw - bh) <= 2):
            continue
        if b["x"] <= axis_x + 3 or b["y"] > base_y or b["y"] < tick_y[0] - 20:
            continue
        circles.append(b)

    groups = {}
    for label, tx in zip(LABELS, tick_x):
        mine = sorted((c for c in circles if abs(c["x"] - tx) < half), key=lambda c: (c["x"], c["y"]))
        if len(mine) != 2:
            raise ValueError(f"{label}: expected 2 circles (two independent experiments), found {len(mine)}")
        pts = [point(cal, c["y"], unc, fig.to_page(c["x"], c["y"], scale)) for c in mine]
        groups[label] = {"points": pts, "countable": True}

    # CM bar: top of the black outline (probed inside the bar, clear of whisker and circles),
    # and the error bar cap, probed either side of the circle drawn over it
    tx = tick_x[-1]
    lo_r, hi_r = int(tick_y[0]) - 20, int(base_y)
    bar_cols = [c for c in range(int(tx - half), int(tx + half)) if black[lo_r:hi_r, c].sum() > 0.6 * (hi_r - lo_r)]
    bx1 = max(bar_cols)
    probe = int(round(bx1 - 8))
    tops, _ = _runs([r for r in range(lo_r, hi_r) if black[r, probe]])
    bar_top = tops[0]
    mid = int(round(tx))
    cap_rows = sorted(set(r for c in (mid - 13, mid + 13) for r in range(lo_r, int(round(bar_top)) - 6) if black[r, c]))
    caps, _ = _runs(cap_rows)
    if len(caps) != 1:
        raise ValueError(f"expected one error bar cap above the CM bar, found {len(caps)}")
    mean = point(cal, bar_top, unc, (0, 0))
    err = point(cal, caps[0], unc, (0, 0))
    groups["CM"]["bar"] = {"mean": [mean["value"], mean["lo"], mean["hi"]],
                           "error": [err["value"], err["lo"], err["hi"]]}
    return {"groups": groups}
