"""Fig. 3D (2016_Kujala): OOP and SPD scatter (beeswarm) per substrate, raster image.

The panel is a JPEG inside the PDF, so it is read from a 300 dpi render. Axis: five tick marks on the y axis,
labelled 0.0, 0.2, 0.4, 0.6, 0.8 (image text). Markers: filled symbols with a dark outline, one fill colour per
substrate (green ISO plastic, red ISO gelatin, blue 20x2 gelatin); the OOP block is left, the SPD block right.
Markers in a beeswarm row abut at their outlines without overlapping (centre spacing is about one marker width),
so each fill is one marker; where two or more fills fuse into one blob, the blob is split by the row's pitch.
A grey horizontal line marks each group's mean; where it crosses a marker, the marker's centre is taken from its
visible edge and the full marker height, with an extra pixel of uncertainty.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
TICK_VALUES = [0.0, 0.2, 0.4, 0.6, 0.8]  # printed labels, bottom to top


def _axis_ticks(m):
    """Rows of the y-axis tick marks (dark pixels just left of the axis line), bottom to top."""
    h, w = m.shape
    left = m[:, : w // 6]
    axis = int(np.argmin(left[h // 5: 4 * h // 5].mean(axis=0)))  # the darkest column: the y axis
    band = m[:, axis - 5: axis - 1].mean(axis=1)
    rows = np.where(band < 190)[0]
    groups, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 1:
            cur.append(r)
        else:
            groups.append(cur)
            cur = [r]
    groups.append(cur)
    ticks = []
    for g in groups:
        wgt = 255 - band[g]
        ticks.append(float((np.array(g) * wgt).sum() / wgt.sum()))
    ticks.sort(reverse=True)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(ticks)}: {ticks}")
    return axis, ticks


def _masks(img):
    I = img.astype(int)
    r, g, b = I[..., 0], I[..., 1], I[..., 2]
    colour = {
        "plastic": (g > r + 50) & (g > b + 15),
        "isogel": (r > 140) & (g < 110) & (b < 110),
        "molded": (b > r + 60) & (b >= g - 10),
    }
    mx, mn, mean = I.max(2), I.min(2), I.mean(2)
    grey = (mx - mn < 20) & (mean > 120) & (mean < 215)
    return colour, grey


def _mean_line(grey, x0, x1, y0, y1):
    """Centre row of the grey mean line between x0 and x1: rows with a grey run over most of the span."""
    span = grey[y0:y1, x0:x1]
    frac = span.mean(axis=1)
    rows = np.where(frac > 0.6)[0]
    if len(rows) == 0:
        return None
    # the longest block of consecutive rows
    blocks, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 1:
            cur.append(r)
        else:
            blocks.append(cur)
            cur = [r]
    blocks.append(cur)
    best = max(blocks, key=len)
    wgt = frac[best]
    return y0 + float((np.array(best) * wgt).sum() / wgt.sum())


def _blobs(mask, side_lo, side_hi):
    return [b for b in blobs(mask, min_area=8) if side_lo <= b["x"] < side_hi]


def _markers(bl, yline):
    """Marker centres (px) from fill blobs; fused blobs split by the row pitch; markers crossed by the mean line
    (at row yline) centred from their visible edge."""
    singles = [b for b in bl if b["box"][2] <= 10]
    h0 = float(np.median([b["box"][3] for b in singles if b["box"][3] >= 5]))
    w0 = float(np.median([b["box"][2] for b in singles if b["box"][3] >= 5]))
    xs = sorted((b["x"], b["y"]) for b in singles)
    dx = [abs(a[0] - c[0]) for a in xs for c in xs if 0 < abs(a[0] - c[0]) < 14 and abs(a[1] - c[1]) < 2]
    pitch = float(np.median(dx)) if dx else w0 + 1
    out = []
    for b in bl:
        x0, y0, w, h = b["box"]
        n = max(1, int(round((w - w0) / pitch)) + 1)
        extra = 0.0
        if h >= h0 - 1:
            cy = y0 + (h - 1) / 2
        else:  # crossed by the mean line: centre from the visible edge
            if yline is None:
                raise ValueError(f"cut marker at {b['x']:.0f},{b['y']:.0f} but no mean line found")
            if y0 >= yline:  # visible part below the line: the top is hidden
                cy = (y0 + h - 1) - (h0 - 1) / 2
            else:  # visible part above the line: the bottom is hidden
                cy = y0 + (h0 - 1) / 2
            extra = 1.0
        for i in range(n):
            cx = x0 + (i + 0.5) * w / n - 0.5
            out.append((cx, cy, extra))
    out.sort(key=lambda p: (p[1], p[0]))
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = img.astype(int).mean(axis=2)
    axis, ticks = _axis_ticks(m)
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    misfit_px = cal.residual / abs(cal.slope)
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit_px
    colour, grey = _masks(img)
    h, w = m.shape
    mid = (axis + w) / 2  # OOP block left of the middle of the plot, SPD right
    found = {}
    for measure, lo, hi in (("OOP", axis + 3, mid), ("SPD", mid, w)):
        for g, mask in colour.items():
            bl = _blobs(mask, lo, hi)
            x0 = min(b["box"][0] for b in bl)
            x1 = max(b["box"][0] + b["box"][2] for b in bl)
            y0 = min(b["box"][1] for b in bl)
            y1 = max(b["box"][1] + b["box"][3] for b in bl)
            yline = _mean_line(grey, x0, x1, y0, y1)
            pts = _markers(bl, yline)
            readings = [point(cal, cy, unc + extra, fig.to_page(cx, cy, scale)) for cx, cy, extra in pts]
            bar = {}
            if yline is not None:
                v = cal.value(yline)
                a, b = cal.interval(yline, unc)
                bar["mean"] = [v, min(a, v), max(b, v)]
            found[(measure, g)] = {"points": readings, "countable": True, "bar": bar}
    names = {"plastic": "ISO plastic", "isogel": "ISO gelatin", "molded": "20x2 gelatin"}
    groups = {}
    for measure in ("OOP", "SPD"):
        for other in ("plastic", "isogel"):
            groups[f"{measure} {names[other]} (vs 20x2 gelatin)"] = found[(measure, other)]
            groups[f"{measure} 20x2 gelatin (vs {names[other]})"] = found[(measure, "molded")]
    return {"groups": groups}
