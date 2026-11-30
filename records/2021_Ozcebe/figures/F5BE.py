"""Fig. 5B–E (main.pdf p. 8): after ischemia/reperfusion injury, (B) cell survival (%), (C) ROS generation (RFU),
(D) cytochrome c release (RFU) and (E) apoptotic cell % (clvCas3+) of young iCM (top row) and aged iCM (bottom row)
on fibronectin, young, adult and aged ECM. Mean ± SD with individual points (legend: n ≥ 3).

Fig. 5 is one embedded raster image (no text layer, no vector objects), native at 300 dpi; rendered here at 300 dpi.
Only the subplots that hold a listed group are read: B young, C young, C aged, D aged, E aged. Fig. 5A (micrographs)
and 5F (heat map of a protein array, one value per group, no individual points) are not read.
- y axis: the axis line is the darkest long column near the guess; tick stubs are the dark runs just left of it;
  their values are the printed tick labels (top to bottom), read off the figure and listed below.
- categories: tick stubs just below the x axis, left to right: Fibronectin, Young ECM, Adult ECM, Aged ECM.
- markers: filled black discs, isolated from lines and text by a morphological opening with a disc smaller than a
  marker (lines, brackets, text strokes and asterisks are thinner). A group is countable only if every disc in its
  column stands alone (opened component area within 0.6–1.35 × the subplot's single-disc area, and no two disc
  centres closer than 1.1 disc diameters); otherwise only its bar is returned, with countable false.
- bars: mean line = the long symmetric horizontal line at the category centre; error bar caps = the short symmetric
  ones; error = the cap above the mean. Disc pixels inside a line do not break it; a line hidden under discs is
  not found, and the bar is then omitted (or given without its error).
Intervals: 0.6 px at 300 dpi plus the calibration misfit.
"""
import numpy as np
import cv2

from livinglit.figures.source import calibrate, dark_mask, blobs, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
COLUMNS = ["FN", "young", "adult", "aged"]
# subplot: approximate y-axis column, tick search rows, x extent (px of the 300 dpi crop render),
# printed tick labels top to bottom
SUBPLOTS = {
    "B_young": dict(axis=169, rows=(95, 415), xs=(155, 560), ticks=[100, 80, 60, 40, 20, 0]),
    "C_young": dict(axis=591, rows=(100, 412), xs=(578, 1000), ticks=[15000, 10000, 5000, 0]),
    "C_aged": dict(axis=591, rows=(595, 905), xs=(578, 1000), ticks=[15000, 10000, 5000, 0]),
    "D_aged": dict(axis=1036, rows=(590, 899), xs=(1023, 1420),
                   ticks=[50000, 40000, 30000, 20000, 10000, 0]),
    "E_aged": dict(axis=1449, rows=(582, 905), xs=(1436, 1890), ticks=[100, 80, 60, 40, 20, 0]),
}
# figure label -> (subplot, column); one label per (item, group) of the record's pairwise items
LINKS = {
    "F5B_Y_adult_young/Y_young": ("B_young", "young"), "F5B_Y_adult_young/Y_adult": ("B_young", "adult"),
    "F5B_Y_aged_adult/Y_aged": ("B_young", "aged"), "F5B_Y_aged_adult/Y_adult": ("B_young", "adult"),
    "F5C_Y_aged_adult/Y_aged": ("C_young", "aged"), "F5C_Y_aged_adult/Y_adult": ("C_young", "adult"),
    "F5C_A_aged_young/A_aged": ("C_aged", "aged"), "F5C_A_aged_young/A_young": ("C_aged", "young"),
    "F5C_A_aged_adult/A_aged": ("C_aged", "aged"), "F5C_A_aged_adult/A_adult": ("C_aged", "adult"),
    "F5D_A_young_FN/A_young": ("D_aged", "young"), "F5D_A_young_FN/A_FN": ("D_aged", "FN"),
    "F5D_A_aged_adult/A_aged": ("D_aged", "aged"), "F5D_A_aged_adult/A_adult": ("D_aged", "adult"),
    "F5E_A_young_FN/A_young": ("E_aged", "young"), "F5E_A_young_FN/A_FN": ("E_aged", "FN"),
    "F5E_A_aged_young/A_aged": ("E_aged", "aged"), "F5E_A_aged_young/A_young": ("E_aged", "young"),
}


def _runs(v):
    out, i = [], 0
    while i < len(v):
        if v[i]:
            j = i
            while j < len(v) and v[j]:
                j += 1
            out.append((i, j - 1))
            i = j
        else:
            i += 1
    return out


