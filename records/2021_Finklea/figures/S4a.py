"""Supplementary Fig. 4a (mmc1.pdf p. 6): cTnT-positive cells (%) on day 10, MS against EB, five batches each.

The figure is one embedded raster image; the crop holds panel a only. Each group is an open bar (mean, no error
bar drawn) with five batch dots in distinct colours. Each group uses its own five colours (MS: orange, blue,
purple, red, green; EB: pink, brown, yellow, grey, cyan), so the batch cannot be matched across groups and the
points are returned top to bottom.

- y axis: the darkest long column at the left; tick marks are short dark rows just left of it; labels 0-100 in
  steps of 20 (bottom to top) are raster text.
- bars: long vertical dark lines standing on the x axis, paired left/right; the bar top is the lowest dark run
  above the axis between the edges, in columns clear of dots.
- dots: saturated-colour blobs, plus one mid-grey blob (the EB grey batch), each of dot size. A dot whose
  bounding box is the full dot diameter is centred on its box; a dot cut by a neighbour gets its colour centroid
  with the cut-off half-width added to its uncertainty; a dot cut by the x axis line (its bottom hidden) is
  centred one radius below its top edge, with the hidden part added to its uncertainty.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

LABELS = ["MS", "EB"]                           # x-axis labels, left to right
TICK_VALUES = [0, 20, 40, 60, 80, 100]          # y tick labels, bottom to top
DPI = 300
PX_UNC = 0.6
DOT_AREA = (100, 260)                           # pixel area range of one dot at 300 dpi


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

    # y axis line: the darkest long column in the left third
    axis_x = int(np.argmax(dark[:, : w // 3].sum(axis=0)))
    # x axis line: the rows dark across most of the width
    axis_rows = np.where(dark.sum(axis=1) > 0.6 * w)[0]
    ax_top = int(axis_rows.min())

    # tick marks: rows with a short dark run just left of the y axis line
    tick_rows = [r for r in range(h) if dark[r, axis_x - 20: axis_x - 3].sum() >= 8]
    ticks = [(a + b) / 2 for a, b in _runs(tick_rows)]
    assert len(ticks) == len(TICK_VALUES), ticks
    ticks_page = [fig.to_page(0, t, s)[1] for t in sorted(ticks, reverse=True)]   # bottom first
    cal = calibrate(list(zip(ticks_page, TICK_VALUES)))

    def widen(d):
        d["lo"] -= cal.residual
        d["hi"] += cal.residual
        return d

    # bars: vertical dark lines reaching the x axis, paired left/right
    cols = [c for c in range(axis_x + 5, w) if dark[ax_top - 60: ax_top - 1, c].all()]
    edges = [(a + b) / 2 for a, b in _runs(cols)]
    assert len(edges) == 2 * len(LABELS), edges
    bars = [(edges[2 * i], edges[2 * i + 1]) for i in range(len(LABELS))]

    # dots: saturated blobs and mid-grey blobs of dot size
    sat = img.max(axis=2).astype(int) - img.min(axis=2).astype(int) > 50
    mean = img.mean(axis=2)
    grey = (np.abs(img.astype(int) - mean[..., None]).max(axis=2) < 12) & (mean > 120) & (mean < 210)
    dots = blobs(sat, *DOT_AREA) + [b for b in blobs(grey, *DOT_AREA) if abs(b["box"][2] - b["box"][3]) <= 2]
    diam = max(b["box"][3] for b in dots)

    groups = {}
    for label, (x0, x1) in zip(LABELS, bars):
        mine = sorted((b for b in dots if x0 < b["x"] < x1), key=lambda b: b["y"])
        pts = []
        for b in mine:
            bx, by, bw, bh = b["box"]
            extra = 0.0
            if bh >= diam - 0.5:
                cy = by + (bh - 1) / 2
            elif by + bh >= ax_top - 1:          # bottom hidden by the x axis line
                cy = by + (diam - 1) / 2
                extra = (diam - bh) / 2
            else:                                 # cut by a neighbouring dot
                cy = b["y"]
                extra = (diam - bh) / 2
            px, py = fig.to_page(b["x"], cy, s)
            pts.append(widen(point(cal, py, (PX_UNC + extra) / s, (px, py))))

        # bar top: lowest dark run above the axis between the edges, in columns clear of dots
        centres = []
        for c in range(int(x0) + 4, int(x1) - 3):
            if any(abs(c - b["x"]) < diam for b in mine):
                continue
            rows = np.where(dark[: ax_top - 3, c])[0]
            if len(rows):
                a, z = _runs(list(rows))[-1]
                centres.append((a + z) / 2)
        top = float(np.median(centres))
        py = fig.to_page(0, top, s)[1]
        m = widen(point(cal, py, PX_UNC / s, (0, py)))
        groups[label] = {"points": pts, "countable": True, "bar": {"mean": [m["value"], m["lo"], m["hi"]]}}
    return {"groups": groups}
