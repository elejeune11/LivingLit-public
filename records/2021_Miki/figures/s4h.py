"""Supplementary Fig. 4h of 2021_Miki: Ki-67+ cells (%) (left sub-panel, y axis 0-35) and binuclei (%)
(Ki-67- cells/Hoechst+) (right sub-panel, y axis 0-15) in hiPSC (#8-5-3)-CMs treated with DMSO (n=4), T112 (n=4) or
T623 40 nM, 100 nM, 1 µM (n=3). Grey bars (mean) with an error bar (SEM per the figure convention) and open circles,
one per independent experiment; bars left to right are DMSO, T112, T623 40 nM, 100 nM, 1 µM (x labels printed under
them; the order is fixed by the printed figure, the script checks that there are five bars).

The supplementary page is one embedded raster image (~224 dpi), so the panel is read from a 300-dpi render.

Every group has open circles that touch the error-bar line or caps, the bar top or one another (e.g. the two upper
DMSO circles in the Ki-67 plot hang from the cap, a T112 circle is fused with the error line, the three 1 µM circles
sit on the bar top). No group's markers all stand alone, so no group is countable and only the bars are read:
`countable: False`, no points.

Calibration: each sub-panel's y axis is the column with the longest vertical dark run; its inward tick marks (short
dark stubs right of the axis line) give the printed values top to bottom (35..5 and 15..5) and the x axis line gives 0.
The tick labels left of the axis are checked to sit level with the ticks (one text line per tick, including 0). The
fit's largest misfit (px) is added to the 0.6 px raster interval.

Bar mean: the topmost row run where the bar's top outline spans the bar's full width, read at the outline's centre
(top row + half the axis-line thickness, so circles fused under the outline do not shift it). Error (upper end): walking
up the error line from the bar top, the topmost row run whose dark run through the line is at least 40% of the bar
width (the cap), read at its centre the same way; when the cap is fused with the bar top, the error equals the mean.
DMSO is returned once per item (four items per sub-panel).
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask

DPI = 300
SPLIT_PT = 235.0  # page x between the two sub-panels
PANELS = {
    "ki67": [35, 30, 25, 20, 15, 10, 5],
    "binuc": [15, 10, 5],
}
BARS = ["dmso", "t112", "t623_40", "t623_100", "t623_1um"]
LABEL = {"dmso": "DMSO", "t112": "T112", "t623_40": "T623 40 nM", "t623_100": "T623 100 nM", "t623_1um": "T623 1 µM"}


def _runs(flags):
    out, start = [], None
    for i, v in enumerate(flags):
        if v and start is None:
            start = i
        if not v and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(flags) - 1))
    return out


def _longest_run(col):
    return max((b - a + 1 for a, b in _runs(col)), default=0)


def _grey(img):
    v = img.astype(int)
    return (v.min(2) >= 185) & (v.max(2) <= 232) & (v.max(2) - v.min(2) <= 12)


def _sub_panel(dark, grey, ticks_values):
    h, w = dark.shape
    longest = np.array([_longest_run(dark[:, c]) for c in range(w)])
    axis_cols = np.where(longest >= 0.9 * longest.max())[0]
    axis_cols = axis_cols[(axis_cols >= axis_cols.min()) & (axis_cols <= axis_cols.min() + 6)]
    a0, a1 = int(axis_cols.min()), int(axis_cols.max())
    runs = [r for r in _runs(dark[:, a0:a1 + 1].any(1)) if r[1] - r[0] + 1 >= 0.9 * longest.max()]
    top, bottom = runs[0]
    # x axis: rows at the axis foot with a long dark run to the right of the axis
    base_rows = [r for r in range(bottom - 8, min(h, bottom + 3)) if dark[r, a1 + 1:a1 + 60].mean() > 0.95]
    if not base_rows:
        raise ValueError("x axis not found")
    b0, b1 = min(base_rows), max(base_rows)
    thick = b1 - b0 + 1
    # inward ticks: dark stubs just right of the axis line, above the x axis
    stub = dark[:, a1 + 1:a1 + 3].all(1)
    stub[b0 - 2:] = False
    ticks = [(r0 + r1) / 2 for r0, r1 in _runs(stub) if r0 >= top - 2]
    if len(ticks) != len(ticks_values):
        raise ValueError(f"expected {len(ticks_values)} ticks, got {len(ticks)}: {ticks}")
    zero = (b0 + b1) / 2
    marks = list(zip(ticks, ticks_values)) + [(zero, 0)]
    cal = calibrate(marks)
    misfit = max(abs((v - cal.intercept) / cal.slope - p) for p, v in marks)
    if misfit > 2.0:
        raise ValueError(f"ticks are not evenly spaced: misfit {misfit:.2f} px")
    # tick labels: one text line level with each tick and with 0
    band = dark[:, max(0, a0 - 15):a0 - 3].any(1)
    lines = [(r0 + r1) / 2 for r0, r1 in _runs(band) if r1 - r0 >= 5]
    for p, v in marks:
        if not any(abs(c - p) <= 6 for c in lines):
            raise ValueError(f"no tick label level with tick {v} at row {p}")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit
    # bars: grey interior columns whose grey run reaches the x axis
    cols = []
    for c in range(a1 + 5, w):
        r, n = b0 - 3, 0  # skip the antialiased edge of the x axis line
        while r > top and grey[r, c]:
            n += 1
            r -= 1
        cols.append(n >= 3)
    # (the lower error line never reaches the x axis, so a bar interior is one unbroken run of columns; single
    # grey columns are antialiasing just outside a bar outline and are dropped)
    bars = [(c0 + a1 + 5, c1 + a1 + 5) for c0, c1 in _runs(cols) if c1 - c0 >= 15]
    if len(bars) != len(BARS):
        raise ValueError(f"expected {len(BARS)} bars, got {bars}")
    out = {}
    for key, (c0, c1) in zip(BARS, bars):
        full = [r for r in range(top, b0 - 1) if dark[r, c0:c1 + 1].mean() >= 0.95]
        if not full:
            raise ValueError(f"{key}: bar top not found")
        t0 = min(full)
        mean_pos = t0 + (thick - 1) / 2
        cc = int(round((c0 + c1) / 2))
        cap = []
        r = t0 - 1
        while r > top - 3 and dark[r, cc - 1:cc + 2].any():
            x = cc if dark[r, cc] else (cc - 1 if dark[r, cc - 1] else cc + 1)
            lft = x
            while lft > 0 and dark[r, lft - 1]:
                lft -= 1
            rgt = x
            while rgt < w - 1 and dark[r, rgt + 1]:
                rgt += 1
            cap.append((r, rgt - lft + 1 >= 0.4 * (c1 - c0 + 1)))
            r -= 1
        wide = [r for r, ok in cap if ok]
        if wide:
            top_wide = min(wide)
            err_pos = top_wide + (thick - 1) / 2
        else:
            err_pos = mean_pos
        out[key] = {
            "mean": [cal.value(mean_pos), *cal.interval(mean_pos, unc)],
            "error": [cal.value(err_pos), *cal.interval(err_pos, unc)],
        }
    return out


def read(fig):
    img, scale = fig.render(DPI)
    dark = dark_mask(img, 100)
    grey = _grey(img)
    split = int(round((SPLIT_PT - fig.crop[0]) * scale))
    groups = {}
    for name, ticks, sl in (("ki67", PANELS["ki67"], slice(0, split)), ("binuc", PANELS["binuc"], slice(split, None))):
        bars = _sub_panel(dark[:, sl], grey[:, sl], ticks)
        for treated in BARS[1:]:
            item = f"{name}_{treated}"
            for g in (treated, "dmso"):
                b = bars[g]
                groups[f"{item}: {LABEL[g]}"] = {
                    "points": [], "countable": False,
                    "bar": {"mean": [float(v) for v in b["mean"]], "error": [float(v) for v in b["error"]]},
                }
    return {"groups": groups}
