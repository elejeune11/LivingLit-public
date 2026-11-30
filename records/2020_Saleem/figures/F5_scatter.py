"""Figure 5 (2020_Saleem): EHTs, 6 positive inotropes at 0.5, 0.7, 1.0, 1.5 and 2.0 Hz pacing; % change relative to
baseline at the respective frequency, for contraction amplitude (CA), contraction time (CT) and relaxation time (RT).
One raster image (page 16, about 175 dpi in the source) holding 18 scatter panels (6 rows: Epi, For, Lev, Pim, Dob,
Mil; 3 columns: CA, CT, RT) and, to the right, average force-peak traces (not read; outside the crop).
Each panel: grey dots (individual EHTs) and one coloured horizontal line per frequency (blue, pink, purple, green,
red), a dotted zero line; asterisks above the axis.

Baseline groups are not plotted: every value is a change relative to baseline at the same frequency, so the baseline
groups (f5_bl_*) have no points or line to read and are not returned.

Axis: per panel, the y axis is the long vertical dark run; y ticks are the short dark marks just left of it, matched
top to bottom to the printed labels 100, 50, 0, -50 (the same in all 18 panels). Group centres are the 5 x tick marks
below the (detached) x axis, in printed order 0.5, 0.7, 1.0, 1.5, 2.0 Hz.

Points: dark grey pixels (coloured excluded); coloured pixels lying between dark pixels (a line drawn across a dot)
are filled back into the dot; the zero line's dots are removed where no dot lies above and below. The coloured line
is read as the group mean (the legend does not say mean or median). A group is countable only if it shows exactly 6
separate dot-sized blobs (n = 6 EHTs/compound) and none merged; otherwise only its line is returned, as dots hidden
under the line or touching each other cannot be counted. Uncertainty: 0.6 px at 300 dpi, plus half a source pixel
(the image is about 175 dpi, so rendering at 300 dpi interpolates), plus the calibration misfit.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
UNC_PX = 0.6 + 0.5 * 300 / 175  # 300-dpi reading uncertainty plus half a source pixel, in 300-dpi px
Y_LABELS = [100, 50, 0, -50]  # printed y tick labels, top to bottom, every panel
N_PRINTED = 6  # "6 EHTs/compound"

ROWS = ["Epi", "For", "Lev", "Pim", "Dob", "Mil"]
COLS = ["coa", "cot", "ret"]
FREQS = ["0p5", "0p7", "1p0", "1p5", "2p0"]
FREQ_HZ = [0.5, 0.7, 1.0, 1.5, 2.0]
# items of unit F5: item id = F5_<compound>_<measure>_<freq>; drug group f5_<compound>_<freq>
ITEMS = [
    "F5_Epi_coa_0p5", "F5_Epi_coa_0p7", "F5_Epi_coa_1p0", "F5_For_coa_0p5", "F5_For_coa_0p7", "F5_For_coa_1p0",
    "F5_Lev_coa_0p5", "F5_Lev_coa_0p7", "F5_Pim_coa_0p5", "F5_Pim_coa_0p7", "F5_Pim_coa_1p0", "F5_Dob_coa_0p5",
    "F5_Dob_coa_0p7", "F5_Mil_coa_0p5", "F5_Mil_coa_0p7", "F5_Mil_coa_1p0",
    "F5_Epi_cot_0p5", "F5_Epi_cot_0p7", "F5_Epi_cot_1p0", "F5_Epi_cot_1p5", "F5_For_cot_0p5", "F5_For_cot_0p7",
    "F5_For_cot_1p0", "F5_For_cot_1p5", "F5_For_cot_2p0", "F5_Lev_cot_0p7", "F5_Lev_cot_1p0", "F5_Lev_cot_1p5",
    "F5_Pim_cot_0p5", "F5_Pim_cot_0p7", "F5_Pim_cot_2p0", "F5_Dob_cot_0p5", "F5_Dob_cot_0p7", "F5_Dob_cot_1p0",
    "F5_Dob_cot_1p5", "F5_Dob_cot_2p0", "F5_Mil_cot_0p5", "F5_Mil_cot_0p7", "F5_Mil_cot_1p0", "F5_Mil_cot_1p5",
    "F5_Mil_cot_2p0",
    "F5_Epi_ret_0p7", "F5_For_ret_1p0", "F5_For_ret_1p5", "F5_For_ret_2p0", "F5_Lev_ret_0p5", "F5_Lev_ret_0p7",
    "F5_Pim_ret_0p5", "F5_Pim_ret_0p7", "F5_Dob_ret_0p5", "F5_Dob_ret_1p5", "F5_Mil_ret_1p5", "F5_Mil_ret_2p0",
]


def _runs(m):
    """(start, end) of True runs in a 1-D boolean array."""
    d = np.diff(np.concatenate([[0], m.astype(int), [0]]))
    return list(zip(np.where(d == 1)[0].tolist(), np.where(d == -1)[0].tolist()))


def _axes(dark):
    """y axes: vertical dark runs longer than 120 px, grouped per panel -> (x0, x1, top, bottom)."""
    found = []
    for x in range(dark.shape[1]):
        for a, b in _runs(dark[:, x]):
            if b - a > 120:
                found.append((x, a, b))
    panels = []
    for x, a, b in found:
        for p in panels:
            if x - p["x"][-1] <= 2 and abs(p["a"] - a) < 20:
                p["x"].append(x)
                p["a"], p["b"] = min(p["a"], a), max(p["b"], b)
                break
        else:
            panels.append({"x": [x], "a": a, "b": b})
    return [(min(p["x"]), max(p["x"]), p["a"], p["b"]) for p in panels]


def _shift(m, dy, dx):
    H, W = m.shape
    out = np.zeros_like(m)
    ys, yd = (slice(dy, None), slice(None, H - dy)) if dy >= 0 else (slice(None, H + dy), slice(-dy, None))
    xs, xd = (slice(dx, None), slice(None, W - dx)) if dx >= 0 else (slice(None, W + dx), slice(-dx, None))
    out[ys, xs] = m[yd, xd]
    return out


def _panel(gray, dark, colour, ax0, ax1, top, bottom, right_end):
    # y ticks: dark pixels in the 6 columns just left of the axis line
    band = dark[top - 4:bottom + 4, ax0 - 6:ax0].sum(axis=1) >= 3
    ticks = []
    for a, b in _runs(band):
        rows = np.arange(a, b) + top - 4
        w = (255 - gray[rows][:, ax0 - 6:ax0]).sum(axis=1).astype(float)
        ticks.append(float((rows * w).sum() / w.sum()))
    if len(ticks) != len(Y_LABELS):
        raise ValueError(f"panel at x={ax0}, y={top}: {len(ticks)} y ticks found, expected {len(Y_LABELS)}")
    cal = calibrate(list(zip(ticks, Y_LABELS)))
    misfit_px = cal.residual / abs(cal.slope)
    y0 = ticks[Y_LABELS.index(0)]
    # x axis: rows below the plot whose dark run spans most of the panel width
    width = right_end - ax1 - 20
    xa_rows = [y for y in range(bottom - 5, bottom + 40) if dark[y, ax1 + 20:right_end].sum() > 0.8 * width]
    if not xa_rows:
        raise ValueError(f"panel at x={ax0}, y={top}: no x axis found")
    below = max(xa_rows) + 1
    tick_cols = dark[below + 1:below + 4, ax1 + 10:right_end].sum(axis=0) >= 2
    centres = [ax1 + 10 + (a + b - 1) / 2 for a, b in _runs(tick_cols)]
    if len(centres) != len(FREQS):
        raise ValueError(f"panel at x={ax0}, y={top}: {len(centres)} x ticks found, expected {len(FREQS)}")
    spacing = float(np.median(np.diff(centres)))

    # dot mask within the plot area (from the top of the y axis to just above the x axis)
    y_lo, y_hi = top, min(xa_rows) - 1
    x_lo, x_hi = ax1 + 2, right_end
    blk = dark[y_lo:y_hi, x_lo:x_hi].copy()
    col = colour[y_lo:y_hi, x_lo:x_hi]
    above = np.zeros_like(blk); belw = np.zeros_like(blk); left = np.zeros_like(blk); right = np.zeros_like(blk)
    for s in range(1, 7):
        above |= _shift(blk, s, 0); belw |= _shift(blk, -s, 0)
        left |= _shift(blk, 0, s); right |= _shift(blk, 0, -s)
    m = blk | (col & ((above & belw) | (left & right)))
    zr = int(round(y0)) - y_lo
    for x in range(m.shape[1]):  # the dotted zero line, where no dot covers it
        if not (m[zr - 4, x] or m[zr + 4, x]):
            m[zr - 2:zr + 3, x] = False
    found = blobs(m, min_area=6)
    big = [b for b in found if b["area"] >= 8]
    single = float(np.median([b["area"] for b in big])) if big else 30.0
    diam = float(np.median([max(b["box"][2], b["box"][3]) for b in big])) if big else 6.0
    groups = {}
    for gi, cx in enumerate(centres):
        mine = [b for b in found if abs(b["x"] + x_lo - cx) <= spacing / 2 and b["area"] >= 0.45 * single]
        merged = [b for b in mine if b["area"] > 1.45 * single or max(b["box"][2], b["box"][3]) > 1.35 * diam]
        xs0, xs1 = int(cx - spacing / 2), int(cx + spacing / 2)
        rrows = [y for y in range(y_lo, y_hi) if colour[y, xs0:xs1].sum() >= 15]
        mean = None
        if rrows:
            w = np.array([colour[y, xs0:xs1].sum() for y in rrows], float)
            ym = float((np.array(rrows) * w).sum() / w.sum())
            u = UNC_PX + misfit_px + (max(rrows) - min(rrows)) / 2
            v = cal.value(ym)
            lo, hi = cal.interval(ym, u)
            mean = [v, min(lo, v), max(hi, v)]
        countable = not merged and len(mine) == N_PRINTED
        pts = [(b["y"] + y_lo, b["x"] + x_lo) for b in sorted(mine, key=lambda b: (b["y"], b["x"]))] if countable else []
        groups[gi] = {"points": pts, "countable": countable, "mean": mean, "n_blobs": len(mine),
                      "merged": len(merged)}
    return {"cal": cal, "misfit_px": misfit_px, "groups": groups}


def _masks(img):
    mx = img.max(axis=2).astype(int)
    mn = img.min(axis=2).astype(int)
    dark = (mx < 170) & (mx - mn < 60)  # grey dots, axes, text (dots are grey with a dark core)
    colour = (mx - mn) > 90  # the coloured group lines
    return mx, dark, colour


def read(fig):
    img, scale = fig.render(DPI)
    gray, dark, colour = _masks(img)
    axes = _axes(dark)
    if len(axes) != 18:
        raise ValueError(f"{len(axes)} panels found, expected 18")
    col_x = sorted({a[0] for a in axes})
    cols = []
    for x in col_x:
        if not cols or x - cols[-1] > 50:
            cols.append(x)
    row_y = []
    for t in sorted(a[2] for a in axes):
        if not row_y or t - row_y[-1] > 50:
            row_y.append(t)
    W = img.shape[1]
    panels = {}
    for ax0, ax1, top, bottom in axes:
        ci = min(range(3), key=lambda i: abs(cols[i] - ax0))
        ri = min(range(6), key=lambda i: abs(row_y[i] - top))
        right_end = min(ax1 + 345, W - 1)  # panels are about 345 px wide at 300 dpi
        panels[(ROWS[ri], COLS[ci])] = _panel(gray, dark, colour, ax0, ax1, top, bottom, right_end)
    out = {}
    for item in ITEMS:
        _, cmp, meas, fq = item.split("_")
        p = panels[(cmp, meas)]
        gi = FREQS.index(fq)
        gr = p["groups"][gi]
        u = UNC_PX + p["misfit_px"]
        pts = [point(p["cal"], py, u, fig.to_page(px, py, scale)) for py, px in gr["points"]]
        entry = {"points": pts, "countable": gr["countable"]}
        if gr["mean"] is not None:
            entry["bar"] = {"mean": gr["mean"]}
        out[f"{item}/f5_{cmp}_{fq}"] = entry
    return {"groups": out}


def diagnose(fig):
    """Per panel and group: blobs found, merged blobs, line value (for the report; not used by the audit)."""
    img, scale = fig.render(DPI)
    mx, dark, colour = _masks(img)
    axes = _axes(dark)
    rows = []
    for ax0, ax1, top, bottom in sorted(axes, key=lambda a: (a[2] // 100, a[0])):
        p = _panel(mx, dark, colour, ax0, ax1, top, bottom, min(ax1 + 345, img.shape[1] - 1))
        rows.append((ax0, top, {gi: (g["n_blobs"], g["merged"], None if g["mean"] is None else round(g["mean"][0], 1))
                                for gi, g in p["groups"].items()}))
    return rows
