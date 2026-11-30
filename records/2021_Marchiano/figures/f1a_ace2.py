"""Fig. 1A (main.pdf p. 3): ACE2 FPKM during RUES2 hESC-CM differentiation.

The panel is part of a raster image (~300 dpi native). Each stage shows two open circles
(two independent experiments) over a bar (mean) with an SEM bar; only CM has a visible bar.
Points are found as the white interiors of the open circles (each circle stands alone);
the y axis is calibrated from the tick marks found in the pixels, whose labels read
0, 2, 4, 6, 8, 10 FPKM from bottom to top.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
TICK_VALUES = [10, 8, 6, 4, 2, 0]  # top to bottom, as printed
LABELS = ["ESC", "ME", "CP", "CM"]  # left to right, as printed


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
    gray = img.astype(int).mean(axis=2)
    black = img.max(axis=2) < 110          # black ink (axis, outlines, circles), not the magenta bar
    white = img.min(axis=2) > 200

    # y axis: the leftmost column that is black over most of the plot height
    h, w = black.shape
    col_frac = black.sum(axis=0) / h
    axis_x = int(np.argmax(col_frac > 0.6))
    # y ticks: black pixels just left of the axis line
    tick_rows = [r for r in range(h) if black[r, axis_x - 7:axis_x - 1].sum() >= 4]
    tick_y, _ = _runs(tick_rows)
    if len(tick_y) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(tick_y)}")
    cal = calibrate(list(zip(tick_y, TICK_VALUES)))
    base_y = tick_y[-1]
    # x ticks: short black stubs just below the x axis line
    below = int(round(base_y)) + 4
    tick_cols = [c for c in range(axis_x + 3, w) if black[below:below + 6, c].sum() >= 5]
    tick_x, _ = _runs(tick_cols)
    if len(tick_x) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} x ticks, found {len(tick_x)}")
    half = (tick_x[1] - tick_x[0]) / 2

    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    # open circles: small, round, enclosed white regions inside the plot area
    circles = []
    for b in blobs(white, min_area=30, max_area=150):
        bw, bh = b["box"][2], b["box"][3]
        if not (6 <= bw <= 13 and 6 <= bh <= 13 and abs(bw - bh) <= 2):
            continue
        if b["x"] <= axis_x + 3 or b["y"] > base_y + 2 or b["y"] < tick_y[0] - 15:
            continue
        circles.append(b)

    groups = {}
    for label, tx in zip(LABELS, tick_x):
        mine = sorted((c for c in circles if abs(c["x"] - tx) < half), key=lambda c: (c["x"], c["y"]))
        pts = [point(cal, c["y"], unc, fig.to_page(c["x"], c["y"], scale)) for c in mine]
        groups[label] = {"points": pts, "countable": True}

    # CM bar: top of the black outline, and the error bar cap above it, in the columns beside the cap's circle
    tx = tick_x[-1]
    bar_cols = [c for c in range(int(tx - half), int(tx + half)) if (gray[:, c] < 160).sum() > 0.4 * (base_y - tick_y[0])]
    bx0, bx1 = min(bar_cols), max(bar_cols)
    probe = int(round(bx1 - 4))  # inside the bar, clear of the central whisker and the circles
    top_rows = [r for r in range(int(tick_y[0]) - 10, int(base_y)) if black[r, probe]]
    tops, runs = _runs(top_rows)
    bar_top = tops[0]
    mid = int(round(tx))
    cap_cols = [mid - 8, mid + 8]  # either side of the circle drawn over the cap
    cap_rows = sorted(set(r for c in cap_cols for r in range(int(tick_y[0]) - 10, int(round(bar_top)) - 3) if black[r, c]))
    caps, _ = _runs(cap_rows)
    if len(caps) != 1:
        raise ValueError(f"expected one error bar cap above the CM bar, found {len(caps)}")
    mean = point(cal, bar_top, unc, (0, 0))
    err = point(cal, caps[0], unc, (0, 0))
    groups["CM"]["bar"] = {"mean": [mean["value"], mean["lo"], mean["hi"]],
                           "error": [err["value"], err["lo"], err["hi"]]}
    return {"groups": groups}
