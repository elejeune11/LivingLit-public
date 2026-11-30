"""Fig. S4 (right column): burst pressure (mmHg), control vs collagenase 0.3 mg/ml (top) and 0.5 mg/ml (bottom).

Fig. S4 exists only as a 220 dpi TIFF (word/media/image4.tiff, 1379 x 959 px) inside mmc7.docx inside the
supplement zip. This script is written for a FigureSource whose page is that TIFF (PyMuPDF opens a TIFF as
one 451.31 x 313.85 pt page; 1 px = 72/220 pt) with the crop on the right column (both burst-pressure
panels); at 220 dpi render() gives the native pixels. Tick labels are part of the raster, so tick values are
written here as printed (0 to 1000 by 200 in both panels) and matched to the tick marks drawn left of each
y axis. The stress-strain curves in the left column are not read (no point there is a group value).

Each panel: two groups (Control light-blue circles, left; Collagenase orange squares, right), each with
individual markers, a mean line and error bars (legend: "data presented as means +/- standard error of the
mean"; the cap distances match the SD of the read points, not their SEM, see the ambiguity log). Intended
crop on the TIFF page: (250, 40, 451.31, 313.85) pt. Markers touch the mean line, the vertical error-bar
line or a cap (same colour), but no two markers overlap each other. Each marker is located by erosion: a
marker template (a free-standing marker of the group's colour anywhere in the crop, since every 0.5 mg/ml
control circle touches a line; shrunk by 1 px each side for anti-aliasing) is fitted wherever it lies
wholly inside the colour mask; lines (about 4 px) cannot hold it. Each connected set of feasible centres is one marker;
its centre is the midpoint of the set and its interval adds half the set's height. Each group must give
exactly its N_MARKERS count (4 for the 0.3 mg/ml control: one circle sits on the mean line at the
vertical bar; 3 elsewhere), else the script fails.

Mean line and upper SEM cap: every marker's footprint (the template at each feasible position, grown by
2 px) is removed from the colour mask, leaving lines only; each row's extent within WINDOW_PX of the vertical
error-bar line is measured (a marker may cut a line). The mean line is the rows >= MEAN_MIN_PX wide, caps
are rows CAP_MIN_PX..MEAN_MIN_PX wide; the upper cap is the one above the mean line.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, colour_mask, point

DPI = 220
TICKS = [1000, 800, 600, 400, 200, 0]  # top to bottom, as printed, both panels
PANELS = ["Collagenase 0.3", "Collagenase 0.5"]  # top to bottom
GROUPS = [  # left to right; marker colour (RGB) and shape
    ("Control", (96, 177, 255), "circle"),
    ("Collagenase", (255, 128, 0), "square"),
]
COLOUR_TOL = 60
N_MARKERS = {  # per panel and group, as seen at 440 dpi (the script fails on any other count)
    "Collagenase 0.3 Control": 4, "Collagenase 0.3 Collagenase": 3,
    "Collagenase 0.5 Control": 3, "Collagenase 0.5 Collagenase": 3,
}
MARKER_MIN_AREA, MARKER_MAX_AREA = 50, 200
MEAN_MIN_PX, CAP_MIN_PX = 110, 40  # mean lines ~150 px, caps ~74 px wide
MIN_AXIS_PX = 200
WINDOW_PX = 100  # half-width searched around the vertical error-bar line for the mean line and caps
TICK_PX = 5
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


def _axes(dark):
    """Each y axis: (column, top row, bottom row) of the leftmost long vertical dark run, per panel."""
    h, w = dark.shape
    found = []
    for c in range(w):
        for a, b in _runs(np.flatnonzero(dark[:, c])):
            if b - a >= MIN_AXIS_PX and not any(a <= fb and b >= fa for _, fa, fb in found):
                found.append((c, a, b))
    return sorted(found, key=lambda t: t[1])


def _marker_template(img, rgb, axis_l):
    """The shape's template from its first free-standing, about-square marker anywhere right of the y axes."""
    m = colour_mask(img, rgb, COLOUR_TOL)
    m[:, :axis_l + 3] = False
    free = [b for b in blobs(m, min_area=MARKER_MIN_AREA, max_area=MARKER_MAX_AREA)
            if abs(b["box"][2] - b["box"][3]) <= 2]
    if not free:
        raise ValueError("no free-standing marker to take the template from")
    return _template(m, free[0]["box"])


