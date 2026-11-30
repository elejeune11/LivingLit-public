"""Fig. S10 (mmc5.docx, embedded image word/media/image2.png): force [mN] by EB location in the EHT.

Scatter of individual EHTs (filled black disks) with mean (long line) and SEM (short cap) per
group; legend: "Analysis was carried out for 2 batches, n=26. Scatter blot shows mean±SEM."

Raster read. The crop (figures.yaml) is in pixels of the embedded image; PyMuPDF renders the
.docx without its images, so the image is taken from the archive in memory (_util.docx_image).
- y axis: the four tick marks left of the y axis, labelled 0.3, 0.2, 0.1, 0.0 top to bottom,
  located by darkness-weighted row centre; linear fit.
- markers: dark mask opened with a disk smaller than a marker and wider than a line, so the
  mean and SEM lines drawn over markers drop out; each component is one marker unless its area
  is a multiple of the single-marker area, in which case equal disks are fitted to it.
- groups: each marker goes to the nearest x-axis tick (Center, Close to post).
- mean and SEM: long horizontal segments per group (mean line, longer; SEM cap, shorter and
  above), row centre taken at segment ends that no marker covers.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, point
from _util import darkness, docx_image, fit_disks, weighted_centre

IMAGE = "word/media/image2.png"
TICK_VALUES = [0.3, 0.2, 0.1, 0.0]  # y tick labels as printed, top to bottom
GROUPS = ["Center", "Close to post"]  # x tick labels as printed, left to right
SPLIT_UNCERTAINTY_PX = 1.5  # extra for a marker separated from one it overlaps


def _runs(idx):
    """Consecutive integer runs in a sorted index array."""
    out, cur = [], [int(idx[0])]
    for i in idx[1:]:
        if i == cur[-1] + 1:
            cur.append(int(i))
        else:
            out.append(cur)
            cur = [int(i)]
    out.append(cur)
    return out


def read(fig):
    import cv2
    x0c, y0c = fig.crop[0], fig.crop[1]
    img = docx_image(fig.pdf, IMAGE, fig.crop)
    d = darkness(img)
    m = d > 0.5
    h, w = m.shape

    # axes
    ax = int(np.argmax(m.sum(axis=0)))  # y-axis column
    while m[:, ax - 1].sum() > 0.8 * m[:, ax].sum():
        ax -= 1  # leftmost column of the axis line
    tick_rows = np.where(m[:, ax - 5:ax].all(axis=1))[0]
    ticks = []
    for run in _runs(tick_rows):
        r0, r1 = run[0] - 2, run[-1] + 3
        ticks.append(r0 + weighted_centre(d[r0:r1, ax - 5:ax], axis=0))
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}")
    cal = calibrate([(y, v) for y, v in zip(sorted(ticks), TICK_VALUES)])
    base = int(round(max(ticks)))  # x-axis row
    misfit_px = cal.residual / abs(cal.slope)

    xt_cols = np.where(m[base + 2:base + 6, ax + 5:].all(axis=0))[0] + ax + 5
    xticks = [float(np.mean(r)) for r in _runs(xt_cols)]
    if len(xticks) != len(GROUPS):
        raise ValueError(f"expected {len(GROUPS)} x ticks, found {len(xticks)}")

    # markers
    plot = m.copy()
    plot[base - 3:, :] = False
    plot[:, :ax + 4] = False
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    op = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_OPEN, k)
    n, lab, st, _ = cv2.connectedComponentsWithStats(op, connectivity=8)
    areas = [int(st[i, cv2.CC_STAT_AREA]) for i in range(1, n)]
    single = float(np.median(areas))
    radius = float(np.sqrt(single / np.pi))
    found = []  # (x, y, uncertainty px)
    for i in range(1, n):
        bx, by, bw, bh, a = (int(v) for v in st[i])
        blob = lab[by:by + bh, bx:bx + bw] == i
        kk = int(round(a / single))
        if kk <= 1:
            wgt = d[by:by + bh, bx:bx + bw] * blob
            ys, xs = np.mgrid[0:bh, 0:bw]
            found.append((bx + float((wgt * xs).sum() / wgt.sum()), by + float((wgt * ys).sum() / wgt.sum()),
                          RASTER_UNCERTAINTY_PX_300DPI))
        else:
            for cx, cy in fit_disks(blob, kk, radius):
                found.append((bx + cx, by + cy, RASTER_UNCERTAINTY_PX_300DPI + SPLIT_UNCERTAINTY_PX))

    # mean lines and SEM caps
    hk = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1))
    hl = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_OPEN, hk)
    hn, hlab, hst, _ = cv2.connectedComponentsWithStats(hl, connectivity=8)
    segs = [tuple(int(v) for v in hst[i][:4]) for i in range(1, hn)]

    def seg_row(sx, sy, sw, sh):
        """Row centre of a horizontal segment from its end columns that no marker covers."""
        vals = []
        for c0, c1 in ((sx, sx + 5), (sx + sw - 5, sx + sw)):
            if any(abs(fx - (c0 + c1) / 2) < radius + 4 and abs(fy - sy) < radius + 4 for fx, fy, _ in found):
                continue
            r0, r1 = sy - 2, sy + sh + 2
            vals.append(r0 + weighted_centre(d[r0:r1, c0:c1], axis=0))
        if not vals:
            raise ValueError("segment ends all covered by markers")
        return float(np.mean(vals)), (max(vals) - min(vals)) / 2

    groups = {}
    for gi, label in enumerate(GROUPS):
        pts = [(fx, fy, u) for fx, fy, u in found
               if int(np.argmin([abs(fx - t) for t in xticks])) == gi]
        pts.sort(key=lambda p: (p[1], p[0]))
        mine = sorted((s for s in segs if s[0] <= xticks[gi] <= s[0] + s[2]), key=lambda s: -s[2])
        if len(mine) < 2:
            raise ValueError(f"{label}: mean line and SEM cap not both found")
        mean_seg, cap_seg = mine[0], mine[1]
        my, mspread = seg_row(*mean_seg)
        cy, cspread = seg_row(*cap_seg)
        mean = point(cal, my, RASTER_UNCERTAINTY_PX_300DPI + misfit_px + mspread, (0, 0))
        cap = point(cal, cy, RASTER_UNCERTAINTY_PX_300DPI + misfit_px + cspread, (0, 0))
        groups[label] = {
            "points": [point(cal, fy, u + misfit_px, (x0c + fx, y0c + fy)) for fx, fy, u in pts],
            "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]],
                    "error": [cap["value"], cap["lo"], cap["hi"]]},
        }
    return {"groups": groups}
