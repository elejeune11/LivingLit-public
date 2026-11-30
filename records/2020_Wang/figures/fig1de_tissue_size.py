"""Fig. 1d–e (journal p. 3): relative tissue size, S-K vs S-N (d) and DH-K vs DH-N (e).

The figure is one raster image (~300 dpi). Each group is a dot plot (blue = K, red = N) with a horizontal
mean line of the same colour and no error bar. Dots touch the mean line but not each other, so each dot is
found as a core that survives erosion by a disk wider than the line, then its centre is refined by fitting a
disk of the isolated-dot radius to the colour mask with the mean-line rows left out. The y axis of each panel
is calibrated from its six tick marks (printed labels 0.0, 0.5, ..., 2.5 from bottom to top).
"""
import numpy as np
import cv2

from livinglit.figures.source import calibrate, point, colour_mask, dark_mask, blobs, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
COLOURS = {"K": (55, 85, 165), "N": (230, 25, 40)}
TOL = 70
TICK_VALUES = [2.5, 2.0, 1.5, 1.0, 0.5, 0.0]  # top to bottom, as printed
# panels: (label prefix, x-range of the panel's plot area in px of the 300-dpi crop render)
PANELS = [("S", (130, 640)), ("DH", (710, 1150))]
LABELS = {("S", "K"): "S-K", ("S", "N"): "S-N", ("DH", "K"): "DH-K", ("DH", "N"): "DH-N"}


def _runs(idx):
    out, start = [], None
    for i, v in enumerate(idx):
        if start is None:
            start = prev = v
        elif v != prev + 1:
            out.append((start, prev))
            start = v
        prev = v
    if start is not None:
        out.append((start, prev))
    return out


def _axis_column(dk, x0, x1):
    """Left edge of the y-axis line: the first column of the darkest run of columns."""
    cols = dk[:, x0 - 30:x1].sum(0)
    return x0 - 30 + int(np.argmax(cols))


def _ticks(dk, ax):
    """Rows of the tick marks drawn left of the axis line."""
    left = dk[:, ax - 6:ax - 1].sum(1)
    runs = _runs([i for i, v in enumerate(left) if v >= 4])
    return [(a + b) / 2 for a, b in runs]


def _line_rows(mask, cores, r):
    """Rows of the group's horizontal mean line: a run of more than 40 coloured pixels that spans the dots'
    centre column, between the highest and lowest dot (the significance bar above is left out)."""
    cx = float(np.mean([c[0] for c in cores]))
    top, bottom = min(c[1] for c in cores) - 2 * r, max(c[1] for c in cores) + 2 * r
    rows = []
    for y in range(int(top), int(bottom) + 1):
        xs = np.where(mask[y])[0]
        if len(xs) and any(b - a + 1 > 40 and a <= cx <= b for a, b in _runs(list(xs))):
            rows.append(y)
    return rows


def _fit_disk(mask, cx, cy, r, skip_rows, others):
    yy, xx = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
    win = (np.hypot(xx - cx, yy - cy) <= r + 2.5)
    for ox, oy in others:  # leave out pixels nearer another dot
        win &= np.hypot(xx - cx, yy - cy) <= np.hypot(xx - ox, yy - oy)
    for y in skip_rows:
        win[y, :] = False
    ys, xs = np.where(win)
    m = mask[ys, xs].astype(float)
    best = None
    for dx in np.arange(-3, 3.01, 0.1):
        for dy in np.arange(-3, 3.01, 0.1):
            d = np.hypot(xs - (cx + dx), ys - (cy + dy))
            disk = np.clip(r + 0.5 - d, 0, 1)
            e = np.abs(disk - m).sum()
            if best is None or e < best[0]:
                best = (e, cx + dx, cy + dy)
    return best[1], best[2]


def read(fig):
    img, scale = fig.render(DPI)
    dk = dark_mask(img, 100)
    unc_px = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300
    groups = {}
    for prefix, (x0, x1) in PANELS:
        ax = _axis_column(dk, x0, x0 + 1)
        ticks = _ticks(dk, ax)
        if len(ticks) != len(TICK_VALUES):
            raise ValueError(f"panel {prefix}: found {len(ticks)} tick marks")
        cal = calibrate([(fig.to_page(0, t, scale)[1], v) for t, v in zip(ticks, TICK_VALUES)])
        misfit_pt = cal.residual / abs(cal.slope)
        unc = unc_px / scale + misfit_pt
        for key, rgb in COLOURS.items():
            m = colour_mask(img, rgb, TOL)
            m[:, :x0] = False
            m[:, x1:] = False
            # isolated-dot radius: blobs of dot size that are not merged with the line
            single = [b for b in blobs(m, 80, 200) if b["box"][2] <= 14 and b["box"][3] <= 14]
            er = cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
            cores = [(b["x"], b["y"]) for b in blobs(er, 1)]
            label = LABELS[(prefix, key)]
            if not cores:
                raise ValueError(f"{label}: no dots")
            r = float(np.sqrt(np.median([b["area"] for b in single]) / np.pi)) if single else 6.35
            line = _line_rows(m, cores, r)
            if not line:
                raise ValueError(f"{label}: no mean line")
            centres = [_fit_disk(m, cx, cy, r, line,
                                 [c for c in cores if c != (cx, cy)]) for cx, cy in cores]
            gaps = [np.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(centres) for b in centres[i + 1:]]
            countable = all(g > 2 * r for g in gaps)
            pts = []
            for px, py in sorted(centres, key=lambda c: c[1]):
                at = fig.to_page(px, py, scale)
                pts.append(point(cal, at[1], unc, at))
            ly = float(np.mean(line))
            lat = fig.to_page(float(np.mean(np.where(m[line].any(0))[0])), ly, scale)
            mean = point(cal, lat[1], unc, lat)
            g = {"countable": countable, "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]]}}
            g["points"] = pts if countable else []
            groups[label] = g
    return {"groups": groups}
