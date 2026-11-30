"""Fig. 4b (cell aspect ratio), 4d (cell size, sq µm), 4e (sarcomere length, µm) and 4f (sarcomere index),
Cytochalasin D column (third column of panels b–f, main text page 7): Control (DMSO), 10 µM and 20 µM.

Same drawing as the Blebbistatin and Y27632 columns (figures/f4_bleb.py, figures/f4_y27632.py): box plots (whisker
caps at the lowest and highest points) with every point drawn as its own filled vector disc (a path of four Bézier
curves, about 1.15 pt wide). In b, d, f each disc carries an outline ring drawn as four quarter-ring pieces (about
0.7 pt wide); each category must hold exactly four pieces per disc. In e each disc carries one ring path (1.44 pt
wide); each category must hold one ring per disc.

All text, tick labels included, is drawn as outlines (no words on the page). Panels b, c, d, f have a vector
y axis (tall thin black rectangle) with vector tick marks (short black rectangles at the axis), matched in order
to the printed tick labels (TICKS below). This column's labels differ from the other columns (d: 0–3000,
f: 0.000–0.020); they were identified by matching each outlined glyph's path to the same glyph in the Y27632
column's labels, and agree with the page as printed. Panel e's axes and tick marks are part of a raster image
(about 300 dpi) lying under the vector points and boxes, so its y axis is calibrated from the raster tick marks:
the darkest column left of the plot is the axis line; the tick marks are the dark row runs just right of it, each
located by its darkness-weighted centre row, matched in order to the printed labels (0, 1, 2, 3). The bottom tick
merges with the x axis line, whose centre is the 0 position.

Categories are the three boxes, in printed order Control, 10 µM, 20 µM from left to right (box centre = centre of
the median bar). The colours differ between panels (in d Control is green, 10 µM blue, 20 µM red), so a point
belongs to the box nearest in x, and every box must hold points of its own colour only.

Box statistics: the box frame is a filled outline path; its line width equals the height of the median bar, and
q3 / q1 are the frame edges moved half a line width inward. Median and whisker caps are filled rectangles (centre
taken). A cap that is not drawn (a lowest point on the x axis) gives no whisker_lo.

Panel c (nucleus aspect ratio) lies inside the crop but is not read: its only item (F4c_CytoD_NAR) is omnibus.
"""
import numpy as np

from livinglit.figures.source import calibrate, point

UNC_PT = 0.5
RASTER_UNC_PT = 0.6 * 72 / 300  # 0.6 px at the image's ~300 dpi
CATS = ["ctrl", "c10", "c20"]  # left to right
TICKS = {  # tick labels printed beside the y axis, bottom to top
    "b": [0, 1, 2, 3, 4, 5],
    "c": [0, 1, 2, 3],
    "d": [0, 1000, 2000, 3000],
    "e": [0, 1, 2, 3],
    "f": [0.000, 0.005, 0.010, 0.015, 0.020],
}
VECTOR_PANELS = ["b", "c", "d", "f"]  # vector y axes, top to bottom
E_AXIS_SEARCH = (331, 341)  # page x range (pt) holding panel e's raster y axis line, between tick labels and plot
LABELS = {  # label -> (panel, group)
    "b.c10vctrl.c10": ("b", "c10"), "b.c10vctrl.ctrl": ("b", "ctrl"),
    "b.c20vctrl.c20": ("b", "c20"), "b.c20vctrl.ctrl": ("b", "ctrl"),
    "d.c10vctrl.c10": ("d", "c10"), "d.c10vctrl.ctrl": ("d", "ctrl"),
    "d.c20vctrl.c20": ("d", "c20"), "d.c20vctrl.ctrl": ("d", "ctrl"),
    "e.c10vctrl.c10": ("e", "c10"), "e.c10vctrl.ctrl": ("e", "ctrl"),
    "e.c20vctrl.c20": ("e", "c20"), "e.c20vctrl.ctrl": ("e", "ctrl"),
    "f.c10vctrl.c10": ("f", "c10"), "f.c10vctrl.ctrl": ("f", "ctrl"),
    "f.c20vctrl.c20": ("f", "c20"), "f.c20vctrl.ctrl": ("f", "ctrl"),
}


