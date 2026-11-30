"""Fig. 4e of 2019_Hoang: capacity dimension vs time lag and correlation dimension vs embedding dimension,
Pre Stim (blue circles) and ON 2Hz (red triangles); curves of the average of 8 samples (legend of Fig. 4d).

Raster (embedded image, ~300 dpi native). Each series plots one marker per x value; these are the points of a
mean curve (one marker per time lag or embedding dimension), not one marker per sample. Points carry x.

Left plot (capacity): markers at time lags 2..50, ~6.9 px apart at 300 dpi and ~6-7 px across, so neighbours
touch; no fitted line. Each marker is read in the three render columns nearest its x: the vertical run of its
colour there, whose middle is the marker centre. A run is accepted only if its height is that of one whole
marker (blue and red overlap at small lags; a hidden or merged marker is not read).
Right plot (correlation): markers at embedding dimensions 1..20 over a fitted curve of the same colour (3 px
thick). The colour mask is opened with a 4 px disk to drop the line; each remaining blob must sit on an
integer dimension (one per dimension). Its centre is then measured on the unopened mask (opening shaves the
triangle apex): the run through the blob's centre columns. Where the fitted line touches the marker the run
is taller than one marker; the excess height / 2 is added to the interval.
Triangle positions are the middle of their vertical extent (box centre), not the triangle's centroid.
Axes are calibrated from outward tick marks in the raster (values as printed beside them).
"""
import cv2
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
COLOURS = {"pre": (0, 0, 255), "on": (255, 0, 0)}
COLOUR_TOL = 110
# render px of the crop (x0, y0, x1, y1); legend boxes excluded from marker search
PLOTS = {
    "capacity": {"box": (100, 0, 480, 342), "y": [1.0, 1.2, 1.4, 1.6, 1.8, 2.0], "x": [0, 10, 20, 30, 40, 50],
                 "xs": list(range(2, 51)), "legend": (325, 205, 480, 300)},
    "correlation": {"box": (575, 0, 980, 342), "y": [0.0, 0.5, 1.0, 1.5, 2.0], "x": [0, 5, 10, 15, 20],
                    "xs": list(range(1, 21)), "legend": (790, 195, 980, 300)},
}
SINGLE_H = {"pre": (5, 8), "on": (5, 8)}   # one whole marker's vertical extent, px at 300 dpi
MARKER_H = 6.5                             # typical height used for the excess-height widening

LABELS = {
    "F4e_capacity/pre": ("capacity", "pre"),
    "F4e_capacity/on": ("capacity", "on"),
    "F4e_correlation/pre": ("correlation", "pre"),
    "F4e_correlation/on": ("correlation", "on"),
}


def _runs(flags):
    out, start = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def _longest(a):
    best = cur = 0
    for f in a:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best


def _axes(dark, yvals, xvals):
    """Left axis column and bottom axis row (longest dark lines), and calibrations from their outward ticks."""
    h, w = dark.shape
    vl = [_longest(dark[:, c]) for c in range(w)]
    ax_c = int(np.argmax(vl))
    while ax_c > 0 and vl[ax_c - 1] >= 0.9 * vl[ax_c]:
        ax_c -= 1
    hl = [_longest(dark[r, :]) for r in range(h)]
    ax_r = int(np.argmax(hl))
    while ax_r + 1 < h and hl[ax_r + 1] >= 0.9 * hl[ax_r]:
        ax_r += 1
    rows = np.where(dark[:, ax_c])[0]
    ytick = dark[:, ax_c - 6:ax_c - 2].any(axis=1)
    ys = [(a + b) / 2 for a, b in _runs(ytick) if rows.min() - 3 <= a <= ax_r + 3]
    cols = np.where(dark[ax_r - 2, :] | dark[ax_r, :])[0]
    xtick = dark[ax_r + 3:ax_r + 6, :].any(axis=0)
    xs = [(a + b) / 2 for a, b in _runs(xtick) if ax_c - 3 <= a and b - a <= 5 and a <= cols.max() + 3]
    if len(ys) != len(yvals) or len(xs) != len(xvals):
        raise ValueError(f"tick count mismatch: y {len(ys)} vs {len(yvals)}, x {len(xs)} vs {len(xvals)}")
    return ax_c, ax_r, calibrate(list(zip(ys, sorted(yvals, reverse=True)))), calibrate(list(zip(xs, sorted(xvals))))


def _px_of(cal, v):
    return (v - cal.intercept) / cal.slope


def _run_at(mask, cx, cy=None):
    """Vertical runs of the mask over the three columns nearest cx; the one containing cy (or all)."""
    c = int(round(cx))
    col = mask[:, c - 1:c + 2].any(axis=1)
    runs = _runs(col)
    if cy is None:
        return runs
    return [r for r in runs if r[0] - 1 <= cy <= r[1] + 1]


def read(fig):
    img, scale = fig.render(DPI)
    unc0 = RASTER_UNCERTAINTY_PX_300DPI * (scale * 72 / DPI)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (4, 4))
    found = {}
    for plot, p in PLOTS.items():
        x0, y0, x1, y1 = p["box"]
        sub = img[y0:y1, x0:x1]
        ax_c, ax_r, ycal, xcal = _axes(dark_mask(sub), p["y"], p["x"])
        unc_y = unc0 + ycal.residual / abs(ycal.slope)
        lx0, ly0, lx1, ly1 = (v - o for v, o in zip(p["legend"], (x0, y0, x0, y0)))
        for ser, rgb in COLOURS.items():
            m = colour_mask(sub, rgb, COLOUR_TOL)
            m[:, :ax_c + 2] = False
            m[ax_r - 1:, :] = False
            m[max(ly0, 0):ly1, max(lx0, 0):lx1] = False
            pts, ok = [], True
            if plot == "capacity":
                for xv in p["xs"]:
                    cx = _px_of(xcal, xv)
                    runs = _run_at(m, cx)
                    single = [r for r in runs if SINGLE_H[ser][0] <= r[1] - r[0] + 1 <= SINGLE_H[ser][1]]
                    if len(runs) != 1 or len(single) != 1:
                        ok = False
                        continue
                    cy = (single[0][0] + single[0][1]) / 2
                    pts.append(point(ycal, cy, unc_y, fig.to_page(cx + x0, cy + y0, scale), x=xv))
            else:
                opened = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, kernel)
                bl = blobs(opened, min_area=10)
                by_x = {}
                for b in bl:
                    xv = xcal.value(b["x"])
                    k = int(round(xv))
                    if abs(xv - k) > 0.2 or k not in p["xs"] or k in by_x:
                        ok = False
                        continue
                    by_x[k] = b
                if sorted(by_x) != p["xs"] or len(bl) != len(p["xs"]):
                    ok = False
                for xv in sorted(by_x):
                    b = by_x[xv]
                    cx = b["box"][0] + b["box"][2] / 2
                    runs = _run_at(m, cx, b["y"])
                    if len(runs) != 1:
                        ok = False
                        continue
                    a, z = runs[0]
                    cy = (a + z) / 2
                    extra = max(0.0, (z - a + 1) - MARKER_H) / 2
                    pts.append(point(ycal, cy, unc_y + extra, fig.to_page(cx + x0, cy + y0, scale), x=xv))
            found[(plot, ser)] = {"points": pts, "countable": ok}
    groups = {}
    for label, key in LABELS.items():
        g = found[key]
        groups[label] = {"points": list(g["points"]), "countable": True, "bar": {}} if g["countable"] else \
            {"points": [], "countable": False, "bar": {}}
    return {"groups": groups}
