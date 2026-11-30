"""Supplementary Fig. 2d (mmc1.pdf p. 4): DNA content normalized to day 0, days 0, 3, 10.

The panel is the right half of one embedded raster image. Each bar (mean, no error bars drawn) has five batch
dots coloured by batch 1-5 (legend inside the panel, batch 1 at the top). Every dot stands alone, so the dots
are counted.

- y axis: tick marks found as short dark rows left of the axis line; labels 0.0-2.5 in steps of 0.5
  (bottom to top) are raster text.
- bars: pairs of long vertical dark lines standing on the x axis; the bar top is the dark row between them,
  measured in columns clear of dots.
- dots: saturated-colour blobs. The legend dots are the leftmost blobs, stacked in one column; they give the
  batch colours, and each data dot is returned in batch order (index 0 = batch 1 ... index 4 = batch 5) by
  nearest legend colour.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

LABELS = ["Day 0", "Day 3", "Day 10"]            # x-axis labels, left to right
TICK_VALUES = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]     # y tick labels, bottom to top
DPI = 300
PX_UNC = 0.6


def _runs(idx):
    """Group sorted integer indices into runs of consecutive values; return each run's (start, end)."""
    out, start = [], None
    for i, v in enumerate(idx):
        if start is None:
            start = v
        if i == len(idx) - 1 or idx[i + 1] != v + 1:
            out.append((start, v))
            start = None
    return out


def read(fig):
    img, s = fig.render(DPI)
    h, w, _ = img.shape
    dark = dark_mask(img, 140)

    # y axis line: the darkest long column in the left quarter
    left = dark[:, : w // 4].sum(axis=0)
    axis_x = int(np.argmax(left))
    # x axis line: the longest dark row
    x_axis = float(np.where(dark.sum(axis=1) > 0.6 * w)[0].mean())

    # tick marks: rows with a short dark run just left of the y axis line
    tick_rows = [r for r in range(h) if dark[r, axis_x - 20: axis_x - 1].sum() >= 8]
    ticks = [(a + b) / 2 for a, b in _runs(tick_rows)]
    assert len(ticks) == len(TICK_VALUES), ticks
    ticks_page = [fig.to_page(0, t, s)[1] for t in sorted(ticks, reverse=True)]   # bottom first
    cal = calibrate(list(zip(ticks_page, TICK_VALUES)))
    unc = PX_UNC / s

    def widen(d):
        d["lo"] -= cal.residual
        d["hi"] += cal.residual
        return d

    # bars: vertical dark lines reaching the x axis, paired left/right
    ax = int(round(x_axis))
    cols = [c for c in range(axis_x + 3, w) if dark[ax - 60: ax - 2, c].all()]
    edges = [(a + b) / 2 for a, b in _runs(cols)]
    assert len(edges) == 2 * len(LABELS), edges
    bars = [(edges[2 * i], edges[2 * i + 1]) for i in range(len(LABELS))]

    # dots; the legend is the column of blobs at the smallest x
    sat = img.max(axis=2).astype(int) - img.min(axis=2).astype(int) > 50
    dots = blobs(sat, min_area=30, max_area=400)
    x_min = min(b["x"] for b in dots)
    legend = sorted([b for b in dots if abs(b["x"] - x_min) < 3], key=lambda b: b["y"])
    assert len(legend) == 5, legend
    legend_rgb = [img[int(round(b["y"])), int(round(b["x"]))].astype(int) for b in legend]
    data = [b for b in dots if b not in legend]

    groups = {}
    for label, (x0, x1) in zip(LABELS, bars):
        mine = [b for b in data if x0 < b["x"] < x1]
        by_batch = {}
        for b in mine:
            rgb = img[int(round(b["y"])), int(round(b["x"]))].astype(int)
            dist = [int(np.abs(rgb - c).max()) for c in legend_rgb]
            k = int(np.argmin(dist))
            assert dist[k] < 40 and k not in by_batch, (label, b, dist)
            by_batch[k] = b
        pts = []
        for k in sorted(by_batch):
            b = by_batch[k]
            px, py = fig.to_page(b["x"], b["y"], s)
            pts.append(widen(point(cal, py, unc, (px, py))))

        # bar top: centre of the lowest dark run above the axis, in columns clear of dots and legend
        top_rows = []
        for c in range(int(x0) + 4, int(x1) - 3):
            if any(abs(c - b["x"]) < 10 for b in mine + legend):
                continue
            rows = np.where(dark[: ax - 5, c])[0]
            if len(rows):
                top_rows.append(_runs(list(rows))[-1])
        top = float(np.median([(a + b) / 2 for a, b in top_rows]))
        py = fig.to_page(0, top, s)[1]
        m = widen(point(cal, py, unc, (0, py)))
        groups[label] = {"points": pts, "countable": True, "bar": {"mean": [m["value"], m["lo"], m["hi"]]}}
    return {"groups": groups}
