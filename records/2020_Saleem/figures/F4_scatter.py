"""Figure 4 (2020_Saleem): % change from vehicle in contraction time (CT) and relaxation time (RT), 2D monolayers,
8 positive inotropes. One raster image (page 15) holding 16 scatter panels: 4 rows x 4 columns; columns 1-2 are
CT/RT of Epinephrine, Forskolin, Levosimendan, Pimobendan; columns 3-4 are CT/RT of Dobutamine, Milrinone,
Omecamtiv Mecarbil, Terbutaline. Each panel: black dots (individual wells) and a red horizontal line per group,
a black dotted zero line and a red dotted vertical line (free plasma concentration).

Axis: y ticks are raster; their rows are found as short dark tick marks left of the y axis and matched, top to
bottom, to the printed labels 200, 100, 0, -100 (the same in all 16 panels). Group centres are the x tick marks
below the x axis, in printed order (Vehicle first).

Points: dark pixels (red excluded); red pixels lying between dark pixels (the red line or the red dashed line
drawn across a dot) are filled back into the dot; the zero line's dots are removed where no dot lies above and
below. A group is countable only if every blob in it is the size of one dot; otherwise only its red line is
returned (bar mean), as overlapping raster markers cannot be counted.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
UNC_PX = 0.6  # raster reading uncertainty at 300 dpi
Y_LABELS = [200, 100, 0, -100]  # printed y tick labels, top to bottom, every panel

LEFT = ["Epi", "For", "Lev", "Pim"]
RIGHT = ["Dob", "Mil", "OM", "Ter"]
CONCS = {
    "Epi": ["veh", "0p01", "0p03", "0p1", "0p3", "1"],
    "For": ["veh", "0p1", "0p3", "1", "3", "10"],
    "Lev": ["veh", "0p01", "0p03", "0p1", "0p3", "1"],
    "Pim": ["veh", "1", "3", "10", "30", "100"],
    "Dob": ["veh", "0p1", "0p3", "1", "3", "10"],
    "Mil": ["veh", "1", "3", "10", "30", "100"],
    "OM": ["veh", "0p01", "0p03", "0p1", "0p3", "1"],
    "Ter": ["veh", "0p1", "0p3", "1", "3", "10"],
}
# item -> (compound, measure code); groups compared are the item's two groups
ITEMS = {
    "F4_Epi_co_1": ("Epi", "co", "1"), "F4_Epi_re_0p3": ("Epi", "re", "0p3"), "F4_Epi_re_1": ("Epi", "re", "1"),
    "F4_For_re_0p3": ("For", "re", "0p3"), "F4_For_re_1": ("For", "re", "1"), "F4_For_re_3": ("For", "re", "3"),
    "F4_For_re_10": ("For", "re", "10"),
    "F4_Pim_co_100": ("Pim", "co", "100"), "F4_Pim_re_100": ("Pim", "re", "100"),
    "F4_Dob_re_0p3": ("Dob", "re", "0p3"), "F4_Dob_re_1": ("Dob", "re", "1"), "F4_Dob_re_10": ("Dob", "re", "10"),
    "F4_Mil_re_100": ("Mil", "re", "100"),
    "F4_OM_co_0p01": ("OM", "co", "0p01"), "F4_OM_co_0p3": ("OM", "co", "0p3"), "F4_OM_co_1": ("OM", "co", "1"),
    "F4_OM_re_0p01": ("OM", "re", "0p01"),
    "F4_Ter_co_0p3": ("Ter", "co", "0p3"), "F4_Ter_co_10": ("Ter", "co", "10"), "F4_Ter_re_1": ("Ter", "re", "1"),
    "F4_Ter_re_10": ("Ter", "re", "10"),
}


def _runs(mask_1d):
    """(start, end) of True runs in a 1-D boolean array."""
    out, i, n = [], 0, len(mask_1d)
    while i < n:
        if mask_1d[i]:
            j = i
            while j < n and mask_1d[j]:
                j += 1
            out.append((i, j))
            i = j
        else:
            i += 1
    return out


def _axes(dark):
    """y-axis columns and their row spans: vertical dark runs longer than 150 px, grouped per panel."""
    H, W = dark.shape
    found = []
    for x in range(W):
        for a, b in _runs(dark[:, x]):
            if b - a > 150:
                found.append((x, a, b))
    panels = []
    for x, a, b in found:
        for p in panels:
            if abs(p["x"][-1] - x) <= 2 and abs(p["a"] - a) < 20:
                p["x"].append(x)
                break
        else:
            panels.append({"x": [x], "a": a, "b": b})
    out = []
    for p in panels:
        out.append((float(np.mean(p["x"])), min(p["x"]), max(p["x"]), p["a"], p["b"]))
    return out


def _panel(img, dark, red, ax_x, ax_x0, top, bottom, right_end):
    gray = img.max(axis=2).astype(float)
    while dark[top:bottom, ax_x0 - 1].mean() > 0.8:  # leftmost column of the axis line
        ax_x0 -= 1
    # y ticks: dark pixels just left of the axis line
    band = (gray[top - 6:bottom + 6, ax_x0 - 7:ax_x0 - 1] < 200).sum(axis=1) >= 3
    ticks = []
    for a, b in _runs(band):
        rows = np.arange(a, b) + top - 6
        w = (255 - gray[rows][:, ax_x0 - 7:ax_x0 - 1]).sum(axis=1)
        ticks.append(float((rows * w).sum() / w.sum()))
    if len(ticks) != len(Y_LABELS):
        raise ValueError(f"panel at x={ax_x:.0f}, y={top}: {len(ticks)} y ticks found, expected {len(Y_LABELS)}")
    cal = calibrate(list(zip(ticks, Y_LABELS)))
    misfit_px = cal.residual / abs(cal.slope)
    y0 = ticks[Y_LABELS.index(0)]
    # x axis: the row below the plot with the longest dark run right of the y axis
    rows = range(bottom, bottom + 40)
    xa = max(rows, key=lambda y: dark[y, ax_x0 + 20:right_end].sum())
    xa_rows = [y for y in rows if dark[y, ax_x0 + 20:right_end].sum() > 0.8 * (right_end - ax_x0 - 20)]
    below = max(xa_rows) + 1
    tick_cols = dark[below:below + 3, ax_x0 + 10:right_end].sum(axis=0) >= 2
    centres = [ax_x0 + 10 + (a + b - 1) / 2 for a, b in _runs(tick_cols)]
    if len(centres) != 6:
        raise ValueError(f"panel at x={ax_x:.0f}, y={top}: {len(centres)} x ticks found, expected 6")
    spacing = float(np.median(np.diff(centres)))

    # dot mask within the plot area
    y_lo, y_hi = int(ticks[0]) - 12, min(xa_rows) - 1
    x_lo, x_hi = ax_x0 + 3, right_end
    blk = dark[y_lo:y_hi, x_lo:x_hi].copy()
    rd = red[y_lo:y_hi, x_lo:x_hi]
    H, W = blk.shape
    k = 6

    def shifted(m, dy, dx):
        out = np.zeros_like(m)
        ys, yd = (slice(dy, None), slice(None, H - dy)) if dy >= 0 else (slice(None, H + dy), slice(-dy, None))
        xs, xd = (slice(dx, None), slice(None, W - dx)) if dx >= 0 else (slice(None, W + dx), slice(-dx, None))
        out[ys, xs] = m[yd, xd]
        return out

    above = np.zeros_like(blk); belowm = np.zeros_like(blk); left = np.zeros_like(blk); rightm = np.zeros_like(blk)
    for s in range(1, k + 1):
        above |= shifted(blk, s, 0)
        belowm |= shifted(blk, -s, 0)
        left |= shifted(blk, 0, s)
        rightm |= shifted(blk, 0, -s)
    fill = rd & ((above & belowm) | (left & rightm))
    m = blk | fill
    # remove the dotted zero line where no dot covers it
    zr = int(round(y0)) - y_lo
    for x in range(W):
        if not (m[zr - 4, x] or m[zr + 4, x]):
            m[zr - 2:zr + 3, x] = False
    found = blobs(m, min_area=8)
    if not found:
        return {}
    areas = sorted(b["area"] for b in found if b["area"] >= 40)
    single = float(np.median(areas))
    diam = float(np.median([max(b["box"][2], b["box"][3]) for b in found if b["area"] >= 40]))
    groups = {}
    for gi, cx in enumerate(centres):
        gx = cx - x_lo
        mine = [b for b in found if abs(b["x"] - gx) <= spacing / 2 and b["area"] >= 0.45 * single]
        merged = [b for b in mine if b["area"] > 1.45 * single or max(b["box"][2], b["box"][3]) > 1.35 * diam]
        # red line of this group: rows with a horizontal red run of at least 10 px near the group centre
        xs0, xs1 = int(cx - spacing / 2), int(cx + spacing / 2)
        rrows = [y for y in range(y_lo, y_hi) if red[y, xs0:xs1].sum() >= 10]
        mean = None
        if rrows:
            w = np.array([red[y, xs0:xs1].sum() for y in rrows], float)
            ym = float((np.array(rrows) * w).sum() / w.sum())
            u = UNC_PX + misfit_px + (max(rrows) - min(rrows)) / 2
            v = cal.value(ym)
            lo, hi = cal.interval(ym, u)
            mean = [v, min(lo, v), max(hi, v)]
        pts = []
        if not merged:
            for b in sorted(mine, key=lambda b: (b["y"], b["x"])):
                py, px = b["y"] + y_lo, b["x"] + x_lo
                pts.append((py, px))
        groups[gi] = {"points": pts, "countable": not merged, "mean": mean, "n_blobs": len(mine),
                      "merged": len(merged)}
    return {"cal": cal, "misfit_px": misfit_px, "groups": groups}


def read(fig):
    img, scale = fig.render(DPI)
    dark = img.max(axis=2) < 140
    r, g, b = (img[:, :, i].astype(int) for i in range(3))
    red = (r > 150) & (g < 120) & (b < 120)
    axes = sorted(_axes(dark), key=lambda t: (round(t[3] / 100), t[0]))
    if len(axes) != 16:
        raise ValueError(f"{len(axes)} panels found, expected 16")
    xs = sorted({round(a[0]) for a in axes})
    cols = []
    for x in xs:
        if not cols or x - cols[-1] > 50:
            cols.append(x)
    W = img.shape[1]
    panels = {}
    for ax_x, x0, x1, top, bottom in axes:
        ci = min(range(len(cols)), key=lambda i: abs(cols[i] - ax_x))
        ri = sorted({round(a[3] / 100) for a in axes}).index(round(top / 100))
        right_end = min(int(ax_x) + 345, W - 1)  # panels are about 345 px wide at 300 dpi
        cmp = (LEFT if ci < 2 else RIGHT)[ri]
        meas = "co" if ci % 2 == 0 else "re"
        panels[(cmp, meas)] = _panel(img, dark, red, ax_x, x0, top, bottom, right_end)
    out = {}
    for item, (cmp, meas, conc) in ITEMS.items():
        p = panels[(cmp, meas)]
        for c in (conc, "veh"):
            gi = CONCS[cmp].index(c)
            gr = p["groups"][gi]
            u = UNC_PX + p["misfit_px"]
            pts = [point(p["cal"], py, u, fig.to_page(px, py, scale)) for py, px in gr["points"]]
            entry = {"points": pts, "countable": gr["countable"]}
            if gr["mean"] is not None:
                entry["bar"] = {"mean": gr["mean"]}
            out[f"{item}/f4_{cmp}_{c}"] = entry
    return {"groups": out}