def _black(c):
    return c is not None and len(c) == 3 and max(c) < 0.02


def _white(c):
    return c is not None and len(c) == 3 and min(c) > 0.98


def _same(a, b, tol=0.03):
    return max(abs(x - y) for x, y in zip(a, b)) <= tol


def _kinds(d):
    return "".join(it[0] for it in d["items"])


def _vector_axes(ds):
    fills = [d for d in ds if d["type"] == "f"]
    small = [d["rect"] for d in fills if _black(d.get("fill")) and _kinds(d) == "re"]
    yaxes = sorted((r for r in small if r.width < 0.8 and r.height > 50), key=lambda r: r.y0)
    if len(yaxes) != len(VECTOR_PANELS):
        raise ValueError(f"expected {len(VECTOR_PANELS)} vector y axes, found {len(yaxes)}")
    out = {}
    for name, ax in zip(VECTOR_PANELS, yaxes):
        yt = sorted(((r.y0 + r.y1) / 2 for r in small if r.height < 0.8 and 1.2 < r.width < 2.2
                     and abs(r.x0 - ax.x0) < 2 and ax.y0 - 1 < r.y0 < ax.y1 + 1), reverse=True)
        if len(yt) != len(TICKS[name]):
            raise ValueError(f"{name}: {len(yt)} y tick marks for {len(TICKS[name])} printed labels")
        out[name] = {"cal": calibrate(list(zip(yt, TICKS[name]))), "x0": ax.x1, "top": ax.y0 - 10,
                     "base": yt[0], "unc": UNC_PT}
    return out


def _raster_axis(fig, top, bottom):
    """Panel e: y axis line and tick marks from the raster image under the vector drawing."""
    img, s = fig.render(600)
    g = img.astype(float).mean(axis=2)
    cx0 = fig.crop[0]
    r0, r1 = int((top - fig.crop[1]) * s), int((bottom - fig.crop[1]) * s)
    c0, c1 = int((E_AXIS_SEARCH[0] - cx0) * s), int((E_AXIS_SEARCH[1] - cx0) * s)
    cols = g[r0:r1, c0:c1].mean(axis=0)
    dark = np.where(cols < 150)[0]
    if len(dark) == 0:
        raise ValueError("e: no raster y axis line")
    ax_right = cx0 + (c0 + dark.max() + 1) / s
    b0, b1 = int((ax_right + 0.15 - cx0) * s), int((ax_right + 1.5 - cx0) * s)
    w = 255 - g[r0:r1, b0:b1].mean(axis=1)
    rows = np.where(w > 30)[0]
    runs, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 1:
            cur.append(r)
        else:
            runs.append(cur)
            cur = [r]
    runs.append(cur)
    yt = sorted((fig.crop[1] + (r0 + float(np.average(run, weights=w[run])) + 0.5) / s for run in runs),
                reverse=True)
    if len(yt) != len(TICKS["e"]):
        raise ValueError(f"e: {len(yt)} raster tick marks for {len(TICKS['e'])} printed labels")
    return {"cal": calibrate(list(zip(yt, TICKS["e"]))), "x0": ax_right, "top": top, "base": yt[0],
            "unc": UNC_PT + RASTER_UNC_PT}


def _inside(r, p):
    return p["x0"] < r.x0 and r.x1 < p["x0"] + 95 and p["top"] < r.y0 and r.y1 < p["base"] + 1.5


def _boxes(ds, p):
    """Median bars (the widest coloured rectangles, one per box), left to right."""
    meds = [d for d in ds if d["type"] == "f" and _kinds(d) == "re" and _inside(d["rect"], p)
            and not _black(d.get("fill")) and not _white(d.get("fill")) and d["rect"].width > 12
            and d["rect"].height < 1]
    meds = sorted(meds, key=lambda d: d["rect"].x0)
    if len(meds) != len(CATS):
        raise ValueError(f"{len(meds)} median bars")
    return [((d["rect"].x0 + d["rect"].x1) / 2, d["fill"]) for d in meds]


