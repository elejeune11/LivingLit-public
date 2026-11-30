"""Fig. 1E (DRX %) and Fig. 1F (SRX %), page 5 of cir-141-828.pdf: individual samples plus mean ± SEM.

The whole figure is one embedded raster image (about 200 dpi native), so markers are read from a 300 dpi
render by colour (red = Summer, orange = IBE, blue = Torpor). Markers never touch one another, but the black
mean and SEM lines cross a few; such a marker shows as one clipped blob or two fragments of one colour. Its
centre is rebuilt from the visible top or bottom edge and the marker diameter, with a wider interval.

Axes: tick marks are found as short dark rows left of each y axis; tick label values are printed in the
figure (raster text): E 0-50 in steps of 10, F 50-100 in steps of 10.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
# half a native image pixel (~200 dpi) is 0.75 px at 300 dpi; larger than the 0.6 px default
UNC_PX = 0.75
REBUILT_EXTRA_PX = 1.0  # a clipped marker's centre: diameter varies by about a pixel
TICKS = {"E": [50, 40, 30, 20, 10, 0], "F": [100, 90, 80, 70, 60, 50]}
MIN_LINE = 25  # dark pixels in a row of the window: caps are ~55 px, the mean line ~100 px
COLOURS ={"summer": "red", "ibe": "orange", "torpor": "blue"}


def _masks(img):
    r, g, b = (img[:, :, i].astype(int) for i in range(3))
    return {
        "red": (r > 180) & (g < 80) & (b < 80),
        "orange": (r > 200) & (g > 80) & (g < 170) & (b < 80),
        "blue": (b > 180) & (r < 80) & (g < 80),
    }


def _runs(idx):
    """Consecutive integer runs in a sorted index array -> list of (start, end)."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(o) for o in out]


def _axes(dark):
    """Columns of the two y axes (long dark vertical lines), left to right."""
    cols = np.where(dark.sum(axis=0) > 0.4 * dark.shape[0])[0]
    runs = _runs(cols)
    if len(runs) != 2:
        raise ValueError(f"expected 2 y axes, found {runs}")
    return [((a + b) / 2, a, b) for a, b in runs]


def _ticks(dark, axis):
    cx, a, _ = axis
    band = dark[:, int(a) - 8:int(a)]
    rows = np.where(band.sum(axis=1) >= band.shape[1] - 1)[0]
    return [(s + e) / 2 for s, e in _runs(rows)]


def _markers(mask, xlo, xhi, dark):
    bl = [b for b in blobs(mask, min_area=8) if xlo <= b["x"] < xhi]
    if not bl:
        return [], None
    areas = np.array([b["area"] for b in bl])
    full_area = np.median(areas)
    diam = float(np.median([b["box"][3] for b in bl if b["area"] >= 0.85 * full_area]))
    # clipped: small area, or two or more pixels shorter than a marker (one pixel is antialiasing)
    clipped = [b["area"] < 0.85 * full_area or b["box"][3] <= diam - 2 for b in bl]
    full = [b for b, c in zip(bl, clipped) if not c]
    parts = [b for b, c in zip(bl, clipped) if c]
    out = [(b["x"], b["y"], False) for b in full]
    used = set()
    for i, p in enumerate(parts):
        if i in used:
            continue
        group = [p]
        for j in range(i + 1, len(parts)):
            q = parts[j]
            if j not in used and abs(q["x"] - p["x"]) < diam / 2 and abs(q["y"] - p["y"]) < diam:
                group.append(q)
                used.add(j)
        used.add(i)
        top = min(g["box"][1] for g in group)
        bot = max(g["box"][1] + g["box"][3] - 1 for g in group)
        x0 = min(g["box"][0] for g in group)
        x1 = max(g["box"][0] + g["box"][2] - 1 for g in group)
        x = (x0 + x1) / 2
        if bot - top + 1 >= diam - 0.5:
            y = (top + bot) / 2
        else:
            above = dark[max(top - 2, 0):top, x0:x1 + 1].any()
            below = dark[bot + 1:bot + 3, x0:x1 + 1].any()
            if above and not below:
                y = bot - (diam - 1) / 2
            elif below and not above:
                y = top + (diam - 1) / 2
            else:
                raise ValueError(f"clipped marker at ({x:.0f},{(top + bot) / 2:.0f}) with no single occluding side")
        out.append((x, y, True))
    return sorted(out, key=lambda m: (m[1], m[0])), diam


def _bars(dark, cx, half, ymax):
    """Rows of horizontal dark segments in [cx-half, cx+half] above ymax: (row, length), longest = mean line.

    A marker drawn over a line interrupts it, so a row is a line row when it holds at least MIN_LINE dark
    pixels (markers are not dark); its length is the span from first to last dark pixel."""
    dk = dark[:int(ymax), int(cx - half):int(cx + half)]
    segs = []
    for r in range(dk.shape[0]):
        cols = np.where(dk[r])[0]
        if len(cols) >= MIN_LINE:
            segs.append((r, int(cols[-1] - cols[0] + 1)))
    lines = []
    for s, e in _runs([r for r, _ in segs]):
        length = max(L for r, L in segs if s <= r <= e)
        lines.append(((s + e) / 2, length))
    return lines


def read(fig):
    img, scale = fig.render(DPI)
    dark = img.max(axis=2) < 100  # black and grey only (pure red and blue have a low mean)
    masks = _masks(img)
    axes = _axes(dark)
    groups = {}
    for k, (panel, axis) in enumerate(zip("EF", axes)):
        ticks = _ticks(dark, axis)
        if len(ticks) != len(TICKS[panel]):
            raise ValueError(f"panel {panel}: found {len(ticks)} ticks, expected {len(TICKS[panel])}")
        marks = [(fig.to_page(0, t, scale)[1], v) for t, v in zip(ticks, TICKS[panel])]
        cal = calibrate(marks)
        misfit_pt = cal.residual / abs(cal.slope)
        xaxis_row = max(ticks)
        xlo = axis[2] + 3
        xhi = axes[k + 1][1] - 30 if k + 1 < len(axes) else img.shape[1]
        for label, colour in COLOURS.items():
            ms, diam = _markers(masks[colour], xlo, xhi, dark)
            ms = [m for m in ms if m[1] < xaxis_row]
            if not ms:
                raise ValueError(f"panel {panel}: no {colour} markers")
            pts = []
            for x, y, rebuilt in ms:
                unc_px = UNC_PX + (REBUILT_EXTRA_PX if rebuilt else 0.0)
                px, py = fig.to_page(x, y, scale)
                pts.append(point(cal, py, unc_px / scale + misfit_pt, (px, py)))
            cx = float(np.mean([m[0] for m in ms]))
            lines = _bars(dark, cx, 3.5 * diam, xaxis_row - 4)
            g = {"points": pts, "countable": True}
            if lines:
                mean_row = max(lines, key=lambda l: l[1])[0]
                caps = [r for r, L in lines if r < mean_row]
                unc_pt = UNC_PX / scale + misfit_pt
                my = fig.to_page(0, mean_row, scale)[1]
                p = point(cal, my, unc_pt, (0, my))
                bar = {"mean": [p["value"], p["lo"], p["hi"]]}
                if caps:
                    ey = fig.to_page(0, max(caps), scale)[1]
                    e = point(cal, ey, unc_pt, (0, ey))
                    bar["error"] = [e["value"], e["lo"], e["hi"]]
                g["bar"] = bar
            groups[f"{panel} {label}"] = g
    return {"groups": groups}
