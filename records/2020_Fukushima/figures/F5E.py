"""Fig 5E (pone.0241287.pdf p. 14): MDP, Peak, APA and dV/dt max dot plots, d21 early vs d91 early vs d91 late.

The figure is a raster image (about 300 dpi). Read at 300 dpi:
- y axes: calibrated from the tick marks (short dark rows left of each axis), matched to the printed tick labels.
- markers: filled circles (d21), up triangles (d91 early), down triangles (d91 late), found by template fill
  (the fraction of a 13 px marker template that is dark). Error-bar lines are thinner than a marker and cannot fill
  it. A group's points are returned only if every marker stands alone (no other marker centre closer than STAND_PX)
  and no dark marker-sized material is left unexplained; otherwise the group gives its bar only (countable False).
- bars: the mean line (about 106 px wide) and the error-bar caps (about 52 px wide), found as dark runs of those
  widths centred on the group; "error" is the upper cap (the higher axis value).
Intervals: 0.6 px plus the calibration misfit.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask

DPI = 300
UNC_PX = 0.6
THR = 0.97         # template fill for a marker (a cap/line junction reaches about 0.90)
THR_ISOLATED = 0.8  # template fill for a marker whose surrounding ring is white (a grey half-pixel edge row)
RING_DARK = 2      # dark pixels allowed in that ring (antialiased edge); a cap/line junction has 10 or more
STAND_PX = 11.5    # marker diameter is 13 px; touching markers (12-13 px apart at whole-pixel positions) stand alone
MEAN_W = (100, 112)
CAP_W = (48, 58)

# panel: axis column (px), tick label values top to bottom, group centres (px) and plot rows (px)
PANELS = {
    "MDP": {"axis": 146, "ticks": [-30, -40, -50, -60, -70, -80], "rows": (45, 380),
            "groups": {"d21": 225.5, "d91_early": 383.5, "d91_late": 541.5}},
    "Peak": {"axis": 774, "ticks": [80, 60, 40, 20, 0], "rows": (45, 380),
             "groups": {"d21": 854.0, "d91_early": 1012.0, "d91_late": 1169.5}},
    "APA": {"axis": 145, "ticks": [150, 100, 50, 0], "rows": (575, 910),
            "groups": {"d21": 225.5, "d91_early": 383.5, "d91_late": 541.5}},
    "dVdt": {"axis": 767, "ticks": [250, 200, 150, 100, 50, 0], "rows": (575, 912),
             "groups": {"d21": 847.5, "d91_early": 1005.5, "d91_late": 1163.5}},
}
SHAPE = {"d21": "circle", "d91_early": "up", "d91_late": "down"}
# printed n: d21 from the Fig 5 legend (E) "n = 28"; d91 early 8 and late 14 from S3 Table. A group whose found
# markers do not number n has a marker hidden or a stray one, so its points are not returned.
N = {"d21": 28, "d91_early": 8, "d91_late": 14}
REST_AREA = 30     # leftover dark area (px) that could hide a marker; bracket corners and asterisk centres are < 30

# figure label -> (panel, group); one label per item and group (an item's group may be shared by two items)
LABELS = {
    "MDP d91_late (vs d21)": ("MDP", "d91_late"),
    "MDP d21": ("MDP", "d21"),
    "MDP d91_late (vs d91 early)": ("MDP", "d91_late"),
    "MDP d91_early": ("MDP", "d91_early"),
    "Peak d91_late": ("Peak", "d91_late"),
    "Peak d21": ("Peak", "d21"),
    "APA d91_late": ("APA", "d91_late"),
    "APA d21": ("APA", "d21"),
    "dVdt d91_late (vs d21)": ("dVdt", "d91_late"),
    "dVdt d21": ("dVdt", "d21"),
    "dVdt d91_late (vs d91 early)": ("dVdt", "d91_late"),
    "dVdt d91_early": ("dVdt", "d91_early"),
}


def _template(shape: str, full: bool = False) -> np.ndarray:
    yy, xx = np.mgrid[0:13, 0:13].astype(float)
    if shape == "circle":
        return ((xx - 6) ** 2 + (yy - 6) ** 2 <= 6.3 ** 2).astype(float)
    r = yy if shape == "up" else 12 - yy           # distance from the apex row
    half = 6.0 * (r + 0.5) / 13.0
    # for the fill, the 1 px apex row is left out: a triangle half a pixel off the grid renders it grey
    return ((np.abs(xx - 6) <= half) & ((r >= 1) | full)).astype(float)


def _segs(a):
    out, start = [], None
    for i, v in enumerate(list(a) + [False]):
        if v and start is None:
            start = i
        if not v and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def _calibration(m, p, scale, crop_top):
    """Tick rows: dark runs a few px left of the axis line, matched top to bottom to the printed labels."""
    col = m[:, p["axis"] - 5]
    r0, r1 = p["rows"]
    rows = [(a + b) / 2 for a, b in _segs(col[r0:r1]) if b - a <= 6]
    rows = [r + r0 for r in rows]
    if len(rows) != len(p["ticks"]):
        raise ValueError(f"found {len(rows)} ticks, expected {len(p['ticks'])}")
    return calibrate(list(zip(rows, p["ticks"]))), rows


def _ring(t):
    """Pixels 2-3 px outside a template, in a 25 x 25 frame centred on the template centre."""
    import cv2
    tt = np.zeros((25, 25), np.uint8)
    tt[6:19, 6:19] = t.astype(np.uint8)
    outer = cv2.dilate(tt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > 0
    inner = cv2.dilate(tt, np.ones((3, 3), np.uint8)) > 0
    ys, xs = np.nonzero(outer & ~inner)
    return ys - 12, xs - 12


def _markers(m, shape, x0, x1, y0, y1):
    """Greedy template fill: accept fill >= THR; or fill >= THR_ISOLATED when the ring around is all white
    (an isolated marker half a pixel off the grid; a cap/line junction always has dark pixels in its ring)."""
    import cv2
    t = _template(shape)
    ry, rx = _ring(_template(shape, full=True))
    score = cv2.filter2D(m.astype(np.float32), -1, (t / t.sum()).astype(np.float32),
                         borderType=cv2.BORDER_CONSTANT)
    sub = score[y0:y1, x0:x1].copy()
    found = []
    while True:
        iy, ix = np.unravel_index(np.argmax(sub), sub.shape)
        s = sub[iy, ix]
        if s < THR_ISOLATED:
            break
        x, y = ix + x0, iy + y0
        if s >= THR or m[ry + y, rx + x].sum() <= RING_DARK:
            found.append((x, y))
        sub[max(0, iy - 7):iy + 8, max(0, ix - 7):ix + 8] = 0   # one marker per 15 px window
    return found, t


def _stand_alone(found):
    out = []
    for i, (x, y) in enumerate(found):
        d = min([np.hypot(x - a, y - b) for j, (a, b) in enumerate(found) if j != i] or [99.0])
        out.append(d >= STAND_PX)
    return out


def _unexplained(m, found, t, xc, means, caps, x0, x1, y0, y1):
    """Dark pixels in the group's area explained neither by a found marker nor by its mean line, caps or
    vertical error-bar line: a sign of markers hidden in a clump."""
    import cv2
    cover = np.zeros(m.shape, np.uint8)
    for x, y in found:
        cover[y - 6:y + 7, x - 6:x + 7] = np.maximum(cover[y - 6:y + 7, x - 6:x + 7], t.astype(np.uint8))
    cover = cv2.dilate(cover, np.ones((5, 5), np.uint8))
    c = int(round(xc))
    for r in means:
        cover[int(r) - 3:int(r) + 4, c - 56:c + 57] = 1
    for r in caps:
        cover[int(r) - 4:int(r) + 5, c - 29:c + 30] = 1
    ends = list(means) + list(caps)
    if ends:
        cover[int(min(ends)) - 4:int(max(ends)) + 5, c - 3:c + 4] = 1
    rest = (m.astype(np.uint8) & (1 - cover))[y0:y1, x0:x1]
    # significance brackets, their legs and asterisks are strokes of 4 px or less: an opening removes them
    rest = cv2.morphologyEx(rest, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    return blobs(rest, min_area=REST_AREA)


def _bar(m, xc, y0, y1):
    """Rows of the mean line and of the caps: dark runs of those widths centred on the group."""
    mean_rows, cap_rows = [], []
    for y in range(y0, y1):
        for a, b in _segs(m[y, int(xc) - 70:int(xc) + 70]):
            a += int(xc) - 70
            b += int(xc) - 70
            w, c = b - a + 1, (a + b) / 2
            if abs(c - xc) <= 3:
                if MEAN_W[0] <= w <= MEAN_W[1]:
                    mean_rows.append(y)
                elif CAP_W[0] <= w <= CAP_W[1]:
                    cap_rows.append(y)
    blocks = lambda rows: [(rows[a] + rows[b]) / 2 for a, b in _runs_of(rows)]
    return blocks(mean_rows), blocks(cap_rows)


def _runs_of(rows):
    out, s = [], 0
    for i in range(1, len(rows) + 1):
        if i == len(rows) or rows[i] != rows[i - 1] + 1:
            out.append((s, i - 1))
            s = i
    return out


def _interval(cal, pos, unc):
    v = cal.value(pos)
    lo, hi = cal.interval(pos, unc)
    return [v, min(lo - cal.residual, v), max(hi + cal.residual, v)]


def read_panels(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128)
    out = {}
    for pname, p in PANELS.items():
        cal, ticks = _calibration(m, p, scale, fig.crop[1])
        top, bottom = int(min(ticks)) - 8, int(max(ticks)) - 3     # data rows: above the x axis line
        centres = sorted(p["groups"].values())
        for g, xc in p["groups"].items():
            i = centres.index(xc)
            x0 = int((centres[i - 1] + xc) / 2) if i else p["axis"] + 6
            x1 = int((centres[i + 1] + xc) / 2) if i + 1 < len(centres) else int(xc + (xc - centres[i - 1]) / 2)
            found, t = _markers(m, SHAPE[g], x0, x1, top, bottom)
            alone = _stand_alone(found)
            means, caps = _bar(m, xc, top, bottom + 3)
            rest = _unexplained(m, found, t, xc, means, caps, x0, x1, top, bottom)
            bar = {}
            if len(means) == 1:
                bar["mean"] = _interval(cal, means[0], UNC_PX)
                above = [c for c in caps if c < means[0]]
                below = [c for c in caps if c > means[0]]
                # a cap is trusted only with its partner the same distance below the mean (a row of touching
                # markers can make a run of cap width)
                if len(above) == 1 and len(below) == 1 and \
                        abs((means[0] - above[0]) - (below[0] - means[0])) <= 2.5:
                    bar["error"] = _interval(cal, above[0], UNC_PX)
            countable = all(alone) and not rest and len(found) == N[g]
            pts = []
            if countable:
                for x, y in sorted(found, key=lambda q: (q[1], q[0])):
                    v, lo, hi = _interval(cal, float(y), UNC_PX)
                    at = fig.to_page(x, y, scale)
                    pts.append({"value": v, "lo": lo, "hi": hi, "at": [at[0], at[1]]})
            out[(pname, g)] = {"points": pts, "countable": countable, "bar": bar,
                               "_debug": {"found": len(found), "overlapping": alone.count(False),
                                          "unexplained": len(rest), "means": means, "caps": caps,
                                          "cal_residual": cal.residual}}
    return out


def read(fig):
    panels = read_panels(fig)
    groups = {}
    for label, key in LABELS.items():
        g = panels[key]
        groups[label] = {"points": g["points"], "countable": g["countable"], "bar": g["bar"]}
    return {"groups": groups}
