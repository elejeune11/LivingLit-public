"""Supplemental Fig. 3D-3G, page 14 of cir-141-828-s001.pdf: succinic, fumaric, aconitic and citric acid in WT and
MYH7 403/+ iPSC-CMs; individual samples with mean ± SEM.

The panels are vector drawings. Every sample is a small filled circle (four Bezier curves, about 2.2 pt across;
black WT, red 403/+). Each group's mean is a 32 pt horizontal line centred on the group's category tick; its SEM
bar is a vertical stem on the tick with a 16 pt cap at each end (each cap drawn as one path), the upper cap being
the upper end of the error bar. The mean line is drawn over the markers, but markers are read from their own
vector coordinates, so nothing is hidden.

Axes: the y axis is the long vertical line of each panel; its tick marks are the 1 pt horizontal lines ending on it,
each paired with the numeric word printed to its left. The category ticks are the short vertical lines hanging below
the x axis (WT, 403/+ from left to right); each marker goes to the nearer tick. The p-value bracket's drop lines stand
on the category ticks too, but carry no caps, so they are not taken for an SEM stem. The interval is 0.5 pt plus
the calibration misfit.
"""
from __future__ import annotations

from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

# panel windows within the page (pt): x0, top, x1, bottom
PANELS = {"D": (205, 95, 330, 200), "E": (205, 200, 330, 310), "F": (205, 310, 330, 420), "G": (205, 420, 330, 530)}
ORDER = ["wt", "h403"]  # category ticks, left to right
MARKER_MAX = 3.0  # pt: a marker's box; every other filled shape is larger or absent


def _inside(r, win):
    return r.x0 >= win[0] and r.x1 <= win[2] and r.y0 >= win[1] and r.y1 <= win[3]


def _stroked(drs):
    """Unfilled paths made only of straight lines: (rect, [(x0, y0, x1, y1), ...])."""
    out = []
    for d in drs:
        if d.get("fill") is not None or not d["items"] or any(it[0] != "l" for it in d["items"]):
            continue
        out.append((d["rect"], [(it[1].x, it[1].y, it[2].x, it[2].y) for it in d["items"]]))
    return out


def read(fig):
    words = fig.words()
    groups = {}
    for panel, win in PANELS.items():
        drs = [d for d in fig.drawings() if _inside(d["rect"], win)]
        paths = _stroked(drs)
        segs = [s for _, ss in paths for s in ss]
        vert = [s for s in segs if abs(s[0] - s[2]) < 1e-3]
        yaxis = max(vert, key=lambda s: abs(s[3] - s[1]))
        ax_x = yaxis[0]
        ax_lo = max(yaxis[1], yaxis[3])  # x axis row (bottom of y axis)
        # y ticks: short horizontal single-line paths ending on the y axis
        ticks = sorted({round(r.y0, 3) for r, ss in paths if len(ss) == 1 and r.height < 1e-3
                        and abs(r.x1 - ax_x) < 0.05 and r.width < 2})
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
        if len(cats) != len(ORDER):
            raise ValueError(f"panel {panel}: category ticks {cats}")
        markers = [d["rect"] for d in drs if d.get("fill") is not None
                   and d["rect"].width <= MARKER_MAX and d["rect"].height <= MARKER_MAX]
        for gi, g in enumerate(ORDER):
            cx = cats[gi]
            mine = [r for r in markers
                    if min(range(len(cats)), key=lambda k: abs((r.x0 + r.x1) / 2 - cats[k])) == gi]
            pts = []
            for r in sorted(mine, key=lambda r: ((r.y0 + r.y1) / 2, r.x0)):
                mx, my = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
                pts.append(point(cal, my, unc, (mx, my)))
            # flat paths centred on the tick above the x axis: the mean line (longest) and the two SEM caps
            centred = [r for r, _ in paths if r.height < 1e-3 and r.width > 5 and abs((r.x0 + r.x1) / 2 - cx) < 0.1
                       and r.y0 < ax_lo - 0.5]
            mean = max(centred, key=lambda r: r.width)
            caps = [r for r in centred if r.width < mean.width - 1]

            def capped(y):
                return any(abs(r.y0 - y) < 0.05 for r in caps)

            stem = [s for s in vert if abs(s[0] - cx) < 0.1 and max(s[1], s[3]) < ax_lo - 0.5
                    and capped(s[1]) and capped(s[3])]
            if len(stem) != 1:
                raise ValueError(f"panel {panel} {g}: SEM stems {stem}")
            top = min(stem[0][1], stem[0][3])
            mp = point(cal, mean.y0, unc, (cx, mean.y0))
            ep = point(cal, top, unc, (cx, top))
            groups[f"{panel} {g}"] = {
                "points": pts, "countable": True,
                "bar": {"mean": [mp["value"], mp["lo"], mp["hi"]], "error": [ep["value"], ep["lo"], ep["hi"]]}}
    return {"groups": groups}
