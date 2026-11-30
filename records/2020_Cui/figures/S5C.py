"""fig. S5C (abb5067_SM.pdf p. 6): hEC direction (°) per marker, Mesh/Wave x −MS/+MS, day 14.

The page is one embedded raster image (about 200 dpi). Legend: open triangle = Mesh −MS, open square =
Mesh +MS, filled triangle = Wave −MS, filled square = Wave +MS (legend "△▲ −MS, □■ +MS"; open markers sit
over "Mesh", filled over "Wave"). No mean or error bar is drawn, although the legend says mean ± sd.

Method. The plot frame is the darkest column/row pair; the y axis is calibrated on the four labelled major
ticks (0, 30, 60, 90; the longer ticks left of the axis). Filled markers are the black pixels (grey < 100);
open markers are the grey outlines (grey < 200, away from the filled ones), closed and hole-filled. Each set
is eroded by 1 px and split into 4-connected components. Shape is told by how much of its bounding box a
marker fills (triangle about 0.5, square about 1). A component wider or taller than 1.5 markers is two or
more markers touching edge to edge or at a corner (none overlap); it is split into round(area / one square's
area) parts by k-means on its pixels (deterministic start along its long axis), and each part must again be
square-shaped; such points carry 1 px more uncertainty. Squares: centroid. Triangles: centre of the bounding
box; the interval adds h/6 px, the gap between bounding-box centre and centroid, since which one Origin
anchors on is not known. A square cut by the x axis is centred from its top edge and the median square height.
"""
import numpy as np
import cv2
from scipy import ndimage as ndi

from livinglit.figures.source import calibrate, point

DPI = 300
UNC_PX = 0.6
LEGEND_ROWS = 60      # px from crop top: the legend row lies above this (axis value above about 93)
MAJOR = [0, 30, 60, 90]
LABELS = {("tri", False): "Mesh −MS", ("sq", False): "Mesh +MS", ("tri", True): "Wave −MS",
          ("sq", True): "Wave +MS"}


