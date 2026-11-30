"""Fig. 7e: p300 fluorescence intensity ratio (p300/nuclei) of WT (blue) and MYBPC3−/− (red) cardiac microtissues on
5 and 10 µm fibre matrices; the legend prints n = 6. Vector box plots (min, max, median, 25th/75th percentiles) with
every plotted microtissue drawn as a filled circle, on a log10 y axis (10^-5 to 10^-2).

Each marker is drawn twice (filled, then outlined); only the filled ones are taken. Each box is one stroked path of
a rectangle followed by lines (the legend swatches are bare rectangles and are skipped). The y axis is the black
vertical line with tick lines: the long (major) ticks are matched to their labels "10–k" left of the axis (read as
10^-k) and fit as a log scale; the short (minor) ticks must fall at 2..9 × 10^k on that scale, which confirms the axis
is logarithmic. The fibre diameter of a box is the nearer x-axis tick, matched to its label ("5" or "10") below the
axis; the genotype is the box colour (legend: blue WT, red MYBPC3–/–)."""
import math

from livinglit.figures.source import calibrate, point

BLUE, RED, BLACK = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0), (0.0, 0.0, 0.0)


def _same(c, ref, tol=0.05):
    return c is not None and len(c) == 3 and max(abs(a - b) for a, b in zip(c, ref)) <= tol


def _pow10(t):
    """'10–3' (a superscript exponent run into the base) -> 1e-3; anything else -> None."""
    t = t.replace("–", "-").replace("−", "-")
    if not t.startswith("10") or len(t) < 3:
        return None
    try:
        return 10.0 ** int(t[2:])
    except ValueError:
        return None


def _hlines(d):
    return [it for it in d["items"] if it[0] == "l" and abs(it[1].y - it[2].y) < 0.01]


def _vlines(d):
    return [it for it in d["items"] if it[0] == "l" and abs(it[1].x - it[2].x) < 0.01]


def _y_axis(fig):
    axes = [d for d in fig.drawings() if _same(d.get("color"), BLACK) and d.get("fill") is None
            and d["rect"].height > 60 and d["rect"].width < 3 and len(_vlines(d)) == 1 and len(_hlines(d)) >= 4]
    if len(axes) != 1:
        raise ValueError(f"expected one y axis, found {len(axes)}")
    d = axes[0]
    x = _vlines(d)[0][1].x
    ticks = [(it[1].y, abs(it[2].x - it[1].x)) for it in _hlines(d)]
    longest = max(t[1] for t in ticks)
    major = [y for y, ln in ticks if ln > 0.8 * longest]
    minor = [y for y, ln in ticks if ln <= 0.8 * longest]
    marks = []
    for x0, y0, x1, y1, t in fig.words():
        v = _pow10(t)
        y = (y0 + y1) / 2
        if v is None or not (0 < x - x1 < 6 and d["rect"].y0 - 6 < y < d["rect"].y1 + 6):
            continue
        tick = min(major, key=lambda ty: abs(ty - y))
        if abs(tick - y) > 3.0:
            raise ValueError(f"no major tick for label {t}")
        marks.append((tick, v))
    if len(marks) != len(major) or len({m[0] for m in marks}) != len(major):
        raise ValueError(f"{len(marks)} labels for {len(major)} major ticks")
    cal = calibrate(marks, log=True)
    # every minor tick must sit on 2..9 x 10^k of the fitted log scale
    for y in minor:
        lv = cal.slope * y + cal.intercept
        k = math.floor(lv + 1e-9)
        m = 10 ** (lv - k)
        if abs(m - round(m)) > 0.05 * round(m) or not 2 <= round(m) <= 9:
            raise ValueError(f"minor tick at y={y:.2f} is not on a log decade ({m:.3f} x 10^{k})")
    if len(minor) != 8 * (len(major) - 1):
        raise ValueError(f"{len(minor)} minor ticks for {len(major) - 1} decades")
    return cal, x, d["rect"].y1


def _fibre_ticks(fig, x_axis, bottom):
    """x of the 5 and 10 µm tick marks on the x axis, each matched to its label below it."""
    xa = [d for d in fig.drawings() if _same(d.get("color"), BLACK) and d["rect"].height < 3
          and any(abs(it[1].y - bottom) < 1.0 and abs(it[2].x - it[1].x) > 50 for it in _hlines(d))]
    if len(xa) != 1:
        raise ValueError("no single x axis")
    ticks = [it[1].x for it in _vlines(xa[0])]
    labels = [((w[0] + w[2]) / 2, w[4]) for w in fig.words() if w[4] in ("5", "10") and bottom < w[1] < bottom + 12
              and w[0] > x_axis]
    out = {}
    for tx in ticks:
        lab = min(labels, key=lambda l: abs(l[0] - tx))
        if abs(lab[0] - tx) > 5:
            raise ValueError(f"tick at x={tx:.1f} has no label")
        out[lab[1]] = tx
    if sorted(out) != ["10", "5"]:
        raise ValueError(f"fibre ticks {out}")
    return out


def read(fig):
    cal, x_axis, bottom = _y_axis(fig)
    unc = 0.5 + cal.residual / abs(cal.slope)
    fibres = _fibre_ticks(fig, x_axis, bottom)
    drawings = fig.drawings()
    boxes = [d for d in drawings if len(d["items"]) > 1 and d["items"][0][0] == "re"
             and (_same(d.get("color"), BLUE) or _same(d.get("color"), RED))]
    if len(boxes) != 4:
        raise ValueError(f"expected 4 boxes, found {len(boxes)}")
    marks = [((d["rect"].x0 + d["rect"].x1) / 2, (d["rect"].y0 + d["rect"].y1) / 2, d["fill"]) for d in drawings
             if d.get("fill") is not None and d["rect"].width < 3.5 and d["rect"].height < 3.5
             and all(i[0] == "c" for i in d["items"])]
    groups = {}
    for b in boxes:
        rect = b["items"][0][1]
        cx = (rect.x0 + rect.x1) / 2
        fibre = min(fibres, key=lambda f: abs(fibres[f] - cx))
        if abs(fibres[fibre] - cx) > 20:
            raise ValueError(f"box at x={cx:.1f} is far from every fibre tick")
        geno = "w" if _same(b["color"], BLUE) else "k"
        label = f"{geno}{fibre}"
        h = _hlines(b)
        medians = [it[1].y for it in h if abs(it[2].x - it[1].x) > 0.8 * rect.width]
        caps = sorted(it[1].y for it in h if abs(it[2].x - it[1].x) < 0.8 * rect.width)
        if len(medians) != 1 or len(caps) != 2:
            raise ValueError(f"{label}: box not as expected")
        pts = sorted((m for m in marks if _same(m[2], b["color"]) and rect.x0 - 1 < m[0] < rect.x1 + 1),
                     key=lambda m: m[1])

        def iv(y):
            p = point(cal, y, unc, (cx, y))
            return [p["value"], p["lo"], p["hi"]]
        if label in groups:
            raise ValueError(f"two boxes for {label}")
        groups[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y, _ in pts],
            "countable": True,
            "bar": {"median": iv(medians[0]), "q1": iv(rect.y1), "q3": iv(rect.y0),
                    "whisker_lo": iv(caps[-1]), "whisker_hi": iv(caps[0])},
        }
    return {"groups": groups}