def _markers(ds, name, p, boxes):
    per = {c: [] for c in CATS}
    rings = {c: 0 for c in CATS}
    for d in ds:
        r = d["rect"]
        f = d.get("fill")
        if d["type"] != "f" or not _inside(r, p) or f is None or _black(f) or _white(f):
            continue
        k = _kinds(d)
        xc = (r.x0 + r.x1) / 2
        i = min(range(len(CATS)), key=lambda j: abs(boxes[j][0] - xc))
        is_disc = k == "cccc" and 1.0 < r.width < 1.3 and 1.0 < r.height < 1.3
        is_ring = (k == "lcccclccccl" and 1.3 < r.width < 1.6) if name == "e" else \
            (k in ("clcl", "clccl", "cclcl") and r.width < 0.8 and r.height < 0.8)
        if not (is_disc or is_ring):
            continue
        if abs(boxes[i][0] - xc) > 10:
            raise ValueError(f"{name}: marker at x={xc:.2f} is beside no box")
        if not _same(f, boxes[i][1]):
            raise ValueError(f"{name} {CATS[i]}: marker colour {f} differs from its box")
        if is_disc:
            per[CATS[i]].append((xc, (r.y0 + r.y1) / 2))
        else:
            rings[CATS[i]] += 1
    for c in CATS:
        need = len(per[c]) * (1 if name == "e" else 4)
        if rings[c] != need:
            raise ValueError(f"{name} {c}: {rings[c]} ring pieces for {len(per[c])} discs")
    return per


def _box(ds, p, xc, rgb):
    mine = [d for d in ds if d["type"] == "f" and d.get("fill") and _same(d["fill"], rgb) and _inside(d["rect"], p)
            and abs((d["rect"].x0 + d["rect"].x1) / 2 - xc) < 1.5 and d["rect"].width > 2]
    frames = [d for d in mine if _kinds(d).startswith("l") and set(_kinds(d).rstrip("re")) == {"l"}
              and _kinds(d).count("r") <= 1]
    res = [d["rect"] for d in mine if _kinds(d) == "re"]
    if len(frames) != 1:
        raise ValueError(f"box at x={xc:.1f}: {len(frames)} frames")
    fr = frames[0]["rect"]
    meds = [r for r in res if r.width > 0.8 * fr.width]
    caps = [r for r in res if 0.3 * fr.width < r.width < 0.6 * fr.width]
    if len(meds) != 1:
        raise ValueError(f"box at x={xc:.1f}: {len(meds)} medians")
    if _kinds(frames[0]).endswith("re"):
        # Box clipped at the x axis: the frame is an outer outline with the inner edge as a rectangle hole; the
        # line width is the gap between the two top edges (a clipped median bar is thinner).
        t = frames[0]["items"][-1][1].y0 - fr.y0
    else:
        t = meds[0].height
    med = (meds[0].y0 + meds[0].y1) / 2
    out = {"q3": fr.y0 + t / 2, "median": med, "q1": fr.y1 - t / 2}
    for c in caps:
        key = "whisker_hi" if c.y0 < med else "whisker_lo"
        if key in out:
            raise ValueError(f"box at x={xc:.1f}: two {key} caps")
        out[key] = (c.y0 + c.y1) / 2
    if "whisker_hi" not in out:
        raise ValueError(f"box at x={xc:.1f}: no upper cap")
    return out


def read(fig):
    ds = fig.drawings()
    panels = _vector_axes(ds)
    panels["e"] = _raster_axis(fig, panels["d"]["base"] + 14, panels["f"]["top"] - 8)
    per = {}
    for name in ("b", "d", "e", "f"):
        p = panels[name]
        cal = p["cal"]
        unc = p["unc"] + cal.residual / abs(cal.slope)
        boxes = _boxes(ds, p)
        pts = _markers(ds, name, p, boxes)
        for (xc, rgb), c in zip(boxes, CATS):
            box = _box(ds, p, xc, rgb)
            per[(name, c)] = {
                "points": [point(cal, y, unc, (x, y)) for x, y in sorted(pts[c])],
                "countable": True,
                "bar": {s: [v["value"], v["lo"], v["hi"]] for s, v in
                        ((s, point(cal, y, unc, (xc, y))) for s, y in box.items())},
            }
    return {"groups": {label: per[key] for label, key in LABELS.items()}}
