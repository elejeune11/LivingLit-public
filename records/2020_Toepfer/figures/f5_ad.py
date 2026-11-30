"""Fig. 5A-5D, page 11 of cir-141-828.pdf: PCr, ATP, PCr/ATP and NAD/NADH, individual samples plus mean ± SEM.

All of Fig. 5 is one embedded raster image (1174 px across 422 pt, about 200 dpi native), so the panels are
read from a 300 dpi render. Markers (WT circles, MYH7 variant squares) and the mean and SEM lines are all
black. No two markers touch, but several sit on a mean line, an SEM cap or the SEM stem. Lines are about
3 to 6 px thick at 300 dpi and markers about 18 to 20 px across, so a morphological opening with an 11 px
disc removes every line and every letter and keeps each marker whole; each kept blob must have the area
of one marker (a blob of two touching markers would raise an error).

Axes: y tick marks are short dark rows left of each y axis; their values are printed in the figure
(raster text) and listed in TICKS. The two category tick marks under each x axis give the centre of each
group, and every marker is given to the nearer one. The mean line and the SEM caps are horizontal dark
runs centred on the group's centre (the significance bar starts at a group centre and is not centred on
it); the longest is the mean, the highest of the others the upper end of the SEM bar.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
UNC_PX = 0.75  # half a native image pixel (~200 dpi) is 0.75 px at 300 dpi; above the 0.6 px default
OPEN_PX = 11  # disc diameter: wider than any line or letter stroke, narrower than a marker
REBUILT_EXTRA_PX = 1.0  # a rebuilt centre: marker heights vary by about a pixel
LINE_OUT = 10  # px a line row must continue outside a marker's box (gaps between markers are >= 6 px)
# panel windows within the page (pt) and the printed y tick values from top to bottom
PANELS = {
    "A": ((85, 68, 270, 200), [1500000, 1000000, 500000, 0]),
    "B": ((270, 68, 470, 200), [8.0e8, 6.0e8, 4.0e8, 2.0e8, 0]),
    "C": ((85, 205, 270, 345), [0.005, 0.004, 0.003, 0.002, 0.001, 0.000]),
    "D": ((270, 205, 470, 345), [50, 40, 30, 20, 10, 0]),
}
GROUPS = ["wt", "variant"]  # left to right on every x axis


def _runs(idx):
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(o) for o in out]


def _longest_run(v):
    """(length, start) of the longest run of True in a 1-D boolean array."""
    best, start, cur, s = 0, 0, 0, 0
    for i, b in enumerate(v):
        if b:
            if cur == 0:
                s = i
            cur += 1
            if cur > best:
                best, start = cur, s
        else:
            cur = 0
    return best, start


def _axes(dark):
    """Column of the y axis and row of the x axis: the longest vertical and horizontal dark runs."""
    col = max(range(dark.shape[1]), key=lambda c: _longest_run(dark[:, c])[0])
    row = max(range(dark.shape[0]), key=lambda r: _longest_run(dark[r, :])[0])
    # thickness: the run of neighbouring columns / rows of nearly the same length
    L = _longest_run(dark[:, col])[0]
    cols = [c for c in range(col - 6, col + 7) if _longest_run(dark[:, c])[0] > 0.9 * L]
    L = _longest_run(dark[row, :])[0]
    rows = [r for r in range(row - 6, row + 7) if _longest_run(dark[r, :])[0] > 0.9 * L]
    return (min(cols), max(cols)), (min(rows), max(rows))


def _yticks(dark, axcols, axrows):
    band = dark[:axrows[1] + 1, axcols[0] - 7:axcols[0] - 1]
    rows = np.where(band.all(axis=1))[0]
    return [(s + e) / 2 for s, e in _runs(rows)]


def _xticks(dark, axcols, axrows):
    band = dark[axrows[1] + 2:axrows[1] + 8, axcols[1] + 3:]
    cols = np.where(band.all(axis=0))[0] + axcols[1] + 3
    return [(s + e) / 2 for s, e in _runs(cols)]


def _hlines(dark, cx, ytop, ybot, min_len=30, tol=6):
    """Horizontal dark runs centred on column cx between rows ytop and ybot: [(row, length)]."""
    rows = []
    for r in range(int(ytop), int(ybot)):
        v = dark[r]
        if not v[int(round(cx))]:
            continue
        a = int(round(cx))
        while a > 0 and v[a - 1]:
            a -= 1
        b = int(round(cx))
        while b < len(v) - 1 and v[b + 1]:
            b += 1
        if b - a + 1 >= min_len and abs((a + b) / 2 - cx) <= tol:
            rows.append((r, b - a + 1))
    out = []
    for s, e in _runs([r for r, _ in rows]):
        out.append(((s + e) / 2, max(L for r, L in rows if s <= r <= e)))
    return out


def _line_row(dark, r, bx0, bx1):
    """A row of a blob's box continues as a horizontal line outside the box (a dark run of LINE_OUT px)."""
    right = dark[r, bx1 + 1:bx1 + 1 + LINE_OUT]
    left = dark[r, max(bx0 - LINE_OUT, 0):bx0]
    return (len(right) == LINE_OUT and right.all()) or (len(left) == LINE_OUT and left.all())


