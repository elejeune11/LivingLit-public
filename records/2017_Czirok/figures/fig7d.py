"""Fig. 7d of 2017_Czirok: scatter of -div u (convergence-derived contractility, y) against MLC2a
(myosin IIa immunofluorescence, x) for non-overlapping image tiles of two samples (red and green markers).

Raster panel (embedded image, ~300 dpi). The axis frame and inward tick marks are light grey; tick labels are
part of the image (no text layer), so the tick values are assigned in order from the printed labels:
y ticks 0, 0.5, ..., 3 (bottom to top), x ticks 20, 40, 60, 80, 100 (left to right; the left frame edge carries
no label). Markers are separate red and green dots, each standing alone, found with colour masks.

Each tile gives one point per item: for F7_contractility the value is -div u and x is the tile's MLC2a reading;
for F7_myosin the value is MLC2a and x is the tile's -div u reading. Points keep the same index in both, so the
pairs stay together.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask

DPI = 300
Y_TICKS = [0, 0.5, 1, 1.5, 2, 2.5, 3]
X_TICKS = [20, 40, 60, 80, 100]
COLOURS = {"red": (255, 0, 0), "green": (0, 255, 0)}


def _grey(img):
    r = img.astype(int)
    d = 255 - r.mean(axis=2)
    d[(r.max(axis=2) - r.min(axis=2)) > 40] = 0  # coloured markers are not axis ink
    return d


def _peaks(profile, thresh):
    """Weighted centres of runs of the profile above thresh."""
    out, run = [], []
    for i, v in enumerate(profile):
        if v > thresh:
            run.append(i)
        elif run:
            w = profile[run]
            out.append(float(np.dot(run, w) / w.sum()))
            run = []
    if run:
        w = profile[run]
        out.append(float(np.dot(run, w) / w.sum()))
    return out


def _frame(d):
    m = d > 40
    cols = np.where(m.sum(axis=0) > 0.6 * m.shape[0])[0]
    rows = np.where(m.sum(axis=1) > 0.6 * m.shape[1])[0]
    left = cols[cols < m.shape[1] / 2]
    right = cols[cols > m.shape[1] / 2]
    top = rows[rows < m.shape[0] / 2]
    bottom = rows[rows > m.shape[0] / 2]
    return left.mean(), right.mean(), top.mean(), bottom.mean()


def read(fig):
    img, scale = fig.render(DPI)
    d = _grey(img)
    left, right, top, bottom = _frame(d)
    # y ticks: inward marks just right of the left frame line (rows), between top and bottom
    li = int(round(left))
    yprof = d[:, li + 4:li + 13].sum(axis=1)
    ypk = [p for p in _peaks(yprof, 300) if top - 3 <= p <= bottom + 3]
    # x ticks: inward marks just above the bottom frame line (columns), right of the left frame
    bi = int(round(bottom))
    xprof = d[bi - 13:bi - 4, :].sum(axis=0)
    xpk = [p for p in _peaks(xprof, 300) if left + 5 < p <= right + 3]
    if len(ypk) != len(Y_TICKS) or len(xpk) != len(X_TICKS):
        raise ValueError(f"tick marks found: y {len(ypk)}, x {len(xpk)}")
    ycal = calibrate(list(zip(sorted(ypk, reverse=True), Y_TICKS)))
    xcal = calibrate(list(zip(sorted(xpk), X_TICKS)))
    uy = RASTER_UNCERTAINTY_PX_300DPI + ycal.residual / abs(ycal.slope)
    ux = RASTER_UNCERTAINTY_PX_300DPI + xcal.residual / abs(xcal.slope)

    groups = {}
    for name, rgb in COLOURS.items():
        found = blobs(colour_mask(img, rgb, tol=90), min_area=8, max_area=200)
        found = [b for b in found if left < b["x"] < right + 3 and top - 3 < b["y"] < bottom + 3]
        found.sort(key=lambda b: (b["x"], b["y"]))
        contr, myo = [], []
        for b in found:
            at = fig.to_page(b["x"], b["y"], scale)
            xv = float(f"{xcal.value(b['x']):.6g}")
            yv = float(f"{ycal.value(b['y']):.6g}")
            ylo, yhi = ycal.interval(b["y"], uy)
            xlo, xhi = xcal.interval(b["x"], ux)
            contr.append({"value": yv, "lo": min(ylo, yv), "hi": max(yhi, yv), "at": list(at), "x": xv})
            myo.append({"value": xv, "lo": min(xlo, xv), "hi": max(xhi, xv), "at": list(at), "x": yv})
        groups[f"{name}_contractility"] = {"points": contr, "countable": True}
        groups[f"{name}_myosin"] = {"points": myo, "countable": True}
    return {"groups": groups}
