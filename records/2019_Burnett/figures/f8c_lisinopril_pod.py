"""Fig. 8C (journal_version.pdf p. 11): decay/rise ratio POD (µM, log axis) of 41 iPSC lines treated with
lisinopril, by rs1715386 genotype (major allele n=27, heterozygous n=12, minor allele n=2).

The panel is a raster image. The y axis is calibrated from its four major tick marks (10^2, 10^1, 10^0, 10^-1, the
printed labels) found as short dark runs left of the axis line. Markers are dark blobs right of the axis; a blob whose
area exceeds 1.4x the median single-marker area holds merged markers. A genotype column is countable only when every
one of its blobs is a single marker; otherwise it returns no points (countable: false).
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

DPI = 300
TICK_VALUES = [100.0, 10.0, 1.0, 0.1]  # printed labels, top to bottom
# genotype columns, in page x (pt), between the jittered column centres
COLUMNS = {"major allele": (242.0, 252.0), "heterozygous": (254.0, 268.0), "minor allele": (270.0, 285.0)}


def _runs(idx):
    out, cur = [], [idx[0]]
    for i in idx[1:]:
        if i == cur[-1] + 1:
            cur.append(i)
        else:
            out.append(cur)
            cur = [i]
    out.append(cur)
    return out


def read(fig):
    img, s = fig.render(DPI)
    grey = img.astype(int).mean(axis=2)
    dark = grey < 120
    # axis line: the column in the left half of the crop with the most dark pixels (rightmost such column)
    left_cols = dark[:, : img.shape[1] // 2].sum(axis=0)
    ax = int(np.where(left_cols == left_cols.max())[0][-1])
    # tick marks: rows with a dark run just left of the axis line
    rows = np.where(dark[:, ax - 10: ax - 2].sum(axis=1) >= 5)[0]
    ticks = [float(np.mean(r)) for r in _runs(list(rows))]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, found {len(ticks)}")
    marks = [(fig.to_page(0, py, s)[1], v) for py, v in zip(ticks, TICK_VALUES)]
    cal = calibrate(marks, log=True)
    unc = 0.6 / s + cal.residual / abs(cal.slope)  # pt

    m = dark.copy()
    m[:, : ax + 4] = False  # drop the axis line and tick marks
    found = blobs(m, min_area=30, max_area=3000)
    single = float(np.median([b["area"] for b in found]))
    groups = {}
    for label, (x0, x1) in COLUMNS.items():
        col = []
        for b in found:
            px, py = fig.to_page(b["x"], b["y"], s)
            if x0 <= px <= x1:
                col.append((b, px, py))
        countable = bool(col) and all(b["area"] <= 1.4 * single for b, _, _ in col)
        pts = [point(cal, py, unc, (px, py)) for b, px, py in sorted(col, key=lambda t: t[2])] if countable else []
        groups[label] = {"points": pts, "countable": countable}
    return {"groups": groups}
