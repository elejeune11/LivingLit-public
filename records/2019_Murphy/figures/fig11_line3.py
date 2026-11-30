"""Fig. 11a–d (main article, page 14): dot plots for MSN02-4 hCMs with the second hCSC line, 1.0 Hz pacing.

a developed force, b +dF/dt, c −dF/dt at day 6; d developed force at days 8 and 10. Axes "(normalized)",
values normalised to mean control hECTs (legend).

Raster figure (one embedded image at 300 dpi). Red filled circles = hCM-only control, blue filled triangles =
hCSC-supplemented (legend). In a–c Control is the left category and Supplemented the right (printed axis
labels); in d the order is Day 8 control, Day 8 supplemented, Day 10 control, Day 10 supplemented (printed
"Day 8" / "Day 10" labels under each pair, colours by legend). Tick labels are part of the image, so tick VALUES
are the printed labels (a, b 0..20 step 5; c 0..25 step 5; d 0..15 step 5) and tick POSITIONS are the dark tick
marks left of each y axis; the lowest tick coincides with the x axis. Panels are split at blank page columns
and rows (XS, YS).

Categories are located from the mean lines (they have no x-axis ticks in d): rows whose dark pixels near one
x position number at least MIN_LINE_PX and are centred on it. Per category the widest rows are the mean line and
the line rows at the top end of the vertical SD line (followed up from the mean through dark or marker pixels,
so the significance asterisks above the bar are skipped) are the upper SD cap. Where the cap touches the mean
line (the controls' small SDs) the visible cap rows are only part of a 4-px line, so the error interval is
widened by LINE_PX / 2. The dark mask excludes red-marker pixels (their mean intensity is under the dark
threshold), so markers drawn over a line only split its run (joined across GAP_PX). Markers: colour masks opened with a 3x3 kernel (removes anti-aliased fringes along
black lines); each marker's position is the centre of its bounding box; a marker belongs to the nearest
category of its colour. Blobs above the top tick (the legend in a) are excluded. A colour blob much larger than
one marker means touching markers: that group is returned as a bar only, with countable false.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, dark_mask, point

DPI = 300
RED = (255, 39, 2)
BLUE = (64, 97, 224)
MIN_LINE_PX = 25  # dark pixels in a row for a bar line (asterisks and the vertical SD line have fewer)
LINE_PX = 4  # thickness of the black bar lines at 300 dpi
GAP_PX = 25  # a marker drawn over a bar line splits its dark run by less than this
TOP_MARGIN_PX = 2  # bar rows are searched from just above the top tick (panel a's legend text ends 5 px above it)
VLINE_SEARCH_PX = 12  # the SD line lies within this of the mean-line centre
CENTRE_TOL_PX = 10  # markers drawn over line ends shift a row's apparent centre by up to this
MEAN_FRACTION = 0.75  # rows at least this fraction of the widest are mean-line rows
CLUSTER_PX = 50  # line pieces of one category (split by markers) lie closer than this; categories are >100 px apart
XS, YS = 299.0, 252.0  # page points separating the panel columns and rows (blank in the image)
DAY6 = [("ctrl_d6", RED), ("csc_d6", BLUE)]
# panel name -> (sub-rectangle in page points, tick values bottom to top, slots left to right)
PANELS = {
    "DF_d6": ((None, None, XS, YS), [0, 5, 10, 15, 20], DAY6),
    "pdFdt_d6": ((XS, None, None, YS), [0, 5, 10, 15, 20], DAY6),
    "ndFdt_d6": ((None, YS, XS, None), [0, 5, 10, 15, 20, 25], DAY6),
    "DF": ((XS, YS, None, None), [0, 5, 10, 15],
           [("ctrl_d8", RED), ("csc_d8", BLUE), ("ctrl_d10", RED), ("csc_d10", BLUE)]),
}


def _runs(v):
    out, st = [], None
    for i, b in enumerate(list(v) + [False]):
        if b and st is None:
            st = i
        if not b and st is not None:
            out.append((st, i - 1))
            st = None
    return out


def _longest(v):
    return max([b - a + 1 for a, b in _runs(v)] or [0])


def _opened(mask):
    import cv2
    return cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)


def _blocks(rows):
    out = []
    for r in rows:
        if out and r[0] - out[-1][-1][0] <= 1:
            out[-1].append(r)
        else:
            out.append([r])
    return out


def _panel(fig, img, scale, rect, values, slots):
    c = fig.crop
    rect = [c[i] if v is None else v for i, v in enumerate(rect)]
    X0, Y0 = int((rect[0] - c[0]) * scale), int((rect[1] - c[1]) * scale)
    X1, Y1 = int((rect[2] - c[0]) * scale), int((rect[3] - c[1]) * scale)
    sub = img[Y0:Y1, X0:X1]
    # the red markers' mean intensity (~99) falls under the dark threshold: they are not lines
    dark = dark_mask(sub) & ~colour_mask(sub, RED, 90)
    vlen = [_longest(dark[:, x]) for x in range(dark.shape[1])]
    axis_cols = [x for x, L in enumerate(vlen) if L >= max(vlen) - 2]
    ax_left, ax_right = min(axis_cols), max(axis_cols)
    hlen = [_longest(dark[y, :]) for y in range(dark.shape[0])]
    axis_rows = [y for y, L in enumerate(hlen) if L >= max(hlen) - 2]
    ax_top, ax_bottom = min(axis_rows), max(axis_rows)
    ticks = sorted(((a + b) / 2 for a, b in _runs(dark[:, ax_left - 6])), reverse=True)
    if len(ticks) != len(values):
        raise ValueError(f"expected {len(values)} y ticks, found {len(ticks)}")
    if abs(ticks[0] - (ax_top + ax_bottom) / 2) > 1.5:
        raise ValueError("lowest tick is not at the x axis")
    cal = calibrate([(Y0 + t, v) for t, v in zip(ticks, values)])
    unc = RASTER_UNCERTAINTY_PX_300DPI + cal.residual / abs(cal.slope)
    top_tick = ticks[-1]
    # mean lines: rows' long dark runs right of the y axis, above the x axis
    runs = []
    for y in range(int(top_tick) - TOP_MARGIN_PX, ax_top - 3):
        segs = []  # dark runs of one row, joined across gaps of up to GAP_PX (a marker drawn over a line)
        for a, b in _runs(dark[y, ax_right + 3:]):
            if segs and a - segs[-1][1] <= GAP_PX:
                segs[-1][1] = b
            else:
                segs.append([a, b])
        for a, b in segs:
            if b - a + 1 >= 60:
                runs.append((ax_right + 3 + (a + b) / 2, y, b - a + 1))
    cents = []  # runs whose centres chain within CLUSTER_PX belong to one category
    for r in sorted(runs):
        if cents and r[0] - cents[-1][-1][0] <= CLUSTER_PX:
            cents[-1].append(r)
        else:
            cents.append([r])
    # a category's centre: the median centre of its widest runs (the mean line; markers can cut short caps)
    cats = [float(np.median([x for x, _, w in g if w >= max(q[2] for q in g) - 3])) for g in cents]
    if len(cats) != len(slots):
        raise ValueError(f"expected {len(slots)} categories, found {len(cats)}: {cats}")
    # refine each centre to the column of the vertical SD line: the longest vertical dark run near it
    band = dark[int(top_tick) - TOP_MARGIN_PX:ax_top - 3]
    cats = [float(max(range(int(c) - VLINE_SEARCH_PX, int(c) + VLINE_SEARCH_PX + 1),
                      key=lambda x: (_longest(band[:, x]), -abs(x - c)))) for c in cats]
    half = min(80, min(b - a for a, b in zip(cats, cats[1:])) / 2)
    masks = {RED: _opened(colour_mask(sub, RED, 90)), BLUE: _opened(colour_mask(sub, BLUE, 90))}
    found = {col: [b for b in blobs(m, 20) if b["y"] > top_tick - 5 and b["y"] < ax_top - 2 and b["x"] > ax_right]
             for col, m in masks.items()}
    out = {}
    for (g, colour), cx in zip(slots, cats):
        lo_x, hi_x = int(cx - half), int(cx + half)
        rows = []
        for y in range(int(top_tick) - TOP_MARGIN_PX, ax_top - 3):
            xs = np.nonzero(dark[y, lo_x:hi_x])[0]
            # a bar line crosses the SD line (or a marker drawn over it) and is roughly centred on it
            on_line = dark[y, int(cx) - 1:int(cx) + 2].any() or colour_mask(sub[y:y + 1, int(cx) - 1:int(cx) + 2], colour, 90).any()
            if len(xs) >= MIN_LINE_PX and on_line and abs(lo_x + (xs.min() + xs.max()) / 2 - cx) < CENTRE_TOL_PX:
                rows.append((y, xs.max() - xs.min()))
        if not rows:
            raise ValueError(f"no bar lines for {g}")
        widest = max(w for _, w in rows)
        # mean-line rows: markers can shorten a row of it, and the caps are about half its width
        mean_rows = [y for y, w in rows if w >= MEAN_FRACTION * widest]
        my = (min(mean_rows) + max(mean_rows)) / 2
        # top end of the vertical SD line: walk up from the mean through dark or marker-coloured pixels
        cols = slice(int(round(cx)) - 1, int(round(cx)) + 2)
        passable = dark[:, cols].any(axis=1) | colour_mask(sub[:, cols], colour, 90).any(axis=1)
        ty = min(mean_rows)
        while ty > 0 and passable[ty - 1]:
            ty -= 1
        first = next(b for b in _blocks(rows) if b[-1][0] >= ty)  # skips asterisks above the bar
        cap = [y for y, _ in first if y < min(mean_rows)]
        merged = any(y in mean_rows for y, _ in first)
        eunc = unc + (LINE_PX / 2 if merged else 0)
        m = point(cal, Y0 + my, unc, fig.to_page(X0 + cx, Y0 + my, scale))
        bar = {"mean": [m["value"], m["lo"], m["hi"]]}
        if cap:  # no separate cap rows: the upper SD end is not readable, so no error is returned
            cy = (min(cap) + max(cap)) / 2
            e = point(cal, Y0 + cy, eunc, fig.to_page(X0 + cx, Y0 + cy, scale))
            bar["error"] = [e["value"], e["lo"], e["hi"]]
        same = [cats[i] for i, s in enumerate(slots) if s[1] == colour]
        mks = [b for b in found[colour] if min(same, key=lambda q: abs(q - b["x"])) == cx]
        areas = sorted(b["area"] for b in mks)
        alone = bool(mks) and all(b["area"] < 1.5 * areas[len(areas) // 2] for b in mks)
        if not alone:
            out[g] = {"points": [], "countable": False, "bar": bar}
            continue
        pts = []
        for b in sorted(mks, key=lambda b: (b["x"], b["y"])):
            bx, by, bw, bh = b["box"]
            py = Y0 + by + (bh - 1) / 2
            pts.append(point(cal, py, unc, fig.to_page(X0 + bx + (bw - 1) / 2, py, scale)))
        out[g] = {"points": pts, "countable": True, "bar": bar}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    groups = {}
    for name, (rect, values, slots) in PANELS.items():
        for g, v in _panel(fig, img, scale, rect, values, slots).items():
            groups[f"{name.split('_')[0]}_{g}"] = v
    return {"groups": groups}
