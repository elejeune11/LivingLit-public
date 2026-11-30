"""Supplement Fig. IV C, right half (s001 PDF p. 18): DNMT1/3A/3B transcripts normalized to GUSB in
hiPSC-derived cardiomyocytes.

Vector panel, drawn like the hiPSC half (figures/S4C_hipsc.py). Each sample is a filled circle (a 4-curve
path, ~3.2 pt across, drawn once filled and once stroked; only the filled copy is used), coloured by genotype
as in the legend above the panels: black wild type, orange isogenic control, pink DNMT3A +/-, light blue
DNMT3A -/- #1, blue DNMT3A -/- #2. Each group has a mean line (~1.6 pt segments at one height), a vertical SEM
line and two ~3.4 pt SEM caps, in the group's colour.

The y axis is broken: a lower segment 0-6 (ticks 0, 2, 4, 6) and an upper segment 20-60 (ticks 20, 40, 60;
its axis line runs down to ~6), separated by two axis-break caps (~5.3 pt black lines). Each segment is
calibrated on its own from its black tick lines (~4.5 pt, left of the axis) paired with the nearest numeric
tick label; a position is converted with the segment it lies in (split midway between the break caps). The
isoform of a marker is the category label (DNMT1, DNMT3A, DNMT3B) nearest in x.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

COLOURS = {
    "wt": (0.0, 0.0, 0.0),
    "iso": (1.0, 0.502, 0.0),
    "het": (0.980, 0.596, 0.779),
    "ko1": (0.564, 0.748, 0.977),
    "ko2": (0.341, 0.341, 0.977),
}
ISOFORMS = ("DNMT1", "DNMT3A", "DNMT3B")


def _is(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _black_h(fig, lo, hi):
    return sorted(set(round(d["rect"].y0, 3) for d in fig.drawings()
                      if d.get("type") == "s" and _is(d.get("color"), (0, 0, 0))
                      and d["rect"].height < 0.01 and lo < d["rect"].width < hi))


def _axis(fig):
    ticks = _black_h(fig, 4.35, 4.7)
    tick_x0 = min(d["rect"].x0 for d in fig.drawings()
                  if _is(d.get("color"), (0, 0, 0)) and d["rect"].height < 0.01 and 4.35 < d["rect"].width < 4.7)
    labels = fig.tick_marks("y", near=tick_x0 - 7, tol=7)
    marks = []
    for y in ticks:
        pos, v = min(labels, key=lambda m: abs(m[0] - y))
        if abs(pos - y) < 3:
            marks.append((y, v))
    lower = [m for m in marks if m[1] <= 6]
    upper = [m for m in marks if m[1] >= 20]
    assert len(lower) == 4 and len(upper) == 3, (lower, upper)
    breaks = _black_h(fig, 5.0, 5.6)
    assert len(breaks) == 2, breaks
    return calibrate(lower), calibrate(upper), (breaks[0] + breaks[1]) / 2


def read(fig):
    cal_lo, cal_hi, split = _axis(fig)
    x_axis = max(_black_h(fig, 4.35, 4.7))   # the 0 tick lies on the x axis line

    def conv(y, at):
        cal = cal_hi if y < split else cal_lo
        return point(cal, y, VECTOR_UNCERTAINTY_PT + abs(cal.residual / cal.slope), at)

    centres = {w[4]: (w[0] + w[2]) / 2 for w in fig.words() if w[4] in ISOFORMS}
    assert len(centres) == 3, centres

    def isoform(x):
        iso, cx = min(centres.items(), key=lambda kv: abs(kv[1] - x))
        return iso if abs(cx - x) < 30 else None

    def genotype(c):
        for g, rgb in COLOURS.items():
            if _is(c, rgb):
                return g
        return None

    labels = [f"{iso}_{g}" for iso in ISOFORMS for g in COLOURS]
    pts = {k: set() for k in labels}
    caps = {k: set() for k in labels}
    means = {k: set() for k in labels}
    for d in fig.drawings():
        r = d["rect"]
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        iso = isoform(cx)
        if iso is None:
            continue
        if d.get("type") == "f" and 2.5 < r.width < 4 and 2.5 < r.height < 4:
            g = genotype(d.get("fill"))
            if g:
                pts[f"{iso}_{g}"].add((round(cx, 3), round(cy, 3)))
        elif d.get("type") == "s" and r.height < 0.01:
            g = genotype(d.get("color"))
            if g is None:
                continue
            if 3.3 < r.width < 3.6:          # SEM cap (3.44 pt here, narrower than in the hiPSC half)
                caps[f"{iso}_{g}"].add(round(r.y0, 3))
            elif 1.4 < r.width < 1.8 and (g != "wt" or r.y0 < x_axis - 0.05):   # a mean-line segment; a
                # black one must lie above the x axis line and the dotted rule under the category labels (both
                # black). Coloured mean lines may lie on the axis line itself (DNMT3B, DNMT3A -/- #1 and #2).
                means[f"{iso}_{g}"].add(round(r.y0, 3))
    out = {}
    for lab in labels:
        ps = sorted(pts[lab], key=lambda p: (p[1], p[0]))
        if not ps:
            continue
        x_c = sum(p[0] for p in ps) / len(ps)
        g = {"points": [conv(y, (x, y)) for x, y in ps], "countable": True, "bar": {}}
        if means[lab]:
            assert len(means[lab]) == 1, (lab, means[lab])
            y = next(iter(means[lab]))
            m = conv(y, (x_c, y))
            g["bar"]["mean"] = [m["value"], m["lo"], m["hi"]]
        if caps[lab]:
            y = min(caps[lab])                # topmost cap = upper end of the SEM bar
            e = conv(y, (x_c, y))
            g["bar"]["error"] = [e["value"], e["lo"], e["hi"]]
        out[lab] = g
    return {"groups": out}
