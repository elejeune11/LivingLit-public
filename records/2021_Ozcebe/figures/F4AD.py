"""Fig. 4B–C (main.pdf p. 7): beating frequency (Hz, panel B) and maximum displacement (μm, panel C) of young iCM
(left column) and aged iCM (right column) on fibronectin, young, adult and aged ECM. Mean ± SD with individual points.

Fig. 4 is one embedded raster image (no text layer, no vector objects), native at 300 dpi; rendered here at 300 dpi.
Only the subplots holding the listed item groups are read: B young, B aged, C aged. Fig. 4A is a set of heat maps
without a colour bar per sample point, and Fig. 4D's items (omnibus) need no figure values; neither is read.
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
# (cells, panel): approximate y-axis column, tick search rows, x extent (px of the 300 dpi crop render),
# printed tick labels top to bottom
SUBPLOTS = {
    ("Y", "B"): dict(axis=179, rows=(60, 318), xs=(165, 480), ticks=[1.2, 0.9, 0.6, 0.3, 0.0]),
    ("A", "B"): dict(axis=505, rows=(60, 318), xs=(491, 750), ticks=[1.2, 0.9, 0.6, 0.3, 0.0]),
    ("A", "C"): dict(axis=505, rows=(430, 722), xs=(491, 750), ticks=[80, 60, 40, 20, 0]),
}
# figure label -> (cells, panel, column); one label per (item, group) of the record's pairwise items
LINKS = {
    "F4B_Y_aged_adult/Y_aged": ("Y", "B", "aged"), "F4B_Y_aged_adult/Y_adult": ("Y", "B", "adult"),
    "F4B_Y_aged_young/Y_aged": ("Y", "B", "aged"), "F4B_Y_aged_young/Y_young": ("Y", "B", "young"),
    "F4B_A_aged_adult/A_aged": ("A", "B", "aged"), "F4B_A_aged_adult/A_adult": ("A", "B", "adult"),
    "F4C_A_aged_young/A_aged": ("A", "C", "aged"), "F4C_A_aged_young/A_young": ("A", "C", "young"),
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
    # x tick stubs reach ~7 px below the axis; discs plotted at 0 reach ~5 px below it, so take the first row
    # 5–8 px below that crosses exactly four stubs
    cats = []
    for dy in range(5, 9):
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
            elif 12 <= span <= 32 and sym:  # caps here are ~16 px wide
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
        out[c] = {"points": pts, "countable": countable, "bar": bar}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 128).astype(np.uint8)
    op = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    unc = RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72)
    res = {key: _subplot(m, op, sp, unc) for key, sp in SUBPLOTS.items()}
    groups = {}
    for label, (cells, panel, col) in LINKS.items():
        g = res[(cells, panel)][col]
        if not g["points"] and not g["bar"]:
            continue
        pts = [dict(p, at=list(fig.to_page(p["at"][0], p["at"][1], scale))) for p in g["points"]]
        groups[label] = {"points": pts, "countable": g["countable"], "bar": g["bar"]}
    return {"groups": groups}
