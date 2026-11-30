"""Helpers for this paper's raster scatter-bar panels (Fig. S4): marker fitting, axis ticks, bars and error caps.

Markers are found by fitting their shape (disc or square of the marker's size) rather than by blobs, because black
error-bar lines are drawn over them and some markers touch: a centre is feasible where the shape's interior holds
no white pixel and the shape is mostly marker-coloured. Feasible centres form one cluster per marker; the cluster's
centre is the reading and its half-extent is added to the reading's interval. A cluster wider than a marker's
tolerance means markers overlap (they do not stand alone) and the group is not countable.
"""
import cv2
import numpy as np

UP = 4  # sub-pixel grid: centres every 1/UP px


def ink(img):
    i = img.astype(int)
    return i.min(axis=2) < 200


def neutral_ink(img):
    """Black or grey ink (lines, bars, black markers): not white, little colour."""
    i = img.astype(int)
    return (i.min(axis=2) < 200) & ((i.max(axis=2) - i.min(axis=2)) < 60)


def runs(idx):
    """Consecutive runs of integer indices, as [first, last]."""
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out


def y_axis_ticks(img, n_ticks, x_max_frac=0.45):
    """Row centres of the drawn y tick marks (top to bottom) and the axis column."""
    dark = img.astype(int).max(axis=2) < 90
    w = int(img.shape[1] * x_max_frac)
    axis_x = int(np.argmax(dark[:, :w].sum(axis=0)))
    on_axis = dark[:, axis_x - 1:axis_x + 2].any(axis=1)  # rows along the drawn y axis
    strip = dark[:, axis_x - 10:axis_x - 2].sum(axis=1)
    ticks = [(a + b) / 2 for a, b in runs([i for i, c in enumerate(strip) if c >= 6 and on_axis[i]])]
    if len(ticks) != n_ticks:
        raise ValueError(f"expected {n_ticks} y ticks, found {len(ticks)}")
    return ticks, axis_x


def x_axis(img, axis_x, zero_y):
    """Group centres from the tick marks drawn below the x axis line (right of the y axis)."""
    dark = img.astype(int).max(axis=2) < 90
    z = int(round(zero_y))
    rows = dark[z + 4:z + 12, axis_x + 5:]
    cols = [i + axis_x + 5 for i, c in enumerate(rows.sum(axis=0)) if c >= 6]
    return [(a + b) / 2 for a, b in runs(cols)]


def _kernel(shape, size, shrink):
    r = size / 2 - shrink
    n = int(np.ceil(size / 2 * UP)) * 2 + 1
    c = (n - 1) / 2
    yy, xx = np.mgrid[0:n, 0:n]
    dx, dy = (xx - c) / UP, (yy - c) / UP
    if shape == "disc":
        k = (dx ** 2 + dy ** 2) <= r ** 2
    elif shape == "triangle":  # apex up, base and height `size` (shrunk by `shrink` all round), centred on its box
        k = (np.abs(dy) <= r) & (np.abs(dx) <= (dy + r) / 2)
    else:
        k = (np.abs(dx) <= r) & (np.abs(dy) <= r)
    return k.astype(np.float32)


def fit_markers(colour, white, shape, size, region, max_extent=2.0, min_fill=0.5):
    """Marker centres in px: [(x, y, half_extent_y, extent)] within region (x0, y0, x1, y1).

    colour: pixels of the marker's colour; white: background pixels (neither marker nor drawn line).
    A centre is feasible when the shape shrunk by 1.2 px holds no white pixel and at least min_fill of the
    shape is marker colour. Each connected cluster of feasible centres is one marker.
    """
    x0, y0, x1, y1 = region
    pad = int(np.ceil(size)) + 2
    sl = (slice(max(y0 - pad, 0), y1 + pad), slice(max(x0 - pad, 0), x1 + pad))
    oy, ox = sl[0].start, sl[1].start
    up = lambda m: np.kron(m[sl].astype(np.float32), np.ones((UP, UP), np.float32))
    C, W = up(colour), up(white)
    full, inner = _kernel(shape, size, 0.0), _kernel(shape, size, 1.2)
    w_in = cv2.filter2D(W, -1, inner, borderType=cv2.BORDER_CONSTANT)
    c_in = cv2.filter2D(C, -1, full, borderType=cv2.BORDER_CONSTANT) / full.sum()
    feas = (w_in < 0.5) & (c_in >= min_fill)
    # keep centres inside the region only
    yy, xx = np.mgrid[0:feas.shape[0], 0:feas.shape[1]]
    px, py = ox + (xx + 0.5) / UP - 0.5, oy + (yy + 0.5) / UP - 0.5
    feas &= (px >= x0) & (px <= x1) & (py >= y0) & (py <= y1)
    n, lab = cv2.connectedComponents(feas.astype(np.uint8), connectivity=8)
    out = []
    for i in range(1, n):
        m = lab == i
        xs, ys = px[m], py[m]
        ext = max(xs.max() - xs.min(), ys.max() - ys.min())
        out.append((float(xs.mean()), float(ys.mean()), float((ys.max() - ys.min()) / 2), float(ext)))
    return sorted(out, key=lambda t: t[1])


