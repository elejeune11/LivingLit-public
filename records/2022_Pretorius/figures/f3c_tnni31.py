"""Fig. 3C, TNNI 3/1 panel (main.pdf p. 5): TNNI3/TNNI1 mRNA ratio, Control / Stretch / High Voltage.

The figure is one embedded raster image (no text layer). Read at 300 dpi:
- y axis: tick marks are the short dark lines left of the axis line; their labels (0, 2, 4, 6, 8, from the
  bottom) are raster text, so the values are written here and the positions are found by code.
- points: Stretch (orange) and High Voltage (blue) markers are colour masks; Control markers are black and
  touch the black error bar. Every mask is opened with a 9-px disc (markers are ~14 px across), which removes
  thin lines (error bars, outlines) touching a marker and keeps the filled circles. Each group must give three blobs of one marker's area, or its
  points are not returned (countable: false).
- bars: bar top (mean) and the upper error cap are the first two thin (<= 4 px) dark lines met scanning down
  two columns on either side of the whisker.
Intervals: 0.6 px at 300 dpi plus the calibration misfit.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

DPI = 300
UNC_PX = 0.6
TICK_VALUES = [8, 6, 4, 2, 0]          # printed tick labels, top to bottom
AXIS_TICK_COLS = (141, 147)            # px columns of the tick marks, left of the y axis line
PLOT_BOTTOM = 460                      # px row just below the x axis line (row 445)
# bar spans in px (from the bar bottoms at the x axis); label -> (x0, x1, marker kind, cap/bar columns offset)
BARS = {
    "Control": (182, 251, "black", 5),
    "Stretch": (285, 354, "orange", 8),
    "High Voltage": (388, 457, "blue", 5),
}
MARKER_AREA = (120, 260)               # one marker, px² at 300 dpi
N_EXPECTED = 3


def _runs(flags):
    out, start = [], None
    for i, f in enumerate(flags):
        if f and start is None:
            start = i
        if not f and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(flags) - 1))
    return out


def _centre(weights, a, b):
    r = np.arange(a, b + 1)
    w = weights[a:b + 1]
    return float((r * w).sum() / w.sum())


def _ticks(img):
    d = dark_mask(img, 100)
    rows = d[:, AXIS_TICK_COLS[0]:AXIS_TICK_COLS[1]].all(axis=1)
    rows[PLOT_BOTTOM:] = False          # the rotated x labels below the axis also cross these columns
    darkness = 255.0 - img.astype(float).mean(axis=2)[:, AXIS_TICK_COLS[0]:AXIS_TICK_COLS[1]].mean(axis=1)
    runs = _runs(rows)
    if len(runs) != len(TICK_VALUES):
        raise ValueError(f"found {len(runs)} tick marks, expected {len(TICK_VALUES)}")
    return [(_centre(darkness, a, b), v) for (a, b), v in zip(runs, TICK_VALUES)]


def _markers(img, kind, x0, x1):
    I = img.astype(int)
    R, G, B = I[..., 0], I[..., 1], I[..., 2]
    if kind == "orange":
        m = (R > 200) & (G > 120) & (G < 190) & (B < 140)
    elif kind == "blue":
        m = (B - R > 35) & (R > 110) & (R < 185)
    else:
        m = dark_mask(img, 60)
    # opening with a disc smaller than a marker removes error bar lines and outlines touching a marker
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k).astype(bool)
    m[:, :x0] = False
    m[:, x1 + 1:] = False
    found = []
    for b in blobs(m, min_area=40):
        w, h = b["box"][2], b["box"][3]
        if 10 <= w <= 20 and 10 <= h <= 20:
            found.append(b)
    return found


def _lines(img, cx, off):
    """Centres (px rows) of the upper error cap and the bar top, from columns cx-off and cx+off."""
    m = img.astype(int).min(axis=2)
    caps, tops = [], []
    for x in (int(round(cx - off)), int(round(cx + off))):
        dark = m[:, x] < 100   # darker than the Control bar fill (grey 127)
        thin = [(a, b) for a, b in _runs(dark) if b - a + 1 <= 4]
        if len(thin) < 2:
            raise ValueError(f"column {x}: no cap and bar top found")
        w = 255.0 - m[:, x]
        caps.append(_centre(w, *thin[0]))
        tops.append(_centre(w, *thin[1]))
    if abs(caps[0] - caps[1]) > 1.5 or abs(tops[0] - tops[1]) > 1.5:
        raise ValueError(f"cap/bar lines disagree between columns at cx={cx}")
    return float(np.mean(caps)), float(np.mean(tops))


def _span(cal, pos, unc):
    lo, hi = cal.interval(pos, unc)
    v = cal.value(pos)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read(fig):
    img, scale = fig.render(DPI)
    cal = calibrate(_ticks(img))
    groups = {}
    for label, (x0, x1, kind, off) in BARS.items():
        found = _markers(img, kind, x0, x1)
        alone = len(found) == N_EXPECTED and all(MARKER_AREA[0] <= b["area"] <= MARKER_AREA[1] for b in found)
        pts = []
        if alone:
            for b in sorted(found, key=lambda b: b["y"]):
                p = point(cal, b["y"], UNC_PX, fig.to_page(b["x"], b["y"], scale))
                p["lo"] -= cal.residual
                p["hi"] += cal.residual
                pts.append(p)
        cap, top = _lines(img, (x0 + x1) / 2, off)
        groups[label] = {"points": pts, "countable": alone,
                         "bar": {"mean": _span(cal, top, UNC_PX), "error": _span(cal, cap, UNC_PX)}}
    # Stretch serves two items (vs Control, and High Voltage vs Stretch); one label links one item.
    groups["Stretch (vs High Voltage)"] = groups["Stretch"]
    return {"groups": groups}
