"""Fig. 3g (sarcomere index), 3h (thin filament length, µm), 3j (sarcomere length, µm) and 3k (focal adhesion
length, µm) at hours 0, 4, 8, 12, 16, 20, 24 after shape-recovery triggering (main text page 6).

All four panels are vector box plots with every point drawn as its own filled vector circle (a path of four
Bézier curves). All text, tick labels included, is drawn as outlines, so the page has no words here: each y axis
is calibrated from its vector tick marks (short black filled rectangles on the left of the axis line), matched in
order to the tick labels printed beside them (TICKS below, as printed in the figure). The number of tick marks
found must equal the number of printed labels.

A panel is found by its y axis (a tall thin black rectangle); its x-axis tick marks (seven short black rectangles
under the x axis line) give the category positions, in printed order 0, 4, ..., 24 h. Each marker is assigned to
the nearest category; every category must hold markers of one colour only.

Panel g draws each point as a filled disc (a path of four Bézier curves, about 1.2 pt wide) with an outline ring
over it, drawn as four quarter-ring pieces (about 0.8 pt wide); the discs are taken, and each category must hold
exactly four ring pieces per disc. Panels h, j, k draw one circle per point (1.4 pt wide).

Box statistics: in h, j, k the box interior is a white rectangle whose edges are the line centres of the box
(q3 top, q1 bottom); the median and the two whisker caps are stroked lines drawn as outlines (pairs of horizontal
edges, centre = mean of the pair). In g the box frame, median, whiskers and caps are filled shapes; the line
centre is half a line width inside the frame; a box or whisker cut by the x axis gives no q1 / lower whisker.

Panel i (thick filament length) lies inside the crop but is not read: its only item (F3i_THICK) is omnibus with no
printed P. Points are positions within cells (Methods: four or six positions per cell), so counts exceed the
printed n of 20 cells per condition.
"""
from livinglit.figures.source import calibrate, point

UNC_PT = 0.5
HOURS = ["h0", "h4", "h8", "h12", "h16", "h20", "h24"]
TICKS = {  # panel -> tick labels printed beside the y axis, bottom to top
    "g": [0.000, 0.002, 0.004, 0.006, 0.008, 0.010],
    "h": [0, 1, 2, 3],
    "i": [0.0, 0.5, 1.0, 1.5, 2.0, 2.5],
    "j": [0, 1, 2, 3, 4],
    "k": [0, 2, 4, 6, 8, 10],
}
PANEL_ORDER = ["g", "h", "i", "j", "k"]  # y axes sorted top to bottom, then left to right
LABELS = {  # label -> (panel, hour)
    "g.24v4.h24": ("g", "h24"), "g.24v4.h4": ("g", "h4"),
    "g.24v8.h24": ("g", "h24"), "g.24v8.h8": ("g", "h8"),
    **{f"h.{h}v0.h{h}": ("h", f"h{h}") for h in (8, 12, 16, 20, 24)},
    **{f"h.{h}v0.h0": ("h", "h0") for h in (8, 12, 16, 20, 24)},
    **{f"j.{h}v0.h{h}": ("j", f"h{h}") for h in (16, 20, 24)},
    **{f"j.{h}v0.h0": ("j", "h0") for h in (16, 20, 24)},
    **{f"k.{h}v0.h{h}": ("k", f"h{h}") for h in (4, 8)},
    **{f"k.{h}v0.h0": ("k", "h0") for h in (4, 8)},
}


def _black(c):
    return c is not None and len(c) == 3 and max(c) < 0.02


def _white(c):
    return c is not None and len(c) == 3 and min(c) > 0.98


def _same(a, b, tol=0.03):
    return max(abs(x - y) for x, y in zip(a, b)) <= tol