def _subplot(m, op, sp, unc):
    r0, r1 = sp["rows"]
    x0, x1 = sp["xs"]
    cols = range(sp["axis"] - 4, sp["axis"] + 5)
    ax = max(cols, key=lambda c: int(m[r0:r1, c].sum()))
    while m[r0:r1, ax - 1].sum() > 0.8 * m[r0:r1, ax].sum():
        ax -= 1  # left edge of the axis line
    stubs = [((a + b) / 2) + r0 for a, b in _runs(m[r0:r1, ax - 5])]
    if len(stubs) != len(sp["ticks"]):
        raise ValueError(f"found {len(stubs)} y tick stubs, expected {len(sp['ticks'])}")
    cal = calibrate(list(zip(stubs, sp["ticks"])))
    xaxis = int(round(stubs[-1]))
    # x tick stubs reach several px below the axis; take the first row 5–9 px below it that crosses exactly four
    cats = []
    for dy in range(5, 10):
        cats = [((a + b) / 2) + ax + 3 for a, b in _runs(m[xaxis + dy, ax + 3:x1])]
        if len(cats) == 4:
            break
    if len(cats) != 4:
        raise ValueError(f"found {len(cats)} x tick stubs, expected 4")
    spacing = float(np.mean(np.diff(cats)))
    top = int(stubs[0]) - 12
    bl = blobs(op[top:xaxis + 8, ax + 4:x1], min_area=20)
    single = float(np.median([b["area"] for b in bl]))
    discs = {c: [] for c in COLUMNS}
    for b in bl:
        if b["area"] < 0.6 * single:
            continue  # asterisk centres and fragments
        bx, by = b["x"] + ax + 4, b["y"] + top
        k = int(np.argmin([abs(bx - c) for c in cats]))
        if abs(bx - cats[k]) <= 0.45 * spacing:
            discs[COLUMNS[k]].append((bx, by, b["area"] <= 1.35 * single))
    disc = cv2.dilate(op, np.ones((5, 5), np.uint8)) > 0
    lines = (m > 0) & ~disc
    out = {}
    half = int(0.5 * spacing)
    for c, cx in zip(COLUMNS, cats):
        cx = int(round(cx))
        found = []
        for y in range(top, xaxis - 3):
            row = lines[y, cx - half:cx + half + 1]
            nz = np.nonzero(row)[0]
            if len(nz) == 0:
                continue
            lo_, hi_ = nz.min() - half, nz.max() - half
            if lo_ <= -half + 1 or hi_ >= half - 1 or lo_ > 0 or hi_ < 0:
                continue  # brackets run to the window edge; bar lines straddle the centre
            if not (row | disc[y, cx - half:cx + half + 1])[nz.min():nz.max() + 1].all():
                continue
            found.append((y, hi_ - lo_ + 1, lo_, hi_))
        groups = []
        for f in found:
            if groups and f[0] - groups[-1][-1][0] <= 1:
                groups[-1].append(f)
            else:
                groups.append([f])
        means, caps = [], []
        for g in groups:
            yc = (g[0][0] + g[-1][0]) / 2
            span = max(f[1] for f in g)
            sym = abs(min(f[2] for f in g) + max(f[3] for f in g)) <= 6
            if span >= 34:
                means.append(yc)
            elif 12 <= span <= 32 and sym:
                caps.append(yc)
        bar = {}
        if len(means) == 1:
            mv = cal.value(means[0])
            mlo, mhi = cal.interval(means[0], unc)
            bar["mean"] = [mv, mlo - cal.residual, mhi + cal.residual]
            above = [y for y in caps if y < means[0]]
            if above:
                yc = max(above)
                ev = cal.value(yc)
                elo, ehi = cal.interval(yc, unc)
                bar["error"] = [ev, elo - cal.residual, ehi + cal.residual]
        ds = discs[c]
        diam = 2 * np.sqrt(single / np.pi)
        apart = all(np.hypot(a[0] - b[0], a[1] - b[1]) >= 1.1 * diam for i, a in enumerate(ds) for b in ds[i + 1:])
        countable = bool(ds) and apart and all(d[2] for d in ds)
        pts = []
        if countable:
            for bx, by, _ in sorted(ds, key=lambda d: d[1]):
                v = cal.value(by)
                lo, hi = cal.interval(by, unc)
                pts.append({"value": v, "lo": min(lo, v) - cal.residual, "hi": max(hi, v) + cal.residual,
                            "at": [bx, by]})
        out[c] = {"points": pts, "countable": countable, "bar": bar, "_discs": ds, "_single": single}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128).astype(np.uint8)
    op = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    unc = RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72)
    res = {key: _subplot(m, op, sp, unc) for key, sp in SUBPLOTS.items()}
    groups = {}
    for label, (panel, col) in LINKS.items():
        g = res[panel][col]
        if not g["points"] and not g["bar"]:
            continue
        pts = [dict(p, at=list(fig.to_page(p["at"][0], p["at"][1], scale))) for p in g["points"]]
        groups[label] = {"points": pts, "countable": g["countable"], "bar": g["bar"]}
    return {"groups": groups}