def _centre_y(dark, b, diam):
    """Vertical centre of a marker blob (px) and whether it was rebuilt.

    A marker that lies against a mean line or SEM cap keeps a strip of that line after the opening, so its
    box is taller than a marker. Its centre is then rebuilt from the edge away from the line and the
    median marker height; a box taller on both sides, or with no line on either, raises an error."""
    bx0, by0, w, h = b["box"]
    bx1, by1 = bx0 + w - 1, by0 + h - 1
    if h <= diam + 1:
        return b["y"], False
    ext = int(round(h - diam))  # rows the strip adds
    top = any(_line_row(dark, r, bx0, bx1) for r in range(by0, by0 + ext))
    bot = any(_line_row(dark, r, bx0, bx1) for r in range(by1 - ext + 1, by1 + 1))
    if bot and not top:
        return by0 + (diam - 1) / 2, True
    if top and not bot:
        return by1 - (diam - 1) / 2, True
    raise ValueError(f"marker at ({b['x']:.0f},{b['y']:.0f}) of height {h} (marker {diam:.0f}): "
                     f"line on {'both sides' if top else 'neither side'}")


def read(fig):
    import cv2
    img, scale = fig.render(DPI)
    dark_all = img.astype(int).mean(axis=2) < 128
    disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (OPEN_PX, OPEN_PX))
    groups = {}
    for panel, (win, ticks) in PANELS.items():
        x0 = int(round((win[0] - fig.crop[0]) * scale))
        y0 = int(round((win[1] - fig.crop[1]) * scale))
        x1 = int(round((win[2] - fig.crop[0]) * scale))
        y1 = int(round((win[3] - fig.crop[1]) * scale))
        dark = dark_all[y0:y1, x0:x1]
        axcols, axrows = _axes(dark)
        yt = _yticks(dark, axcols, axrows)
        if len(yt) != len(ticks):
            raise ValueError(f"panel {panel}: found {len(yt)} y ticks, expected {len(ticks)}")
        marks = [(fig.to_page(0, y0 + t, scale)[1], v) for t, v in zip(yt, ticks)]
        cal = calibrate(marks)
        misfit_pt = cal.residual / abs(cal.slope)
        unc_pt = UNC_PX / scale + misfit_pt
        xt = _xticks(dark, axcols, axrows)
        if len(xt) != 2:
            raise ValueError(f"panel {panel}: found category ticks {xt}, expected 2")
        plot = np.zeros_like(dark)
        plot[:axrows[0] - 1, axcols[1] + 2:] = dark[:axrows[0] - 1, axcols[1] + 2:]
        opened = cv2.morphologyEx(plot.astype(np.uint8), cv2.MORPH_OPEN, disc) > 0
        bl = blobs(opened, min_area=40)
        if not bl:
            raise ValueError(f"panel {panel}: no markers")
        diam = float(np.median([b["box"][3] for b in bl]))
        area = float(np.median([b["area"] for b in bl]))
        for b in bl:
            if b["area"] > 1.7 * area or b["box"][3] > 1.7 * diam or b["box"][2] > 1.7 * diam:
                raise ValueError(f"panel {panel}: blob at ({b['x']:.0f},{b['y']:.0f}) of area {b['area']} "
                                 f"is not one marker (median {area:.0f}); markers touch")
            b["cy"], b["rebuilt"] = _centre_y(plot, b, diam)
        for g, cx in zip(GROUPS, xt):
            mine = [b for b in bl if abs(b["x"] - cx) <= abs(b["x"] - xt[1 - GROUPS.index(g)])]
            pts = []
            for b in sorted(mine, key=lambda b: (b["cy"], b["x"])):
                px, py = fig.to_page(x0 + b["x"], y0 + b["cy"], scale)
                extra = REBUILT_EXTRA_PX / scale if b["rebuilt"] else 0.0
                pts.append(point(cal, py, unc_pt + extra, (px, py)))
            lines = _hlines(dark, cx, 0, axrows[0] - 2)
            entry = {"points": pts, "countable": True}
            if lines:
                mean_row = max(lines, key=lambda l: l[1])[0]
                my = fig.to_page(0, y0 + mean_row, scale)[1]
                p = point(cal, my, unc_pt, (fig.to_page(x0 + cx, 0, scale)[0], my))
                entry["bar"] = {"mean": [p["value"], p["lo"], p["hi"]]}
                caps = [r for r, L in lines if r < mean_row]
                if caps:
                    ey = fig.to_page(0, y0 + min(caps), scale)[1]
                    e = point(cal, ey, unc_pt, (0, ey))
                    entry["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
            groups[f"{panel} {g}"] = entry
    return {"groups": groups}