def _panels(ds):
    fills = [d for d in ds if d["type"] == "f"]
    yaxes = [d["rect"] for d in fills if _black(d.get("fill")) and d["items"][0][0] == "re"
             and d["rect"].width < 0.8 and d["rect"].height > 50]
    yaxes = sorted(yaxes, key=lambda r: (round(r.y0 / 40), r.x0))
    if len(yaxes) != len(PANEL_ORDER):
        raise ValueError(f"expected {len(PANEL_ORDER)} y axes, found {len(yaxes)}")
    out = {}
    for name, ax in zip(PANEL_ORDER, yaxes):
        small = [d["rect"] for d in fills if _black(d.get("fill")) and d["items"][0][0] == "re"]
        yt = sorted(((r.y0 + r.y1) / 2 for r in small if r.height < 0.8 and 1.2 < r.width < 2.2
                     and abs(r.x1 - ax.x1) < 0.4 and ax.y0 - 1 < r.y0 < ax.y1 + 1), reverse=True)
        if len(yt) != len(TICKS[name]):
            raise ValueError(f"{name}: {len(yt)} y tick marks for {len(TICKS[name])} printed labels")
        cal = calibrate(list(zip(yt, TICKS[name])))
        base = yt[0]
        xt = sorted((r.x0 + r.x1) / 2 for r in small if r.width < 0.8 and 1.2 < r.height < 2.2
                    and abs(r.y0 - base) < 0.5 and ax.x1 < r.x0 < ax.x1 + 100)
        if len(xt) != len(HOURS):
            raise ValueError(f"{name}: {len(xt)} x tick marks for {len(HOURS)} time points")
        out[name] = {"cal": cal, "x0": ax.x0, "x1": xt[-1] + 8, "top": ax.y0 - 2, "base": base, "xt": xt}
    return out


def _inside(r, p):
    return p["x0"] < r.x0 and r.x1 < p["x1"] and p["top"] < r.y0 and r.y1 < p["base"] + 1


def _cat(x, p):
    i = min(range(len(p["xt"])), key=lambda k: abs(p["xt"][k] - x))
    if abs(p["xt"][i] - x) > 6:
        raise ValueError(f"marker at x={x:.2f} is beside no category")
    return HOURS[i]


def _markers(ds, name, p):
    lo, hi = (1.0, 1.4) if name == "g" else (1.25, 1.55)
    per = {h: [] for h in HOURS}
    cols = {h: set() for h in HOURS}
    for d in ds:
        r = d["rect"]
        if d["type"] != "f" or not _inside(r, p) or not (lo < r.width < hi and lo < r.height < hi):
            continue
        if [it[0] for it in d["items"]] != ["c"] * 4 or _white(d.get("fill")):
            continue
        h = _cat((r.x0 + r.x1) / 2, p)
        per[h].append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
        cols[h].add(tuple(round(v, 2) for v in d["fill"]))
    for h in HOURS:
        if len(cols[h]) != 1:
            raise ValueError(f"{name} {h}: marker colours {cols[h]}")
    if name == "g":
        rings = {h: 0 for h in HOURS}
        for d in ds:
            r = d["rect"]
            kinds = "".join(it[0] for it in d["items"])
            if d["type"] == "f" and _inside(r, p) and kinds in ("clcl", "clccl") and r.width < 1.0 and r.height < 1.0:
                rings[_cat((r.x0 + r.x1) / 2, p)] += 1
        for h in HOURS:
            if rings[h] != 4 * len(per[h]):
                raise ValueError(f"g {h}: {rings[h]} ring pieces for {len(per[h])} discs")
    return per, {h: next(iter(c)) for h, c in cols.items()}


def _pairs(ys):
    """Centres of stroked horizontal lines drawn as outlines: consecutive edges less than 1.2 pt apart."""
    ys, out, i = sorted(ys), [], 0
    while i + 1 < len(ys):
        if ys[i + 1] - ys[i] < 1.2:
            out.append((ys[i] + ys[i + 1]) / 2)
            i += 2
        else:
            i += 1
    return out


