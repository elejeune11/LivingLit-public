"""Supplementary Fig. 1f of 2021_Miki: TNNI1 mRNA (relative expression) against EmGFP intensity (left, green) and
TNNI3 mRNA against mCherry intensity (right, orange). Each dot is the mean of one of the 12 samples named in the
legend (d0 hiPSCs, d3-NT, d6-NT, d8-NT, d10-NT, d10-DMSO, d10-T112, d16-NT, d16-DMSO, d16-T112, d16-T623,
d16-Combo); a dashed regression line is drawn over them.

The supplementary page is one embedded raster image (about 200 dpi), so the crop is rendered at 300 dpi and the
markers are found as colour blobs. Raster points are readable only when every marker stands alone (02-audit,
Reading figures). This script tests that rule for each panel: the blobs of one colour must number 12 (one per
sample) and each must have the area of a single disc (within 15 % of the median area). Neither panel passes:
- TNNI1: 11 single-disc blobs. Two samples (d0 and d3, both at zero intensity and near-zero expression) are drawn
  at the origin as one disc, so one marker is hidden.
- TNNI3: 9 blobs, 3 of them about twice the single-disc area (the pair at zero intensity, the pair near 600 A.U.
  at 4.7-4.9, and the pair near 760 A.U. at 1.0-1.3): the touching markers do not stand alone.
Both groups are therefore returned as not countable with no points, and there is no bar or error bar to read. The
script fails if the blob evidence changes (a different count or merged-blob pattern), so a rerun on a changed
source is noticed rather than silently returning the same verdict.
"""
import numpy as np

from livinglit.figures.source import blobs, colour_mask

DPI = 300
N_SAMPLES = 12
PANELS = {  # label: (marker colour, which half of the crop)
    "tnni1: samples": ((72, 184, 56), 0),
    "tnni3: samples": ((232, 104, 24), 1),
}
EXPECTED = {"tnni1: samples": (11, 0), "tnni3: samples": (9, 3)}  # (blobs, merged blobs) found when written


def _panel_blobs(img, rgb, half):
    w = img.shape[1]
    found = blobs(colour_mask(img, rgb, 60), 10)
    return [b for b in found if (b["x"] >= w / 2) == bool(half)]


def read(fig):
    img, _ = fig.render(DPI)
    groups = {}
    for label, (rgb, half) in PANELS.items():
        found = _panel_blobs(img, rgb, half)
        if not found:
            raise ValueError(f"{label}: no markers found")
        areas = np.array([b["area"] for b in found], float)
        single = float(np.median(areas))
        merged = int(np.sum(areas > 1.15 * single))
        stands_alone = len(found) == N_SAMPLES and merged == 0
        if (len(found), merged) != EXPECTED[label] or stands_alone:
            raise ValueError(f"{label}: {len(found)} blobs, {merged} merged (areas {areas.tolist()}); "
                             f"expected {EXPECTED[label]}: the source or the rendering changed, reread the panel")
        groups[label] = {"points": [], "countable": False}
    return {"groups": groups}
