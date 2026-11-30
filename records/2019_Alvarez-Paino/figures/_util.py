"""Helpers for this paper's raster figures (GraphPad bar-and-dot plots: grey bars, black round markers, black SD bars)."""
import numpy as np
import cv2

from livinglit.figures.source import calibrate, dark_mask, blobs

GREY_LO, GREY_HI = 140, 185  # bar fill (about 160)


def gray(img):
    return img.astype(int).mean(axis=2)


def run_centres(mask_1d, start=0):
    """Centres of runs of True in a 1-D mask."""
    idx = np.flatnonzero(mask_1d)
    if idx.size == 0:
        return []
    groups = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
    return [start + (g[0] + g[-1]) / 2 for g in groups]


def y_ticks(dm, col0, col1, row0, row1, min_dark):
    """Row centres (px) of tick marks: rows in a narrow strip left of the y-axis with at least min_dark dark pixels."""
    strip = dm[row0:row1, col0:col1].sum(axis=1) >= min_dark
    return run_centres(strip, row0)


def x_ticks(dm, row0, row1, col0, col1, min_dark):
    strip = dm[row0:row1, col0:col1].sum(axis=0) >= min_dark
    return run_centres(strip, col0)


def axis_cal(fig, scale, tick_rows_px, labels):
    """Calibration of page y (pt) against axis value; tick rows paired top-to-bottom with the printed labels."""
    if len(tick_rows_px) != len(labels):
        raise ValueError(f"found {len(tick_rows_px)} tick marks for {len(labels)} labels")
    marks = [(fig.to_page(0, r, scale)[1], v) for r, v in zip(sorted(tick_rows_px), labels)]
    return calibrate(marks)


def marker_mask(img, k=9):
    """Dark pixels opened with a disc smaller than a marker: thin lines (axes, SD bars, brackets, bar edges) vanish."""
    dm = dark_mask(img, 110).astype(np.uint8)
    return cv2.morphologyEx(dm, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))


def group_blobs(op, centre, half_width, row0, row1):
    bl = blobs(op[row0:row1, int(centre - half_width):int(centre + half_width)], min_area=40)
    for b in bl:
        b["x"] += int(centre - half_width)
        b["y"] += row0
    return bl


def stand_alone(bl, max_area, max_side, min_gap):
    """Every blob is one marker (single-marker size) and no two marker centres are closer than a marker diameter."""
    if any(b["area"] > max_area or max(b["box"][2], b["box"][3]) > max_side for b in bl):
        return False
    pts = np.array([(b["x"], b["y"]) for b in bl])
    if len(pts) < 2:
        return True
    d = np.sqrt(((pts[:, None] - pts[None]) ** 2).sum(-1)) + np.eye(len(pts)) * 1e9
    return float(d.min()) >= min_gap


def bar_top(g, centre, half_width, row0, axis_row):
    """Row (px) of the bar's top edge: per column (off the SD line), the first row from the top below which the
    grey fill runs on for 8 px; the edge is the darkest row in the 6 px above it; median over columns."""
    rows = []
    for x in range(int(centre - half_width), int(centre + half_width) + 1):
        if abs(x - centre) < 8:
            continue
        col = g[row0:axis_row, x]
        fill = (col >= GREY_LO) & (col <= GREY_HI)
        for y in range(len(col) - 9):
            if fill[y + 1:y + 9].all():
                lo = max(0, y - 6)
                rows.append(row0 + lo + int(np.argmin(col[lo:y + 2])))
                break
    return float(np.median(rows))


def cap_row(g, centre, top_row, cap_half, dark=150):
    """Row (px) of the SD bar's upper cap: walk up the SD line from the bar top while it stays dark; the cap is the
    topmost cluster of rows whose dark run reaches cap_half px on both sides of the line; its darkest row."""
    c = int(round(centre))
    y = int(top_row)
    caps = []
    while y > 0 and (g[y, c - 2:c + 3] < dark).any():
        if (g[y, c - cap_half:c + 1] < dark).all() and (g[y, c:c + cap_half + 1] < dark).all():
            caps.append(y)
        y -= 1
    if not caps:
        return None
    top = min(caps)
    cluster = [r for r in caps if r - top < 8]
    return float(min(cluster, key=lambda r: g[r, c]))
