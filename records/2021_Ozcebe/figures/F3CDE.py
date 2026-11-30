"""Fig. 3C–E (main.pdf p. 6): Ki67+ cell %, lipofuscin area (%), sarcomere length (μm); young iCM (top row) and
aged iCM (bottom row) on fibronectin, young, adult and aged ECM. Mean ± SD with individual points.

The figure is one embedded raster image (no text layer, no vector objects), rendered here at 300 dpi.
- y axis: the axis line is the darkest long column near the guess; tick stubs are the dark runs just left of it;
  their values are the printed tick labels (top to bottom), read off the figure and listed below.
- categories: tick stubs just below the x axis, left to right: Fibronectin, Young ECM, Adult ECM, Aged ECM.
- markers: filled black discs, isolated from lines and text by a morphological opening with a disc smaller than a
  marker (lines, brackets, text strokes and asterisks are thinner). A group is countable only if every disc in its
  column stands alone (component area at most 1.35 × the subplot's single-disc area); otherwise only its bar is
  returned, with countable false.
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
# (row, panel): approximate y-axis column, x-axis row, tick search rows, x extent (px of the 300 dpi crop render),
# printed tick labels top to bottom
SUBPLOTS = {
    ("Y", "C"): dict(axis=131, xaxis=438, rows=(100, 446), xs=(117, 462), ticks=[25, 20, 15, 10, 5, 0]),
    ("Y", "D"): dict(axis=553, xaxis=438, rows=(100, 446), xs=(539, 884), ticks=[12, 9, 6, 3, 0]),
    ("Y", "E"): dict(axis=989, xaxis=438, rows=(100, 446), xs=(975, 1320), ticks=[3.5, 3.0, 2.5, 2.0, 1.5, 1.0]),
    ("A", "C"): dict(axis=131, xaxis=998, rows=(655, 1006), xs=(117, 462), ticks=[25, 20, 15, 10, 5, 0]),
    ("A", "D"): dict(axis=553, xaxis=998, rows=(655, 1006), xs=(539, 884), ticks=[12, 9, 6, 3, 0]),
    ("A", "E"): dict(axis=989, xaxis=998, rows=(655, 1006), xs=(975, 1320), ticks=[3.5, 3.0, 2.5, 2.0, 1.5, 1.0]),
}
# figure label -> (row, panel, column); one label per (item, group) of the record's pairwise items
LINKS = {
    "F3C_Y_aged_young/Y_aged": ("Y", "C", "aged"), "F3C_Y_aged_young/Y_young": ("Y", "C", "young"),
    "F3C_A_aged_young/A_aged": ("A", "C", "aged"), "F3C_A_aged_young/A_young": ("A", "C", "young"),
    "F3C_A_adult_young/A_adult": ("A", "C", "adult"), "F3C_A_adult_young/A_young": ("A", "C", "young"),
    "F3D_Y_aged_young/Y_aged": ("Y", "D", "aged"), "F3D_Y_aged_young/Y_young": ("Y", "D", "young"),
    "F3D_Y_aged_adult/Y_aged": ("Y", "D", "aged"), "F3D_Y_aged_adult/Y_adult": ("Y", "D", "adult"),
    "F3D_A_aged_young/A_aged": ("A", "D", "aged"), "F3D_A_aged_young/A_young": ("A", "D", "young"),
    "F3D_A_aged_adult/A_aged": ("A", "D", "aged"), "F3D_A_aged_adult/A_adult": ("A", "D", "adult"),
    "F3E_Y_aged_young/Y_aged": ("Y", "E", "aged"), "F3E_Y_aged_young/Y_young": ("Y", "E", "young"),
    "F3E_Y_aged_adult/Y_aged": ("Y", "E", "aged"), "F3E_Y_aged_adult/Y_adult": ("Y", "E", "adult"),
    "F3E_A_aged_young/A_aged": ("A", "E", "aged"), "F3E_A_aged_young/A_young": ("A", "E", "young"),
    "F3E_A_aged_adult/A_aged": ("A", "E", "aged"), "F3E_A_aged_adult/A_adult": ("A", "E", "adult"),
    "F3E_A_adult_young/A_adult": ("A", "E", "adult"), "F3E_A_adult_young/A_young": ("A", "E", "young"),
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
    # y axis line: the column with the most dark pixels near the guess
    cols = range(sp["axis"] - 4, sp["axis"] + 5)
    ax = max(cols, key=lambda c: int(m[r0:r1, c].sum()))
    while m[r0:r1, ax - 1].sum() > 0.8 * m[r0:r1, ax].sum():
        ax -= 1  # left edge of the axis line
    stubs = [((a + b) / 2) + r0 for a, b in _runs(m[r0:r1, ax - 5])]
    if len(stubs) != len(sp["ticks"]):
        raise ValueError(f"found {len(stubs)} y tick stubs, expected {len(sp['ticks'])}")
    cal = calibrate(list(zip(stubs, sp["ticks"])))
    xaxis = int(round(stubs[-1]))
    # category centres: tick stubs below the x axis
    cats = [((a + b) / 2) + x0 for a, b in _runs(m[xaxis + 10, x0:x1])]
    if len(cats) != 4:
        raise ValueError(f"found {len(cats)} x tick stubs, expected 4")
    spacing = float(np.mean(np.diff(cats)))
    # discs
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
    # bar lines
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
            elif 20 <= span <= 32 and sym:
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
        countable = bool(ds) and all(d[2] for d in ds)
        pts = []
        if countable:
            for bx, by, _ in sorted(ds, key=lambda d: d[1]):
                v = cal.value(by)
                lo, hi = cal.interval(by, unc)
                pts.append({"value": v, "lo": min(lo, v) - cal.residual, "hi": max(hi, v) + cal.residual,
                            "at": [bx, by]})
        out[c] = {"points": pts, "countable": countable, "bar": bar}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128).astype(np.uint8)
    op = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    unc = RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72)
    res = {key: _subplot(m, op, sp, unc) for key, sp in SUBPLOTS.items()}
    groups = {}
    for label, (row, panel, col) in LINKS.items():
        g = res[(row, panel)][col]
        if not g["points"] and not g["bar"]:
            continue
        pts = [dict(p, at=list(fig.to_page(p["at"][0], p["at"][1], scale))) for p in g["points"]]
        groups[label] = {"points": pts, "countable": g["countable"], "bar": g["bar"]}
    return {"groups": groups}
