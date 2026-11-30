"""Fig. S3a,b (SI p. S4): aggregate Feret diameter (a) and degree of sphericity (b), d11/d20/d28, CM+ECM vs CM.

The panel is one raster image (~200 dpi native). Each group plots ~250 dots whose cores overlap, so the dots do
not each stand alone and are not read (countable: false). What is read is the black mean line and the black upper
SD cap of each group. Axis calibration: the y tick marks left of each y axis, matched to the printed tick labels
(a: 0-500 by 100; b: 0.2-1.0 by 0.2), bottom to top. Groups sit left to right as d11, d20, d28, each
CM+ECM (light blue, legend first) then CM (dark blue).
"""
import numpy as np

from livinglit.figures.source import calibrate, point

DPI = 300
NATIVE_PX = 424.9 / 1180 * DPI / 72      # one pixel of the embedded image, in render px (~1.5)
UNC_PX = 0.5 * NATIVE_PX                  # half a native pixel for the centre of an anti-aliased line
BLACK = 90                                # max channel below this is black ink (the blue dots are not)
ORDER = ["E11", "C11", "E20", "C20", "E28", "C28"]
PANELS = {"feret": [0, 100, 200, 300, 400, 500], "sph": [0.2, 0.4, 0.6, 0.8, 1.0]}
MEAN_W = (55, 75)                         # mean line width, render px
CAP_W = (22, 36)                          # SD cap width, render px
MIN_RUN = 15                              # shorter black runs are the vertical error bar (~4 px)


def _runs(m):
    out, start = [], None
    for i, v in enumerate(list(m) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def _lines(blk, x0, x1, y0, y1):
    """Horizontal black lines: per-row runs clustered over adjacent rows by overlapping x; (xc, yc, width)."""
    clusters = []
    for y in range(y0, y1):
        for a, b in _runs(blk[y, x0:x1]):
            a, b = a + x0, b + x0
            if b - a + 1 < MIN_RUN:                       # the vertical error bar, not a horizontal line
                continue
            for c in clusters:
                if c["last"] == y - 1 and a <= c["b"] and b >= c["a"]:
                    c["rows"].append((y, a, b))
                    c["last"] = y
                    break
            else:
                clusters.append({"rows": [(y, a, b)], "last": y, "a": a, "b": b})
    out = []
    for c in clusters:
        w = max(b - a + 1 for _, a, b in c["rows"])
        full = [(y, a, b) for y, a, b in c["rows"] if b - a + 1 >= 0.8 * w]
        a = int(np.median([r[1] for r in full]))
        b = int(np.median([r[2] for r in full]))
        xc = (a + b) / 2
        # line centre: mid-row of the black run in each column of the line, away from the vertical error bar
        ys = []
        top, bot = min(r[0] for r in c["rows"]) - 2, max(r[0] for r in c["rows"]) + 3
        for x in range(a + 2, b - 1):
            if abs(x - xc) <= 4:
                continue
            col = [y for y in range(top, bot) if blk[y, x]]
            if col:
                ys.append((min(col) + max(col)) / 2)
        if ys:
            out.append((xc, float(np.median(ys)), w))
    return out


def _panel(fig, img, scale, blk, xlo, xhi, ticks):
    cols = blk[:, xlo:xhi].sum(axis=0)
    ax = xlo + int(np.argmax(cols))                       # y axis: the longest black column
    while blk[:, ax - 1].sum() > 0.9 * cols.max():
        ax -= 1                                           # left edge of the axis line
    marks = [((a + b) / 2, None) for a, b in _runs(blk[:, ax - 14:ax - 2].all(axis=1))]
    if len(marks) != len(ticks):
        raise ValueError(f"found {len(marks)} y ticks, expected {len(ticks)}")
    marks = [(fig.to_page(0, y, scale)[1], v) for (y, _), v in zip(marks, sorted(ticks, reverse=True))]
    cal = calibrate(marks)
    unc_pt = UNC_PX / scale + cal.residual / abs(cal.slope)
    y_axis = max(range(blk.shape[0]), key=lambda y: blk[y, ax:xhi].sum())   # x axis row
    lines = _lines(blk, ax + 10, xhi, 0, y_axis - 3)
    means = [l for l in lines if MEAN_W[0] <= l[2] <= MEAN_W[1]]
    caps = [l for l in lines if CAP_W[0] <= l[2] <= CAP_W[1]]
    groups = []
    for xc, yc, _ in means:
        mine = [c for c in caps if abs(c[0] - xc) <= 6]
        above = [c for c in mine if c[1] < yc]
        below = [c for c in mine if c[1] > yc]
        if above and below:                              # a mean line has an SD cap above and below it
            groups.append((xc, yc, max(above, key=lambda c: c[1])))
    if len(groups) != len(ORDER):
        raise ValueError(f"found {len(groups)} mean lines with SD caps, expected {len(ORDER)}")
    out = {}
    for label, (xc, yc, cap) in zip(ORDER, sorted(groups)):
        px, py = fig.to_page(xc, yc, scale)
        m = point(cal, py, unc_pt, (px, py))
        cx, cy = fig.to_page(cap[0], cap[1], scale)
        e = point(cal, cy, unc_pt, (cx, cy))
        out[label] = {"points": [], "countable": False,
                      "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    blk = img.max(axis=2) < BLACK
    mid = img.shape[1] // 2 + 100                        # the gap between panel a and panel b
    a = _panel(fig, img, scale, blk, 0, mid, PANELS["feret"])
    b = _panel(fig, img, scale, blk, mid, img.shape[1], PANELS["sph"])
    groups = {f"feret {k}": v for k, v in a.items()}
    groups.update({f"sph {k}": v for k, v in b.items()})
    return {"groups": groups}