def _box_hjk(ds, p, xc, rgb):
    whites = [d["rect"] for d in ds if d["type"] == "f" and _white(d.get("fill")) and d["items"][0][0] == "re"
              and _inside(d["rect"], p) and abs((d["rect"].x0 + d["rect"].x1) / 2 - xc) < 1.5]
    paths = [d for d in ds if d["type"] == "f" and d.get("fill") and _same(d["fill"], rgb) and _inside(d["rect"], p)
             and abs((d["rect"].x0 + d["rect"].x1) / 2 - xc) < 1.5 and "c" in [it[0] for it in d["items"]]
             and d["rect"].width > 4]
    if len(whites) != 1:
        raise ValueError(f"box at x={xc:.1f}: {len(whites)} white boxes")
    w = whites[0]
    paths = [d for d in paths if d["rect"].y0 <= w.y0 and d["rect"].y1 >= w.y1]  # not the black significance stars
    if len(paths) != 1:
        raise ValueError(f"box at x={xc:.1f}: {len(paths)} whisker paths")
    segs = [(it[1], it[2]) for it in paths[0]["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01]
    med = _pairs([a.y for a, b in segs if abs(b.x - a.x) > 0.8 * w.width])
    caps = _pairs([a.y for a, b in segs if 0.3 * w.width < abs(b.x - a.x) < 0.7 * w.width])
    if len(med) != 1 or len(caps) != 2:
        raise ValueError(f"box at x={xc:.1f}: {len(med)} medians, {len(caps)} caps")
    return {"q3": w.y0, "q1": w.y1, "median": med[0], "whisker_hi": caps[0], "whisker_lo": caps[1]}


def _box_g(ds, p, xc, rgb):
    mine = [d for d in ds if d["type"] == "f" and d.get("fill") and _same(d["fill"], rgb) and _inside(d["rect"], p)
            and abs((d["rect"].x0 + d["rect"].x1) / 2 - xc) < 1.5 and d["rect"].width > 2]
    frames = [d["rect"] for d in mine if d["items"][0][0] == "l"]
    res = [d["rect"] for d in mine if d["items"][0][0] == "re"]
    if len(frames) != 1:
        raise ValueError(f"g box at x={xc:.1f}: {len(frames)} frames")
    f = frames[0]
    meds = [r for r in res if r.width > 0.8 * f.width]
    caps = sorted((r for r in res if 0.3 * f.width < r.width < 0.6 * f.width), key=lambda r: r.y0)
    if len(meds) != 1:
        raise ValueError(f"g box at x={xc:.1f}: {len(meds)} medians")
    t = meds[0].height
    out = {"q3": f.y0 + t / 2, "median": (meds[0].y0 + meds[0].y1) / 2}
    if f.y1 < p["base"] - 0.1:  # bottom edge not cut by the x axis
        out["q1"] = f.y1 - t / 2
    for c in caps:
        if c.y1 < p["base"] - 0.1:
            out["whisker_hi" if c.y0 < out["median"] else "whisker_lo"] = (c.y0 + c.y1) / 2
    return out


def read(fig):
    ds = fig.drawings()
    per = {}
    for name, p in _panels(ds).items():
        if name == "i":
            continue
        cal = p["cal"]
        unc = UNC_PT + cal.residual / abs(cal.slope)
        pts, cols = _markers(ds, name, p)
        for k, h in enumerate(HOURS):
            box = (_box_g if name == "g" else _box_hjk)(ds, p, p["xt"][k], cols[h])
            per[(name, h)] = {
                "points": [point(cal, y, unc, (x, y)) for x, y in sorted(pts[h])],
                "countable": True,
                "bar": {s: [v["value"], v["lo"], v["hi"]] for s, v in
                        ((s, point(cal, y, unc, (p["xt"][k], y))) for s, y in box.items())},
            }
    return {"groups": {label: per[key] for label, key in LABELS.items()}}
