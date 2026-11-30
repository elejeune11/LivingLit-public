"""Fig. S7C: TUNEL positive cells (%) at TEPC locations a, b, c.

Fig. S7 exists only as a 220 dpi PNG (word/media/image7.png, 1381 x 635 px) inside mmc7.docx inside the
supplement zip. This script is written for a FigureSource whose page is that PNG (PyMuPDF opens it as one
451.96 x 207.82 pt page; 1 px = 72/220 pt) with the crop on panel C; at 220 dpi render() gives the native
pixels. Tick labels are part of the raster, so tick values are written here as printed (0 to 6 by 2) and
matched to the tick marks drawn left of the y axis.

Each location: individual markers (a blue circles, b red squares, c magenta triangles), a mean line and
error bars (legend prints no error type). Markers are 4-5 px; error-bar lines and caps are 1 px. Markers
are found by a 2 x 2 opening of the group's saturated-colour mask, which no 1 px line survives; each
opened component is one marker. No two markers touch each other. Markers at 0 are drawn over the x axis
and partly hidden by the black x-axis tick, so the opened part can be shorter than a free marker: each
marker's interval adds half of (tallest opened marker of the group - its own opened height). Each group
must give exactly N_MARKERS markers, else the script fails.

Mean line and upper cap: horizontal runs in a weaker mask of the group's hue (caps and bars of b and c are
drawn paler); the mean line is the run >= MEAN_MIN_PX wide, caps are CAP_MIN_PX..MEAN_MIN_PX wide; the
upper cap is the cap above the mean line.
"""
import cv2
import numpy as np

from livinglit.figures.source import calibrate, point

DPI = 220
TICKS = [6, 4, 2, 0]  # top to bottom, as printed
GROUPS = ["a", "b", "c"]  # left to right, as printed under the x axis


def _hue(f, label):
    r, g, b = f[:, :, 0], f[:, :, 1], f[:, :, 2]
    if label == "a":  # blue
        return b - np.maximum(r, g)
    if label == "b":  # red
        return r - np.maximum(g, b)
    return np.minimum(r, b) - g  # c: magenta


STRONG, WEAK = 100, 30
N_MARKERS = 3
MEAN_MIN_PX, CAP_MIN_PX = 14, 7
MIN_AXIS_PX = 100
TICK_LEN_PX = 5
UNC_PX = 0.6 * DPI / 300  # 0.6 px at 300 dpi, in native pixels


def _runs(idx):
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def _open2(m):
    """2 x 2 opening without the 1 px shift cv2.morphologyEx gives an even kernel: keep every pixel that
    lies in some 2 x 2 square wholly inside the mask."""
    fit = np.zeros_like(m)
    fit[:-1, :-1] = m[:-1, :-1] & m[1:, :-1] & m[:-1, 1:] & m[1:, 1:]  # top-left corners of full squares
    out = fit.copy()
    out[1:, :] |= fit[:-1, :]
    out[:, 1:] |= fit[:, :-1]
    out[1:, 1:] |= fit[:-1, :-1]
    return out


def read(fig):
    img, scale = fig.render(DPI)
    f = img.astype(int)
    darkness = 255 - f.mean(axis=2)
    dark = (darkness > 155) & ((f.max(axis=2) - f.min(axis=2)) < 40)
    h, w = dark.shape

    # y axis: the leftmost column holding a long vertical dark run
    cols = [c for c in range(w) if any(b - a >= MIN_AXIS_PX for a, b in _runs(np.flatnonzero(dark[:, c])))]
    if not cols:
        raise ValueError("no y axis found")
    axis_l = cols[0]
    # tick marks: rows where the TICK_LEN_PX px left of the axis are all dark; centre weighted by darkness
    rows = [r for r in range(h) if dark[r, axis_l - TICK_LEN_PX:axis_l].all()]
    ticks = []
    for a, b in _runs(rows):
        rr = np.arange(a - 1, b + 2)
        wt = darkness[rr, axis_l - TICK_LEN_PX:axis_l].mean(axis=1)
        ticks.append(float((rr * wt).sum() / wt.sum()))
    if len(ticks) != len(TICKS):
        raise ValueError(f"expected {len(TICKS)} tick marks, found {len(ticks)}: {ticks}")
    cal = calibrate([(fig.to_page(0, t, scale)[1], v) for t, v in zip(ticks, TICKS)])
    misfit_pt = abs(cal.residual / cal.slope)

    out = {}
    for label in GROUPS:
        hue = _hue(f, label)
        hue[:, :axis_l + 2] = -255
        strong = (hue > STRONG).astype(np.uint8)
        opened = _open2(strong)
        n, lab = cv2.connectedComponents(opened, connectivity=8)
        blobs = []
        for i in range(1, n):
            ys, xs = np.nonzero(lab == i)
            blobs.append(((ys.min() + ys.max()) / 2, (xs.min() + xs.max()) / 2, ys.max() - ys.min() + 1))
        if len(blobs) != N_MARKERS:
            raise ValueError(f"{label}: expected {N_MARKERS} markers, found {len(blobs)}: {blobs}")
        tallest = max(b[2] for b in blobs)
        points = []
        for cy, cx, hh in sorted(blobs):
            px, py = fig.to_page(cx, cy, scale)
            unc = (UNC_PX + (tallest - hh) / 2) / scale + misfit_pt
            points.append(point(cal, py, unc, (px, py)))

        # mean line and caps: horizontal runs in the weak hue mask through the markers' column
        weak = hue > WEAK
        xs_c = int(round(np.median([b[1] for b in blobs])))
        lines = []
        for r in range(h):
            for a, b in _runs(np.flatnonzero(weak[r])):
                if a <= xs_c <= b and b - a + 1 >= CAP_MIN_PX:
                    lines.append((r, b - a + 1))
        mean_runs = _runs([r for r, wd in lines if wd >= MEAN_MIN_PX])
        cap_runs = _runs([r for r, wd in lines if wd < MEAN_MIN_PX])
        if len(mean_runs) != 1:
            raise ValueError(f"{label}: expected one mean line, found {mean_runs}")
        my = (mean_runs[0][0] + mean_runs[0][1]) / 2
        upper = [(a + b) / 2 for a, b in cap_runs if (a + b) / 2 < my]
        if len(upper) != 1:
            raise ValueError(f"{label}: expected one upper cap, found {upper} (caps {cap_runs})")
        u = (UNC_PX + 0.5) / scale + misfit_pt  # 1 px lines: +-0.5 px
        _, my_pt = fig.to_page(0, my, scale)
        _, uy_pt = fig.to_page(0, upper[0], scale)
        mean, err = point(cal, my_pt, u, (0, my_pt)), point(cal, uy_pt, u, (0, uy_pt))
        out[label] = {
            "points": points,
            "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "error": [err["value"], err["lo"], err["hi"]]},
        }
    return {"groups": out}
