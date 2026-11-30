"""Online Fig. VII C and D of 2018_Hu (NIHMS1506646-supplement-313249_Online.pdf p. 16): H7-ESC-CMs, vector dot plots.

C: sarcomere lengths (µm); D: cell size (µm²). Five columns each, left to right: GFAM Control, GFAM+GSKA, GFAM+CTM,
GFAM+GSKA+CTM, FAM Control. Every marker is its own vector path (a filled shape; squares and triangles also carry a
separate stroke-only outline path, which is skipped), so each marker is counted even where markers overlap. Each
column has a mean line (~21-23 pt wide), a vertical whisker and two caps (~10-11 pt wide); the kind of whisker
(SD/SEM) is not stated in the legend.

The tick labels are small raster images (no text layer), so their values are listed below as printed; the tick marks
themselves are vector lines (3.5 pt wide) left of the y axis and are matched to the labels bottom to top. Columns are
found from the five category tick marks under the x axis; markers are assigned to the nearest one.

Marker positions are the centres of their bounding boxes (for triangles the centroid lies h/6 ≈ 0.4 pt off it, inside
the 0.5 pt vector interval). Panels A, B and E are bars with error bars only (no individual points) and are not read.
Only the groups compared by an S7C or S7D item are returned (GFAM+CTM and GFAM+GSKA+CTM are in no item).
"""
from __future__ import annotations

from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

ORDER = ["GFAM_c", "GFAM_gska", "GFAM_ctm", "GFAM_gc", "FAM_c"]  # left to right
PANELS = {  # panel: (x range of the panel in page pt, y tick labels as printed bottom to top)
    "C": ((60.0, 300.0), [1.0, 1.5, 2.0, 2.5]),
    "D": ((300.0, 540.0), [0.0, 2000.0, 4000.0, 6000.0]),
}
ITEMS = {"C": {"S7C_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "S7C_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]},
         "D": {"S7D_FAM_vs_GFAM": ["FAM_c", "GFAM_c"], "S7D_GFAMgska_vs_FAM": ["GFAM_gska", "FAM_c"]}}
MARKER = (1.8, 3.2)  # pt: marker bounding boxes are 2.3-2.5 pt


def _lines(drs):
    """Single straight segments: (x0, y0, x1, y1) of horizontal or vertical lines."""
    out = []
    for d in drs:
        if len(d["items"]) == 1 and d["items"][0][0] == "l" and d.get("fill") is None:
            r = d["rect"]
            if r.width < 0.05 or r.height < 0.05:
                out.append((r.x0, r.y0, r.x1, r.y1))
    return out


def _panel(drs, xr, labels):
    inside = [d for d in drs if xr[0] <= d["rect"].x0 < xr[1]]  # by left edge: the x axis runs past 300
    lines = _lines(inside)
    hor = [l for l in lines if l[3] - l[1] < 0.05]
    ver = [l for l in lines if l[2] - l[0] < 0.05]
    yaxis = max(ver, key=lambda l: l[3] - l[1])
    xaxis = max(hor, key=lambda l: l[2] - l[0])
    ax = yaxis[0]
    yticks = sorted((l for l in hor if abs(l[2] - ax) < 0.1 and 3.0 < l[2] - l[0] < 4.0), key=lambda l: -l[1])
    if len(yticks) != len(labels):
        raise ValueError(f"{len(yticks)} y tick marks for {len(labels)} labels")
    cal = calibrate([(l[1], v) for l, v in zip(yticks, labels)])
    cats = sorted(l[0] for l in ver if abs(l[1] - xaxis[1]) < 0.1 and 3.0 < l[3] - l[1] < 4.0)
    if len(cats) != len(ORDER):
        raise ValueError(f"{len(cats)} category ticks for {len(ORDER)} columns")
    half = min(b - a for a, b in zip(cats, cats[1:])) / 2
    plot = [l for l in hor if l[1] < xaxis[1] - 0.5 and l[0] > ax + 0.5]
    groups = {}
    for grp, cx in zip(ORDER, cats):
        mine = [l for l in plot if abs((l[0] + l[2]) / 2 - cx) < 0.3]
        means = [l for l in mine if l[2] - l[0] > 18]
        caps = sorted((l for l in mine if 8 < l[2] - l[0] < 14), key=lambda l: l[1])
        if len(means) != 1 or len(caps) != 2:
            raise ValueError(f"column at x={cx}: {len(means)} mean lines, {len(caps)} caps")
        pts = []
        for d in inside:
            r = d["rect"]
            if d.get("fill") is None or not (MARKER[0] < r.width < MARKER[1] and MARKER[0] < r.height < MARKER[1]):
                continue
            mx, my = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            if abs(mx - cx) < half and my < xaxis[1]:
                pts.append(point(cal, my, VECTOR_UNCERTAINTY_PT, (mx, my)))
        pts.sort(key=lambda p: -p["value"])
        groups[grp] = {"points": pts, "mean": point(cal, means[0][1], VECTOR_UNCERTAINTY_PT, (cx, means[0][1])),
                       "error": point(cal, caps[0][1], VECTOR_UNCERTAINTY_PT, (cx, caps[0][1]))}
    return cal, groups


def _iv(p, cal):
    return [p["value"], p["lo"] - cal.residual, p["hi"] + cal.residual]


def read(fig):
    drs = fig.drawings()
    out = {}
    for panel, (xr, labels) in PANELS.items():
        cal, groups = _panel(drs, xr, labels)
        for item, grps in ITEMS[panel].items():
            for grp in grps:
                g = groups[grp]
                pts = [dict(p, lo=p["lo"] - cal.residual, hi=p["hi"] + cal.residual) for p in g["points"]]
                out[f"{item}/{grp}"] = {"points": pts, "countable": True,
                                        "bar": {"mean": _iv(g["mean"], cal), "error": _iv(g["error"], cal)}}
    return {"groups": out}
