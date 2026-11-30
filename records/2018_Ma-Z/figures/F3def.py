"""Fig. 3d–f: contraction force (µN, panel d, 10 µm fibres) and maximum contraction velocity (µm s−1, panels e: 5 µm
and f: 10 µm fibres) of WT (blue) and MYBPC3−/− (red) microtissues at days 5, 10, 15, 20. Vector box plots (min, max,
median, 25th/75th percentiles) with every microtissue drawn as a filled marker (n = 6 per box).

Only the boxes of the two-group t-tests the record names are returned: d day 15/20, e day 20, f day 15/20.
Panel c (5 µm contraction force) shares the crop and is not read."""
from livinglit.figures.source import calibrate, point

BLUE, RED = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
DAYS = (5, 10, 15, 20)
# panel letter -> (fibre in µm, days wanted)
WANTED = {"d": (10, (15, 20)), "e": (5, (20,)), "f": (10, (15, 20))}


def _same(c, ref, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _hlines(d):
    return [it for it in d["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01]


def _panels(fig):
    """Each y axis (a black vertical line with short horizontal ticks) with the panel letter above-left of it."""
    letters = [(w[0], w[1], w[4]) for w in fig.words() if len(w[4]) == 1 and w[4] in "cdef"]
    axes = []
    for d in fig.drawings():
        r = d["rect"]
        if _same(d.get("color"), (0, 0, 0)) and r.height > 80 and r.width < 5:
            ticks = [it[1].y for it in _hlines(d)]
            x = max(it[1].x for it in d["items"])
            near = [l for l in letters if 0 < x - l[0] < 60 and abs(l[1] - r.y0) < 15]
            if len(near) != 1:
                raise ValueError(f"no single panel letter for axis at x={x:.1f}")
            axes.append({"letter": near[0][2], "x": x, "top": r.y0, "bottom": r.y1, "ticks": ticks})
    if sorted(a["letter"] for a in axes) != list("cdef"):
        raise ValueError(f"expected panels c–f, found {[a['letter'] for a in axes]}")
    return axes


def _calibration(fig, ax):
    """Tick lines matched to their numeric labels just left of the axis."""
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        if not (0 < ax["x"] - x1 < 8 and ax["top"] - 5 < (y0 + y1) / 2 < ax["bottom"] + 5):
            continue
        try:
            v = float(t)
        except ValueError:
            continue
        y = (y0 + y1) / 2
        tick = min(ax["ticks"], key=lambda ty: abs(ty - y))
        if abs(tick - y) > 2.0:
            raise ValueError(f"no tick line for label {t}")
        marks.append((tick, v))
    if len(marks) < 4:
        raise ValueError(f"panel {ax['letter']}: too few ticks {marks}")
    return calibrate(marks)


def read(fig):
    axes = _panels(fig)
    boxes = [d for d in fig.drawings()
             if d["items"] and d["items"][-1][0] == "re" and d.get("fill") is None
             and (_same(d.get("color"), BLUE) or _same(d.get("color"), RED))]
    marks = []
    for d in fig.drawings():
        r = d["rect"]
        if r.width < 3 and r.height < 3 and (_same(d.get("fill"), BLUE) or _same(d.get("fill"), RED)):
            marks.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, d["fill"]))
    groups = {}
    for ax in axes:
        if ax["letter"] not in WANTED:
            continue
        fibre, days = WANTED[ax["letter"]]
        cal = _calibration(fig, ax)
        unc = 0.5 + cal.residual / abs(cal.slope)

        def iv(y, cx):
            p = point(cal, y, unc, (cx, y))
            return [p["value"], p["lo"], p["hi"]]

        mine = [b for b in boxes if ax["x"] < b["rect"].x0 < ax["x"] + 160
                and ax["top"] - 2 < b["rect"].y0 and b["rect"].y1 < ax["bottom"] + 2]
        if len(mine) != 8:
            raise ValueError(f"panel {ax['letter']}: expected 8 boxes, found {len(mine)}")
        for colour, geno in ((BLUE, "w"), (RED, "k")):
            col = sorted((b for b in mine if _same(b["color"], colour)), key=lambda b: b["rect"].x0)
            for day, b in zip(DAYS, col):
                if day not in days:
                    continue
                rect = b["items"][-1][1]
                cx = (rect.x0 + rect.x1) / 2
                hl = _hlines(b)
                median_y = [it[1].y for it in hl if abs(it[2].x - it[1].x) > 0.8 * rect.width]
                caps = sorted(it[1].y for it in hl if abs(it[2].x - it[1].x) < 0.8 * rect.width)
                if len(median_y) != 1 or len(caps) != 2:
                    raise ValueError(f"panel {ax['letter']} {geno}{fibre}d{day}: box not as expected")
                pts = sorted((m for m in marks if _same(m[2], colour) and abs(m[0] - cx) < 6
                              and ax["top"] - 3 < m[1] < ax["bottom"] + 3), key=lambda m: m[1])
                groups[f"{ax['letter']}_{geno}{fibre}d{day}"] = {
                    "points": [point(cal, y, unc, (x, y)) for x, y, _ in pts],
                    "countable": True,
                    "bar": {"median": iv(median_y[0], cx), "q1": iv(rect.y1, cx), "q3": iv(rect.y0, cx),
                            "whisker_lo": iv(caps[-1], cx), "whisker_hi": iv(caps[0], cx)},
                }
    return {"groups": groups}
