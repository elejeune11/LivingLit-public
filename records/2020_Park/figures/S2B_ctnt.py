"""Fig. S2B: cTnT fluorescence normalized by nuclei (number), non-enCMs vs enCMs+HCFs EHTs.

Fig. S2 exists only as a 150 dpi TIFF (word/media/image2.tif, 1178 x 641 px) inside mmc7.docx inside the
supplement zip. This script is written for a FigureSource whose page is that TIFF (PyMuPDF opens a TIFF as
one 565.44 x 307.68 pt page; 1 px = 0.48 pt) with the crop on panel B; at 150 dpi render() gives the native
pixels. Tick labels are part of the raster, so tick values are written here as printed (0.0 to 0.8 by 0.2)
and matched to the tick marks drawn left of the y axis.

Each group: individual markers (non-enCMs teal circles, left; enCMs+HCFs navy squares, right), a mean line
and SEM error bars (legend: "data presented as means +/- standard error of the mean"). Markers touch the
mean line or an error-bar cap (same colour), but no two markers overlap each other. Each marker is located
by erosion: a marker template (the shape of the group's free-standing marker, shrunk by 1 px each side for
anti-aliasing) is fitted wherever it lies wholly inside the colour mask; lines are 3-4 px thick and cannot
hold it. Each connected set of feasible centres is one marker; its centre is the midpoint of the set and
its interval adds half the set's height, so a marker whose edge is hidden under a cap or the mean line
gets the wider interval it deserves. Each group must give exactly N_MARKERS markers, else the script fails.

Mean line and upper SEM cap: horizontal coloured row runs; the mean line is the run >= MEAN_MIN_PX wide,
caps are runs CAP_MIN_PX..MEAN_MIN_PX wide; the upper cap is the cap above the mean line.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, colour_mask, point

DPI = 150
TICKS = [0.8, 0.6, 0.4, 0.2, 0.0]  # top to bottom, as printed
GROUPS = [  # left to right, as printed under the x axis; marker colour (RGB) and shape
    ("Non-enCMs", (7, 126, 151), "circle"),
    ("enCMs+HCFs", (0, 64, 128), "square"),
]
COLOUR_TOL = 25
N_MARKERS = 3
MARKER_MIN_AREA, MARKER_MAX_AREA = 80, 220  # one free-standing marker (12 x 13 px)
MEAN_MIN_PX, CAP_MIN_PX = 45, 22
MIN_AXIS_PX = 200
UNC_PX = 0.6 * DPI / 300  # 0.6 px at 300 dpi, in native pixels


def _runs(idx):
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def _template(mask, box):
    x, y, w, h = box
    t = np.pad(mask[y:y + h, x:x + w].astype(np.uint8), 1)
    t = cv2.erode(t, np.ones((3, 3), np.uint8))  # shrink 1 px each side (anti-aliased edge)
    ys, xs = np.nonzero(t)
    return t[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def read(fig):
    img, scale = fig.render(DPI)
    f = img.astype(int)
    dark = (f.mean(axis=2) < 100) & ((f.max(axis=2) - f.min(axis=2)) < 40)
    h, w = dark.shape

    # y axis: the leftmost column band holding a long vertical dark run
    cols = [c for c in range(w) if any(b - a >= MIN_AXIS_PX for a, b in _runs(np.flatnonzero(dark[:, c])))]
    if not cols:
        raise ValueError("no y axis found")
    axis_l = cols[0]
    # tick marks: rows where the 6 px left of the axis are all dark
    rows = [r for r in range(h) if dark[r, axis_l - 6:axis_l].all()]
    ticks = [(a + b) / 2 for a, b in _runs(rows)]
    if len(ticks) != len(TICKS):
        raise ValueError(f"expected {len(TICKS)} tick marks, found {len(ticks)}: {ticks}")
    cal = calibrate([(fig.to_page(0, t, scale)[1], v) for t, v in zip(ticks, TICKS)])
    misfit_pt = abs(cal.residual / cal.slope)

    out = {}
    for label, rgb, _shape in GROUPS:
        m = colour_mask(img, rgb, COLOUR_TOL)
        m[:, :axis_l + 3] = False
        free = [b for b in blobs(m, min_area=MARKER_MIN_AREA, max_area=MARKER_MAX_AREA)]
        if not free:
            raise ValueError(f"{label}: no free-standing marker to take the template from")
        tpl = _template(m, free[0]["box"])
        th, tw = tpl.shape
        # feasible template positions (top-left), via erosion with the template as kernel
        er = cv2.erode(m.astype(np.uint8), tpl, anchor=(0, 0), borderType=cv2.BORDER_CONSTANT, borderValue=0)
        n, lab = cv2.connectedComponents(er, connectivity=8)
        pts = []
        for i in range(1, n):
            ys, xs = np.nonzero(lab == i)
            cy = (ys.min() + ys.max()) / 2 + (th - 1) / 2
            cx = (xs.min() + xs.max()) / 2 + (tw - 1) / 2
            half = (ys.max() - ys.min()) / 2
            pts.append((cy, cx, half))
        if len(pts) != N_MARKERS:
            raise ValueError(f"{label}: expected {N_MARKERS} markers, found {len(pts)}: {pts}")
        points = []
        for cy, cx, half in sorted(pts):
            px, py = fig.to_page(cx, cy, scale)
            points.append(point(cal, py, (half + UNC_PX) / scale + misfit_pt, (px, py)))

        # mean line and caps: horizontal runs in this group's colour
        xs_c = np.median([p[1] for p in pts])
        lines = []  # (row, run width)
        for r in range(h):
            for a, b in _runs(np.flatnonzero(m[r])):
                if a <= xs_c <= b and b - a + 1 >= CAP_MIN_PX:
                    lines.append((r, b - a + 1))
        mean_rows = [r for r, wd in lines if wd >= MEAN_MIN_PX]
        cap_rows = [r for r, wd in lines if wd < MEAN_MIN_PX]
        mean_runs, cap_runs = _runs(mean_rows), _runs(cap_rows)
        if len(mean_runs) != 1:
            raise ValueError(f"{label}: expected one mean line, found {mean_runs}")
        my = (mean_runs[0][0] + mean_runs[0][1]) / 2
        upper = [(a + b) / 2 for a, b in cap_runs if (a + b) / 2 < my]
        if len(upper) != 1:
            raise ValueError(f"{label}: expected one upper cap, found {upper} (caps {cap_runs})")
        u = (UNC_PX + 1.0) / scale + misfit_pt  # line rows: +-1 px for the 3-4 px stroke
        _, my_pt = fig.to_page(0, my, scale)
        _, uy_pt = fig.to_page(0, upper[0], scale)
        mean, err = point(cal, my_pt, u, (0, my_pt)), point(cal, uy_pt, u, (0, uy_pt))
        out[label] = {
            "points": points,
            "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "error": [err["value"], err["lo"], err["hi"]]},
        }
    return {"groups": out}
