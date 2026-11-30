"""Fig. S1D (mmc1.pdf p. 3): ACE2 RT-qPCR (%HK, HPRT1) in H9 hESC-derived LM-SMCs and NC-SMCs.

The panel is part of a raster image (~250 dpi native), rendered here at 600 dpi. Each group shows open circles
(one per differentiation batch) over a bar (mean) with an SEM bar. Every circle stands alone, so the points are
found as the enclosed white interiors of the open circles. The y axis is calibrated from the tick marks found in
the pixels, whose labels read 0.00%, 0.05%, 0.10%, 0.15%, 0.20%, 0.25% from bottom to top. The bar mean is the
top edge of each bar and the error is the cap of its SEM bar, each probed at two columns clear of the circles and
the whisker; the two probes must agree.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 600
TICK_VALUES = [0.25, 0.20, 0.15, 0.10, 0.05, 0.00]  # top to bottom, as printed (%)
LABELS = ["LM-SMCs", "NC-SMCs"]  # left to right, as printed
CAP_PROBE = 20   # px either side of the bar centre for the SEM cap
BAR_PROBE = 45   # px either side of the bar centre for the bar top edge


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


def _first_run(mask, col, lo, hi):
    rows = [r for r in range(lo, hi) if mask[r, col]]
    centres, _ = _runs(rows)
    return centres[0] if centres else None


def read(fig):
    img, scale = fig.render(DPI)
    black = img.max(axis=2) < 110          # black ink (axis, ticks, circle rings)
    dark = img.max(axis=2) < 150           # bar outlines and caps (the tan bar's edge is dark brown, not black)
    white = img.min(axis=2) > 200

    h, w = black.shape
    axis_x = int(np.argmax(black.sum(axis=0) / h > 0.6))
    tick_rows = [r for r in range(h) if black[r, axis_x - 20:axis_x - 2].sum() >= 8]
    tick_y, _ = _runs(tick_rows)
    if len(tick_y) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(tick_y)}")
    cal = calibrate(list(zip(tick_y, TICK_VALUES)))
    base_y = tick_y[-1]
    # x ticks: short black stubs just below the x axis line
    below = int(round(base_y)) + 6
    tick_cols = [c for c in range(axis_x + 6, w) if black[below:below + 4, c].sum() >= 4]
    tick_x, _ = _runs(tick_cols)
    if len(tick_x) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} x ticks, found {len(tick_x)}")
    half = (tick_x[1] - tick_x[0]) / 2

    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    circles = []
    for b in blobs(white, min_area=80, max_area=250):
        bw, bh = b["box"][2], b["box"][3]
        if not (10 <= bw <= 18 and 10 <= bh <= 16 and abs(bw - bh) <= 4):
            continue
        if b["x"] <= axis_x + 3 or b["y"] > base_y or b["y"] < tick_y[0]:
            continue
        circles.append(b)

    lo_r, hi_r = int(tick_y[0]) + 5, int(base_y) - 5
    groups = {}
    for label, tx in zip(LABELS, tick_x):
        mine = sorted((c for c in circles if abs(c["x"] - tx) < half), key=lambda c: (c["x"], c["y"]))
        pts = [point(cal, c["y"], unc, fig.to_page(c["x"], c["y"], scale)) for c in mine]
        cx = int(round(tx))
        tops = [_first_run(dark, cx + d, lo_r, hi_r) for d in (-BAR_PROBE, BAR_PROBE)]
        if None in tops or abs(tops[0] - tops[1]) > 2:
            raise ValueError(f"{label}: bar top probes disagree: {tops}")
        bar_top = float(np.mean(tops))
        caps = [_first_run(dark, cx + d, lo_r, int(bar_top) - 6) for d in (-CAP_PROBE, CAP_PROBE)]
        if None in caps or abs(caps[0] - caps[1]) > 2:
            raise ValueError(f"{label}: error bar cap probes disagree: {caps}")
        mean = point(cal, bar_top, unc, (0, 0))
        err = point(cal, float(np.mean(caps)), unc, (0, 0))
        groups[label] = {"points": pts, "countable": True,
                         "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]],
                                 "error": [err["value"], err["lo"], err["hi"]]}}
    return {"groups": groups}
