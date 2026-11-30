"""Fig. 3K: flow rate (µl/s, log axis) against pressure (Pa, log axis) through one suspension valve.

Vector panel. Reverse flow (closed state) points are filled circles drawn as four Bezier curves;
forward flow (open state) points are filled squares drawn as rectangles. Each point is one pressure step
of the same valve; its x is the pressure read from the log x-axis. The per-point error bars ('the SE of the
calculation method') are not returned: read() has one bar per group, not one per point.
"""
import math

from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point


def _power_label(text):
    """'10-5' -> 1e-5, '10-1' -> 1e-1; '10' (with a separate superscript '0') -> 1e0."""
    if text.startswith("10-") and text[3:].isdigit():
        return 10.0 ** (-int(text[3:]))
    return None


def _y_calibration(fig):
    words = fig.words()
    labels = []
    for x0, y0, x1, y1, t in words:
        if x1 < 323 and y0 > 140:  # labels left of the y axis
            v = _power_label(t)
            if v is None and t == "10":
                sup = [w for w in words if w[4] == "0" and w[0] >= x1 - 1 and w[0] < x1 + 3 and w[1] < y0 + 1]
                if sup:
                    v = 1.0
            if v is not None:
                labels.append(((y0 + y1) / 2, v))
    # major ticks on the y axis: short horizontal bars 2.82 x 0.49 pt; take the tick nearest each label
    ticks = [d["rect"] for d in fig.drawings() if d["items"][0][0] == "re"
             and abs(d["rect"].width - 2.82) < 0.05 and abs(d["rect"].height - 0.49) < 0.05]
    marks = []
    for ly, v in labels:
        t = min(ticks, key=lambda r: abs((r.y0 + r.y1) / 2 - ly))
        marks.append(((t.y0 + t.y1) / 2, v))
    return calibrate(marks, log=True), marks


def _x_calibration(fig):
    labels = [((x0 + x1) / 2, float(t)) for x0, y0, x1, y1, t in fig.words()
              if y0 > 220 and t in ("1", "10", "100")]
    ticks = [d["rect"] for d in fig.drawings() if d["items"][0][0] == "re"
             and abs(d["rect"].width - 0.49) < 0.05 and abs(d["rect"].height - 2.82) < 0.05]
    marks = []
    for lx, v in labels:
        t = min(ticks, key=lambda r: abs((r.x0 + r.x1) / 2 - lx))
        marks.append(((t.x0 + t.x1) / 2, v))
    return calibrate(marks, log=True), marks


def read(fig):
    ycal, _ = _y_calibration(fig)
    xcal, _ = _x_calibration(fig)
    unc = VECTOR_UNCERTAINTY_PT + ycal.residual / abs(ycal.slope)

    legend = {t: (x0, (y0 + y1) / 2) for x0, y0, x1, y1, t in fig.words() if t in ("Reverse", "Forward")}

    def in_legend(cx, cy):
        return any(lx - 20 < cx < lx and abs(cy - ly) < 3 for lx, ly in legend.values())

    circles, squares = [], []
    for d in fig.drawings():
        r = d["rect"]
        kinds = [i[0] for i in d["items"]]
        if d.get("fill") != (0.0, 0.0, 0.0):
            continue
        c = ((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        if in_legend(*c):
            continue
        if kinds == ["c", "c", "c", "c"] and abs(r.width - 3.2) < 0.1 and abs(r.height - 3.2) < 0.1:
            circles.append(c)
        elif kinds == ["re"] and abs(r.width - 2.92) < 0.05 and abs(r.height - 2.92) < 0.05:
            squares.append(c)

    def pts(centres):
        out = []
        for cx, cy in sorted(centres):
            p = xcal.value(cx)
            x = float(f"{p:.3g}")
            out.append(point(ycal, cy, unc, (cx, cy), x=x))
        return out

    return {"groups": {
        "Reverse flow": {"points": pts(circles), "countable": True},
        "Forward flow": {"points": pts(squares), "countable": True},
    }}
