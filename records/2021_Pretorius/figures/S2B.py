"""Supplementary Figure 2B (Data Sheet 1, p. 2): CyQUANT fluorescence intensity, hiPSC-CM at 6 hours and 14 days.

Vector panel. Two bars (6 hours: white bar, black round markers; 14 days: grey bar, blue square markers), each with
its individual wells as markers and one error bar. The y axis is calibrated from the five drawn tick marks
(0-20000), matched in order to the five tick labels. Markers are assigned to the bar whose x extent holds them.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point


def _ticks(fig):
    """Tick rects on the y axis line (short, flat rects in the axis path) and the numeric labels beside them."""
    ticks = []
    for d in fig.drawings():
        for it in d["items"]:
            if it[0] == "re":
                r = it[1]
                if r.width < 2.5 and r.height < 1.5 and d["rect"].height > 50:
                    ticks.append((r.y0 + r.y1) / 2)
    # labels are printed one digit per word: join digits on the same line left of the axis
    rows = {}
    for x0, y0, x1, y1, t in fig.words():
        if t.isdigit() and x1 < min(d["rect"].x0 for d in fig.drawings() if d["rect"].height > 50 and d["rect"].width < 3):
            rows.setdefault(round((y0 + y1) / 2, 1), []).append((x0, t))
    labels = sorted(((y, float("".join(t for _, t in sorted(ws)))) for y, ws in rows.items()), key=lambda a: a[0])
    ticks = sorted(set(round(t, 3) for t in ticks))
    assert len(ticks) == len(labels), (ticks, labels)
    return [(t, v) for t, (_, v) in zip(ticks, labels)]


def read(fig):
    marks = _ticks(fig)
    cal = calibrate(marks)
    res = cal.residual

    def iv(pos, unc=VECTOR_UNCERTAINTY_PT):
        lo, hi = cal.interval(pos, unc)
        return [cal.value(pos), lo - res, hi + res]

    def pt(y, x):
        p = point(cal, y, VECTOR_UNCERTAINTY_PT, (x, y))
        p["lo"] -= res
        p["hi"] += res
        return p

    draw = fig.drawings()
    # bars: filled rects at least 20 pt wide and tall (the fill), and their stroked outlines (black paths)
    fills = [d for d in draw if d["items"][0][0] == "re" and len(d["items"]) == 1
             and d["rect"].width > 20 and d["rect"].height > 20]
    fills.sort(key=lambda d: d["rect"].x0)
    labels = {0: "6 hours", 1: "14 days"}
    assert len(fills) == 2, len(fills)
    out = {}
    for i, f in enumerate(fills):
        fr = f["rect"]
        # outline: the black path enclosing the fill; the bar end is the centre of its top stroke
        outline = [d for d in draw if d is not f and len(d["items"]) == 10 and abs(d["rect"].x0 - fr.x0) < 1
                   and abs(d["rect"].x1 - fr.x1) < 1]
        assert len(outline) == 1
        top = (outline[0]["rect"].y0 + fr.y0) / 2
        # error caps: thin flat rects narrower than the bar, centred on it
        caps = sorted(((d["rect"].y0 + d["rect"].y1) / 2) for d in draw
                      if d["items"][0][0] == "re" and len(d["items"]) == 1 and d["rect"].height < 1.5
                      and 10 < d["rect"].width < fr.width and fr.x0 < d["rect"].x0 and d["rect"].x1 < fr.x1)
        assert len(caps) == 2, caps
        # markers: small closed shapes inside the bar's x extent, not thin lines
        pts = []
        for d in draw:
            r = d["rect"]
            if 1.5 < r.width < 4 and 1.5 < r.height < 4 and fr.x0 < r.x0 and r.x1 < fr.x1:
                pts.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))
        pts.sort(key=lambda p: (p[1], p[0]))
        out[labels[i]] = {
            "points": [pt(y, x) for x, y in pts],
            "countable": True,
            "bar": {"mean": iv(top), "error": iv(caps[0])},
        }
    return {"groups": out}
