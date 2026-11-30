"""Supplementary Fig. S1C: number of Oct3/4-positive cells in 25 fields (raster image, ~150 dpi native).

Crop covers both S1C graphs. Upper graph (0-4000 axis): iPS 1e4, Dina(-), 37C DMEM column (d37dmem), six markers
that each stand alone. Lower graph (0-15 axis): iPS 0, Dina(-), 37C DMEM column (g0); its markers at the same
count are drawn side by side and touch, so that column is checked for stand-alone markers and is not counted when
any blob is wider than one marker.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
# page-point windows inside the crop (x0, top, x1, bottom)
UPPER = (362, 226, 555, 328)          # upper graph, axis + tick labels
LOWER = (352, 388, 555, 494)          # lower graph
UPPER_TICKS = [4000, 3000, 2000, 1000, 0]   # tick labels as printed, top to bottom
D37_X = (520, 530)                    # page x window of the iPS 1e4 37C DMEM column (upper)
G0_X = (393, 401)                     # page x window of the iPS 0 column (lower)


def _sub(img, scale, crop, win):
    x0 = int(round((win[0] - crop[0]) * scale)); y0 = int(round((win[1] - crop[1]) * scale))
    x1 = int(round((win[2] - crop[0]) * scale)); y1 = int(round((win[3] - crop[1]) * scale))
    return img[y0:y1, x0:x1].astype(int).mean(axis=2), x0, y0


def _axes(g):
    """y-axis column (longest non-white run) and x-axis row."""
    m = g < 230
    ax = int(np.argmax(m.sum(axis=0)))
    xa = int(np.argmax(m.sum(axis=1)))
    return m, ax, xa


def _tick_rows(m, ax):
    """Centres of the short tick strokes just left of the y axis."""
    rows = np.where(m[:, ax - 6:ax - 2].sum(axis=1) >= 2)[0]
    groups, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 1:
            cur.append(r)
        else:
            groups.append(cur); cur = [r]
    groups.append(cur)
    return [float(np.mean(gp)) for gp in groups]


def read(fig):
    img, scale = fig.render(DPI)
    crop = fig.crop
    unc_px = RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72)

    # upper graph: calibrate and read d37dmem
    g, sx, sy = _sub(img, scale, crop, UPPER)
    m, ax, xa = _axes(g)
    ticks = _tick_rows(m, ax)
    if len(ticks) != len(UPPER_TICKS):
        raise ValueError(f"upper graph: expected {len(UPPER_TICKS)} ticks, found {len(ticks)}")
    cal = calibrate([(t, v) for t, v in zip(ticks, UPPER_TICKS)])
    unc = unc_px + cal.residual / abs(cal.slope)
    mm = g < 200
    mm[:, :ax + 4] = False
    mm[xa - 3:, :] = False
    bs = blobs(mm, min_area=20, max_area=2000)
    pts = []
    for b in sorted(bs, key=lambda b: b["y"]):
        px, py = fig.to_page(b["x"] + sx, b["y"] + sy, scale)
        if D37_X[0] <= px <= D37_X[1]:
            pts.append(point(cal, b["y"], unc, (px, py)))
    widths = [b["box"][2] for b in bs]
    single = float(np.median(widths))
    d37_alone = all(b["box"][2] <= 1.5 * single and b["box"][3] <= 1.5 * single for b in bs
                    if D37_X[0] <= fig.to_page(b["x"] + sx, 0, scale)[0] <= D37_X[1])

    # lower graph: are the iPS 0 markers each alone?
    g2, lx, ly = _sub(img, scale, crop, LOWER)
    m2, ax2, xa2 = _axes(g2)
    mm2 = g2 < 200
    mm2[:, :ax2 + 4] = False
    mm2[xa2 - 3:, :] = False
    col = [b for b in blobs(mm2, min_area=20, max_area=2000)
           if G0_X[0] <= fig.to_page(b["x"] + lx, 0, scale)[0] <= G0_X[1]]
    g0_alone = bool(col) and all(b["box"][2] <= 1.5 * single for b in col)

    groups = {"iPS 1e4 Dina(-) 37C DMEM": {"points": pts if d37_alone else [], "countable": d37_alone}}
    groups["iPS 0 Dina(-) 37C DMEM"] = {"points": [], "countable": g0_alone}
    if g0_alone:  # not the case in this figure; kept so the decision stays with the pixels
        raise ValueError("iPS 0 markers stand alone: calibrate the lower graph and read them")
    return {"groups": groups}
