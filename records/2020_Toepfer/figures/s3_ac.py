"""Supplemental Fig. 3A-3C, page 14 of cir-141-828-s001.pdf: glucose, pyruvic acid and glucose-6-phosphate in WT,
Myh6 403/+ and Myh6 719/+ mouse ventricular tissue; individual samples with mean ± SEM.

The panels are vector drawings. Every sample is a small filled circle (four Bezier curves, about 2.2 pt across;
black WT, magenta 403/+, red 719/+); the markers are drawn after the mean and SEM lines, so no marker is hidden
under a line. Each group's mean is a 19-20 pt horizontal line centred on the group's category tick; its SEM bar is
a vertical stem at the same x with two 10 pt caps, the upper cap being the upper end of the error bar.

Axes: the y axis is the long vertical line of each panel; its tick marks are the 1.3 pt horizontal lines that end
on it, each paired with the numeric word printed beside it. The category ticks are the short vertical lines that
hang below the x axis (WT, 403/+, 719/+ from left to right), and each marker goes to the nearer tick. Points are
read only from vector coordinates; the interval is 0.5 pt plus the calibration misfit.

The WT group is the reference of two items per panel (403/+ vs WT and 719/+ vs WT), and a figures.yaml label links
to one item, so the WT readings are returned under two labels. 719/+ in panel C belongs to no item and is not
returned.
"""
from __future__ import annotations

from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

# panel windows within the page (pt): x0, top, x1, bottom
PANELS = {"A": (95, 95, 205, 200), "B": (95, 200, 205, 310), "C": (95, 310, 205, 405)}
ORDER = ["wt", "m403", "m719"]  # category ticks, left to right
# returned labels: (panel, group) -> labels
LABELS = {
    ("A", "wt"): ["A wt for m403", "A wt for m719"], ("A", "m403"): ["A m403"], ("A", "m719"): ["A m719"],
    ("B", "wt"): ["B wt for m403", "B wt for m719"], ("B", "m403"): ["B m403"], ("B", "m719"): ["B m719"],
    ("C", "wt"): ["C wt for m403"], ("C", "m403"): ["C m403"],
}
MARKER_MAX = 3.0  # pt: a marker's box; every other filled shape is larger or absent


def _inside(r, win):
    return r.x0 >= win[0] and r.x1 <= win[2] and r.y0 >= win[1] and r.y1 <= win[3]


def _lines(drs):
    """Straight segments ((x0, y0), (x1, y1)) of stroked paths made only of lines."""
    out = []
    for d in drs:
        if d.get("fill") is not None:
            continue
        for it in d["items"]:
            if it[0] == "l":
                out.append((it[1].x, it[1].y, it[2].x, it[2].y))
    return out


def read(fig):
    words = fig.words()
    groups = {}
    for panel, win in PANELS.items():
        drs = [d for d in fig.drawings() if _inside(d["rect"], win)]
        segs = _lines(drs)
        vert = [s for s in segs if abs(s[0] - s[2]) < 1e-3]
        horiz = [s for s in segs if abs(s[1] - s[3]) < 1e-3]
        yaxis = max(vert, key=lambda s: abs(s[3] - s[1]))
        ax_x = yaxis[0]
        ax_lo = max(yaxis[1], yaxis[3])  # x axis row (bottom of y axis)
        # y ticks: short horizontal lines ending on the y axis
        ticks = sorted({round(s[1], 3) for s in horiz
                        if abs(max(s[0], s[2]) - ax_x) < 0.05 and abs(s[2] - s[0]) < 2})
        nums = []
        for x0, y0, x1, y1, t in words:
            if x1 <= ax_x and win[1] <= y0 and y1 <= win[3]:
                try:
                    nums.append(((y0 + y1) / 2, float(t)))
                except ValueError:
                    pass
        marks = []
        for ty in ticks:
            yc, v = min(nums, key=lambda n: abs(n[0] - ty))
            if abs(yc - ty) > 2:
                raise ValueError(f"panel {panel}: no label beside tick at {ty}")
            marks.append((ty, v))
        if len({v for _, v in marks}) != len(marks) or len(marks) < 3:
            raise ValueError(f"panel {panel}: tick labels {marks}")
        cal = calibrate(marks)
        unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
        # category ticks: short vertical lines hanging below the x axis
        cats = sorted({round(s[0], 3) for s in vert
                       if abs(min(s[1], s[3]) - ax_lo) < 0.05 and abs(s[3] - s[1]) < 2 and s[0] > ax_x + 1})
        if len(cats) != 3:
            raise ValueError(f"panel {panel}: category ticks {cats}")
        markers = [d["rect"] for d in drs if d.get("fill") is not None
                   and d["rect"].width <= MARKER_MAX and d["rect"].height <= MARKER_MAX]
        for gi, g in enumerate(ORDER):
            if (panel, g) not in LABELS:
                continue
            cx = cats[gi]
            mine = [r for r in markers
                    if min(range(3), key=lambda k: abs((r.x0 + r.x1) / 2 - cats[k])) == gi]
            pts = []
            for r in sorted(mine, key=lambda r: ((r.y0 + r.y1) / 2, r.x0)):
                mx, my = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
                pts.append(point(cal, my, unc, (mx, my)))
            # mean: the longest horizontal line centred on the category tick above the x axis
            centred = [s for s in horiz if abs((s[0] + s[2]) / 2 - cx) < 0.1 and s[1] < ax_lo - 0.5
                       and abs(s[2] - s[0]) > 5]
            mean = max(centred, key=lambda s: abs(s[2] - s[0]))
            # SEM stem: a vertical line on the tick with a centred cap at both ends (a significance bar's drop line
            # can also stand on the tick, but it has no caps)
            def capped(y):
                return any(abs(s[1] - y) < 0.05 and s is not mean for s in centred)
            stem = [s for s in vert if abs(s[0] - cx) < 0.05 and max(s[1], s[3]) < ax_lo - 0.5
                    and capped(s[1]) and capped(s[3])]
            if len(stem) != 1:
                raise ValueError(f"panel {panel} {g}: SEM stems {stem}")
            top = min(stem[0][1], stem[0][3])
            mp = point(cal, mean[1], unc, (cx, mean[1]))
            ep = point(cal, top, unc, (cx, top))
            entry = {"points": pts, "countable": True,
                     "bar": {"mean": [mp["value"], mp["lo"], mp["hi"]], "error": [ep["value"], ep["lo"], ep["hi"]]}}
            for label in LABELS[(panel, g)]:
                groups[label] = entry
    return {"groups": groups}