def _group(fig, img, scale, cal, misfit_pt, rows, axis_l, rgb, tpl, n_markers):
    m = colour_mask(img, rgb, COLOUR_TOL)
    keep = np.zeros_like(m)
    keep[rows[0]:rows[1] + 1, axis_l + 3:] = True
    m &= keep
    th, tw = tpl.shape
    er = cv2.erode(m.astype(np.uint8), tpl, anchor=(0, 0), borderType=cv2.BORDER_CONSTANT, borderValue=0)
    n, lab = cv2.connectedComponents(er, connectivity=8)
    pts = []
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        cy = (ys.min() + ys.max()) / 2 + (th - 1) / 2
        cx = (xs.min() + xs.max()) / 2 + (tw - 1) / 2
        pts.append((cy, cx, (ys.max() - ys.min()) / 2))
    if len(pts) != n_markers:
        raise ValueError(f"expected {n_markers} markers, found {len(pts)}: {pts}")
    points = []
    for cy, cx, half in sorted(pts):
        px, py = fig.to_page(cx, cy, scale)
        points.append(point(cal, py, (half + UNC_PX) / scale + misfit_pt, (px, py)))

    # the vertical error-bar line: the column of this colour with the longest vertical run
    best = max(range(m.shape[1]), key=lambda c: max([b - a for a, b in _runs(np.flatnonzero(m[:, c]))] or [0]))
    # lines only: remove every marker's footprint (template at each feasible position, grown by 2 px)
    foot = cv2.dilate(er, tpl, anchor=(tw - 1, th - 1), borderType=cv2.BORDER_CONSTANT, borderValue=0)
    foot = cv2.dilate(foot, np.ones((5, 5), np.uint8))
    lm = m & (foot == 0)
    lines = []
    win = slice(max(best - WINDOW_PX, 0), best + WINDOW_PX + 1)
    for r in range(m.shape[0]):
        cols = np.flatnonzero(lm[r, win])  # a marker may cut a line, so a line row is its extent around the bar
        if len(cols) and cols.max() - cols.min() + 1 >= CAP_MIN_PX:
            lines.append((r, cols.max() - cols.min() + 1))
    mean_runs = _runs([r for r, wd in lines if wd >= MEAN_MIN_PX])
    cap_runs = _runs([r for r, wd in lines if wd < MEAN_MIN_PX])
    if len(mean_runs) != 1:
        raise ValueError(f"expected one mean line, found {mean_runs}")
    my = (mean_runs[0][0] + mean_runs[0][1]) / 2
    upper = [(a + b) / 2 for a, b in cap_runs if (a + b) / 2 < my]
    if len(upper) != 1:
        raise ValueError(f"expected one upper cap, found {upper} (caps {cap_runs})")
    u = (UNC_PX + 1.0) / scale + misfit_pt  # line rows: +-1 px for the ~4 px stroke
    _, my_pt = fig.to_page(0, my, scale)
    _, uy_pt = fig.to_page(0, upper[0], scale)
    mean, err = point(cal, my_pt, u, (0, my_pt)), point(cal, uy_pt, u, (0, uy_pt))
    return {"points": points, "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "error": [err["value"], err["lo"], err["hi"]]}}


def read(fig):
    img, scale = fig.render(DPI)
    f = img.astype(int)
    dark = (f.mean(axis=2) < 100) & ((f.max(axis=2) - f.min(axis=2)) < 40)
    axes = _axes(dark)
    if len(axes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {axes}")
    tpls = {label: _marker_template(img, rgb, min(a[0] for a in axes)) for label, rgb, _shape in GROUPS}
    out = {}
    for k, (panel, (axis_l, top, bottom)) in enumerate(zip(PANELS, axes)):
        rows = [r for r in range(top - 3, bottom + 4) if dark[r, axis_l - TICK_PX:axis_l].all()]
        ticks = [(a + b) / 2 for a, b in _runs(rows)]
        if len(ticks) != len(TICKS):
            raise ValueError(f"{panel}: expected {len(TICKS)} tick marks, found {len(ticks)}: {ticks}")
        cal = calibrate([(fig.to_page(0, t, scale)[1], v) for t, v in zip(ticks, TICKS)])
        misfit_pt = abs(cal.residual / cal.slope)
        # this panel's rows: from above its top tick to its x axis
        lo_row = top - 40 if k == 0 else max(top - 40, axes[k - 1][2] + 1)
        span = (max(lo_row, 0), bottom)
        for label, rgb, _shape in GROUPS:
            try:
                out[f"{panel} {label}"] = _group(fig, img, scale, cal, misfit_pt, span, axis_l, rgb, tpls[label],
                                                   N_MARKERS[f"{panel} {label}"])
            except ValueError as e:
                raise ValueError(f"{panel} {label}: {e}") from None
    return {"groups": out}
