"""Fig. 7b: normalized EP300, CREBBP, HDAC1 and GATA4 gene expression (2-ΔCt normalized to the WT average) of WT
(blue circles) and MYBPC3−/− (red squares) cardiac microtissues on 10 µm fibre matrices; n = 3 per group,
mean ± s.d. Four vector sub-panels in a 2 × 2 grid.

Each marker is drawn twice (filled, then outlined); only the filled ones are taken. Each sub-panel is found from its
y axis (a black vertical line with short tick lines), named by the gene word of its rotated y label just left of it,
and calibrated from its tick lines matched to their numeric labels ("–2" is printed with an en dash). The group of a
marker or error bar is the nearer of the two x-axis tick positions; the tick is matched to its label ("WT" or
"MYBPC3–/–") below the axis. Each error bar is drawn as two vertical segments meeting at the mean, with a cap at each
end: the mean is the meeting point and the error is the upper cap. Panel a (heat map of fold changes) is not read."""
from livinglit.figures.source import calibrate, point

BLUE, RED, BLACK = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0), (0.0, 0.0, 0.0)
GENES = ("EP300", "CREBBP", "HDAC1", "GATA4")


def _same(c, ref, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _num(t):
    try:
        return float(t.replace("–", "-").replace("−", "-"))
    except ValueError:
        return None


def _axes(fig):
    """Each y axis: x of the axis line, its top and bottom, its tick y positions and the gene of its label."""
    words = fig.words()
    axes = []
    for d in fig.drawings():
        r = d["rect"]
        if not (_same(d.get("color"), BLACK) and d.get("fill") is None and r.height > 40 and r.width < 3):
            continue
        vert = [it for it in d["items"] if it[0] == "l" and abs(it[1].x - it[2].x) < 0.01]
        ticks = [it[1].y for it in d["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01]
        if len(vert) != 1 or len(ticks) < 4:
            continue
        x = vert[0][1].x
        gene = [w[4] for w in words if w[4] in GENES and 0 < x - w[2] < 30
                and r.y0 - 5 < w[1] and w[3] < r.y1 + 5]
        if len(gene) != 1:
            raise ValueError(f"no single gene label for the axis at x={x:.1f}: {gene}")
        axes.append({"gene": gene[0], "x": x, "top": r.y0, "bottom": r.y1, "ticks": ticks})
    if sorted(a["gene"] for a in axes) != sorted(GENES):
        raise ValueError(f"expected four gene panels, found {[a['gene'] for a in axes]}")
    return axes


def _calibration(fig, ax):
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        v = _num(t)
        y = (y0 + y1) / 2
        if v is None or not (0 < ax["x"] - x1 < 6 and ax["top"] - 5 < y < ax["bottom"] + 5):
            continue
        tick = min(ax["ticks"], key=lambda ty: abs(ty - y))
        if abs(tick - y) > 2.0:
            raise ValueError(f"{ax['gene']}: no tick line for label {t}")
        marks.append((tick, v))
    if len(marks) != len(ax["ticks"]):
        raise ValueError(f"{ax['gene']}: {len(marks)} labels for {len(ax['ticks'])} ticks")
    return calibrate(marks)


def _group_ticks(fig, ax):
    """x of the WT and MYBPC3−/− tick marks on this panel's x axis, each matched to its label below it."""
    xaxis = [d for d in fig.drawings() if _same(d.get("color"), BLACK) and d["rect"].height < 3
             and any(it[0] == "l" and abs(it[1].y - it[2].y) < 0.01 and abs(it[1].y - ax["bottom"]) < 1.5
                     and abs(min(it[1].x, it[2].x) - ax["x"]) < 1.0 and abs(it[2].x - it[1].x) > 50
                     for it in d["items"])]
    if len(xaxis) != 1:
        raise ValueError(f"{ax['gene']}: no single x axis")
    ticks = sorted(it[1].x for it in xaxis[0]["items"] if it[0] == "l" and abs(it[1].x - it[2].x) < 0.01)
    labels = [((w[0] + w[2]) / 2, w[4]) for w in fig.words() if w[4] in ("WT", "MYBPC3–/–")
              and ax["bottom"] < w[1] < ax["bottom"] + 8 and ax["x"] < w[0] < ax["x"] + 110]
    out = {}
    for tx in ticks:
        lab = min(labels, key=lambda l: abs(l[0] - tx))
        if abs(lab[0] - tx) > 12:
            raise ValueError(f"{ax['gene']}: tick at x={tx:.1f} has no label")
        out["w10" if lab[1] == "WT" else "k10"] = tx
    if sorted(out) != ["k10", "w10"]:
        raise ValueError(f"{ax['gene']}: group ticks {out}")
    return out


def read(fig):
    drawings = fig.drawings()
    groups = {}
    for ax in _axes(fig):
        cal = _calibration(fig, ax)
        unc = 0.5 + cal.residual / abs(cal.slope)
        ticks = _group_ticks(fig, ax)

        def inside(r):  # the drawings' rects can be narrower than their lines; test the top and bottom only
            return ax["x"] < r.x1 and r.x0 < ax["x"] + 100 and ax["top"] - 3 < r.y0 and r.y1 < ax["bottom"] + 6

        for gid, colour in (("w10", BLUE), ("k10", RED)):
            tx = ticks[gid]
            pts = sorted({(round((d["rect"].x0 + d["rect"].x1) / 2, 3), round((d["rect"].y0 + d["rect"].y1) / 2, 3))
                          for d in drawings if _same(d.get("fill"), colour) and d["rect"].width < 3
                          and d["rect"].height < 3 and inside(d["rect"]) and abs((d["rect"].x0 + d["rect"].x1) / 2 - tx) < 8},
                         key=lambda p: p[1])
            bars = [d for d in drawings if _same(d.get("color"), colour) and d.get("fill") is None and inside(d["rect"])
                    and len(d["items"]) == 4 and all(it[0] == "l" for it in d["items"])
                    and all(abs(it[1].x - tx) < 1 for it in d["items"] if abs(it[1].x - it[2].x) < 0.01)]
            if len(bars) != 1:
                raise ValueError(f"{ax['gene']} {gid}: expected one error bar, found {len(bars)}")
            vert = [it for it in bars[0]["items"] if abs(it[1].x - it[2].x) < 0.01]
            caps = sorted(it[1].y for it in bars[0]["items"] if abs(it[1].y - it[2].y) < 0.01)
            if len(vert) != 2 or len(caps) != 2:
                raise ValueError(f"{ax['gene']} {gid}: error bar not as expected")
            ends = sorted([vert[0][1].y, vert[0][2].y, vert[1][1].y, vert[1][2].y])
            mean_y = (ends[1] + ends[2]) / 2
            if abs(ends[1] - ends[2]) > 0.05:
                raise ValueError(f"{ax['gene']} {gid}: error-bar segments do not meet")
            m = point(cal, mean_y, unc, (tx, mean_y))
            e = point(cal, caps[0], unc, (tx, caps[0]))
            groups[f"{ax['gene']}_{gid}"] = {
                "points": [point(cal, y, unc, (x, y)) for x, y in pts], "countable": True,
                "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}}
    return {"groups": groups}