def unexplained(colour, markers, shape, size, region, margin=1.5):
    """Marker-colour pixels in region not inside any fitted marker (grown by margin): count."""
    x0, y0, x1, y1 = region
    ys, xs = np.nonzero(colour[y0:y1 + 1, x0:x1 + 1])
    ys, xs = ys + y0, xs + x0
    left = np.ones(len(xs), bool)
    r = size / 2 + margin
    for mx, my, _, _ in markers:
        dx, dy = xs - mx, ys - my
        if shape == "disc":
            inside = dx ** 2 + dy ** 2 <= r ** 2
        elif shape == "triangle":
            inside = (np.abs(dy) <= r) & (np.abs(dx) <= (dy + r) / 2 + margin)
        else:
            inside = (np.abs(dx) <= r) & (np.abs(dy) <= r)
        left &= ~inside
    return int(left.sum())


def bar_top_and_cap(line, cx, zero_y, top_y, bar_half=(38, 50), cap_len=(35, 60), cover=None, gap=0):
    """Bar top row and upper error-cap row (px) for the bar centred on column cx.

    line: black or grey line pixels (markers in colour excluded). Bar edges are the outermost columns within
    bar_half[1] of cx whose line run reaches the x axis; the bar top is the topmost run of rows filled across
    >= 95 % of the span between the edges. The upper cap is the topmost run of rows above the bar top whose
    line run through cx is cap_len long (brackets are longer, markers shorter).
    """
    z = int(round(zero_y)) - 3
    lo, hi = int(cx - bar_half[1]), int(cx + bar_half[1])
    edge_cols, reach = [], 0
    filled = line if cover is None else (line | cover)  # markers drawn over the bar count as filled
    for x in range(lo, hi + 1):
        if abs(x - cx) < bar_half[0] - 6:
            continue
        col = filled[:z, x]
        k = 0
        while z - 1 - k >= 0 and col[z - 1 - k]:
            k += 1
        if k >= 8:
            edge_cols.append(x)
            reach = max(reach, k)
    if not edge_cols:
        raise ValueError(f"no bar edges near x={cx}")
    left = max(c for c in edge_cols if c < cx)
    right = min(c for c in edge_cols if c > cx)
    # outermost edge columns of each side's edge line
    lft = min(c for c in edge_cols if c <= left and left - c < 8)
    rgt = max(c for c in edge_cols if c >= right and c - right < 8)
    fill = filled[:, lft:rgt + 1].mean(axis=1)
    # the bar top joins the edges: search from the highest row the edge lines reach (brackets above are excluded)
    rows = [y for y in range(z - reach - 2, z) if fill[y] >= 0.95]
    top = runs(rows)[0]
    bar_y = (top[0] + top[1]) / 2
    cap_rows = []
    c = int(round(cx))
    for y in range(int(top_y) - 5, top[0]):
        row = filled[y]  # a cap drawn under a marker continues through it
        # run through any of cx-1..cx+1
        start = next((s for s in (c, c - 1, c + 1) if row[s]), None)
        if start is None:
            continue
        # extend both ways, bridging gaps of up to `gap` px (antialiased seams where a marker is drawn over the cap)
        a = start
        while any(a - j >= 0 and row[a - j] for j in range(1, gap + 2)):
            a -= next(j for j in range(1, gap + 2) if row[a - j])
        b = start
        while any(b + j < len(row) and row[b + j] for j in range(1, gap + 2)):
            b += next(j for j in range(1, gap + 2) if b + j < len(row) and row[b + j])
        if cap_len[0] <= b - a + 1 <= cap_len[1] and abs((a + b) / 2 - cx) < 6:
            cap_rows.append(y)
    if not cap_rows:
        raise ValueError(f"no upper error cap above the bar at x={cx}")
    cap = runs(cap_rows)[0]
    return bar_y, (cap[0] + cap[1]) / 2, (lft, rgt), top, cap