def _frame(g):
    dark = g < 128
    col, row = dark.sum(0), dark.sum(1)
    h, w = g.shape
    xl = int(np.argmax(col[: w // 3]))
    xr = 2 * w // 3 + int(np.argmax(col[2 * w // 3:]))
    yt = int(np.argmax(row[: h // 4]))
    yb = 3 * h // 4 + int(np.argmax(row[3 * h // 4:]))
    return dark, xl, xr, yt, yb


def _major_ticks(dark, xl, yt):
    """Rows of the ticks left of the y axis; the longest four (the labelled ones), bottom to top."""
    stub = dark[:, xl - 8: xl - 2].sum(1)
    rows = [i for i in range(len(stub)) if stub[i] > 3 and i > yt + 3]
    groups, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 1:
            cur.append(r)
        else:
            groups.append(cur)
            cur = [r]
    groups.append(cur)
    ticks = []
    for gr in groups:
        c = int(round(np.mean(gr)))
        n = 0
        while xl - 1 - n >= 0 and dark[c, xl - 1 - n]:
            n += 1
        ticks.append((float(np.mean(gr)), n))
    longest = sorted(sorted(ticks, key=lambda t: -t[1])[: len(MAJOR)], key=lambda t: -t[0])  # bottom first
    minor = [t for t in ticks if t not in longest]
    if len(minor) != 3 or min(t[1] for t in longest) <= max(t[1] for t in minor):
        raise ValueError(f"tick pattern not as expected: {ticks}")
    return [t[0] for t in longest]


def _kmeans(pts, k, iters=100):
    """Deterministic k-means: start from k equal slices along the long axis."""
    c = pts.mean(0)
    _, _, vt = np.linalg.svd(pts - c, full_matrices=False)
    order = np.argsort((pts - c) @ vt[0])
    cent = np.array([pts[s].mean(0) for s in np.array_split(order, k)])
    for _ in range(iters):
        lab = np.argmin(((pts[:, None, :] - cent[None]) ** 2).sum(2), axis=1)
        new = np.array([pts[lab == j].mean(0) for j in range(k)])
        if np.allclose(new, cent):
            break
        cent = new
    return lab


def _describe(ys, xs):
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    w, h = x1 - x0 + 1, y1 - y0 + 1
    return dict(y0=int(y0), y1=int(y1), x0=int(x0), x1=int(x1), w=int(w), h=int(h),
                cx=float(xs.mean()), cy=float(ys.mean()), area=len(xs), fill=len(xs) / float(w * h))


def _markers(mask, filled):
    """Single markers of one set: 1-px eroded, 4-connected; touching ones split by area."""
    er = cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    lab, n = ndi.label(er)
    comps = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(xs) >= 20:
            comps.append((ys, xs, _describe(ys, xs)))
    size = np.median([max(d["w"], d["h"]) for _, _, d in comps])
    singles = [d for _, _, d in comps if max(d["w"], d["h"]) <= 1.5 * size]
    sq_area = np.median([d["area"] for d in singles if d["fill"] >= 0.75])
    out = []
    for ys, xs, d in comps:
        if max(d["w"], d["h"]) <= 1.5 * size:
            out.append(dict(d, shape="sq" if d["fill"] >= 0.75 else "tri", filled=filled, split=False))
            continue
        k = int(round(d["area"] / sq_area))
        pts = np.stack([xs, ys], 1).astype(float)
        lab_k = _kmeans(pts, k)
        for j in range(k):
            p = _describe(ys[lab_k == j], xs[lab_k == j])
            if p["fill"] < 0.75 or max(p["w"], p["h"]) > 1.3 * size:
                raise ValueError(f"touching markers at ({d['cx']:.0f}, {d['cy']:.0f}) do not split into squares")
            out.append(dict(p, shape="sq", filled=filled, split=True))
    return out


def read(fig):
    img, scale = fig.render(DPI)
    g = img.astype(int).mean(axis=2)
    dark, xl, xr, yt, yb = _frame(g)
    ticks = _major_ticks(dark, xl, yt)
    cal = calibrate([(fig.to_page(0, r, scale)[1], v) for r, v in zip(ticks, MAJOR)])

    inner = np.zeros_like(dark)
    inner[max(yt, LEGEND_ROWS) + 4: yb - 1, xl + 4: xr - 3] = True
    black = (g < 100) & inner
    lab, n = ndi.label(black)  # dark specks on open outlines (grey ~106 in places) are not filled markers
    sizes = ndi.sum(black, lab, range(1, n + 1))
    black = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 50])
    black = ndi.binary_fill_holes(black)
    grey = (g < 200) & inner & ~cv2.dilate(black.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    grey = cv2.morphologyEx(grey.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool)
    grey = ndi.binary_fill_holes(grey)
    marks = _markers(black, True) + _markers(grey, False)

    bottom = yb - 4  # lowest row an eroded marker can reach inside the frame
    sq_h = np.median([m["h"] for m in marks if m["shape"] == "sq" and not m["split"] and m["y1"] < bottom])
    misfit_px = cal.residual / abs(cal.slope) * scale if cal.slope else 0.0
    groups = {lab: {"points": [], "countable": True} for lab in LABELS.values()}
    for m in sorted(marks, key=lambda d: (d["x0"], d["y0"])):
        unc = UNC_PX + misfit_px
        if m["shape"] == "tri":
            cx, cy = (m["x0"] + m["x1"]) / 2, (m["y0"] + m["y1"]) / 2
            unc += (m["h"] + 2) / 6.0
        elif m["y1"] >= bottom:  # cut by the x axis
            cx, cy = m["cx"], m["y0"] + (sq_h - 1) / 2
            unc += 1.0
        else:
            cx, cy = m["cx"], m["cy"]
        if m["split"]:
            unc += 1.0
        px, py = fig.to_page(cx, cy, scale)
        groups[LABELS[(m["shape"], m["filled"])]]["points"].append(point(cal, py, unc / scale, (px, py)))
    for gr in groups.values():
        gr["points"].sort(key=lambda p: -p["value"])
    return {"groups": groups}
