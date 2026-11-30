"""Supplementary Fig. 4i of 2021_Miki: contractile properties of hiPSC (1390C1)-CMs treated with DMSO (n=8), T112 (n=8),
T623 (n=8) or Combo (n=10). Three stacked bar plots sharing one x order (DMSO, T112, T623, Combo, printed under the
bars): contraction velocity (μm/sec, y 0-35), relaxation velocity (μm/sec, y 0-30) and conduction velocity (max)
(m/sec, y 0.0-1.4; n = 3 independent experiments). Bars (mean ± SEM, blue, red, purple, green) each with small open
rings, one per sample.

The supplementary page is one embedded raster image (about 224 dpi), so the panel is read from a 300-dpi render.
The bars are saturated colours, so "dark" here means near-black (every channel below 120), not the mean-based dark
mask (which would take the blue, red and green fills for ink).

- Axes: the three y axes are the long near-black vertical runs in the left third of the crop, top to bottom. Each
  axis's tick marks are short black stubs just right of the axis line (inward ticks), valued from the printed labels
  top to bottom, and the x axis line gives the bottom value (0); the calibration is a least-squares line through the tick and axis-line middles and its largest residual is added
  to every interval. The tick labels (text lines further left) are checked to sit level with the ticks.
- Bars: found from their fill colours just above the x axis, in the printed order. Bar mean: the bar's top outline is
  the run of near-black rows (spanning at least 90 % of the bar's width) directly above the topmost row where the fill
  still covers 30 % of the width; the mean is read at the outline's centre (its lowest row minus half the x-axis line
  thickness, so a cap fused onto the outline does not shift it). Error (upper end): walking up the error-bar line at
  the bar's centre column from the outline, the topmost row whose black run through the line spans at least 40 % of
  the bar width (the cap), read at its top row plus half the line thickness; a cap fused with the outline gives the mean.
- Points: open rings. A ring stands alone only if it is its own connected component of the near-black mask with a
  ring's shape (both sides 4-11 px, near square, with an enclosed hole). A group's points are returned only if
  exactly its printed n stand-alone rings lie over its bar's columns (02-audit, Reading figures); otherwise it is not
  countable and only its bar is returned. The counts found when the script was written are pinned in EXPECTED and the
  script fails if they change. When written no group passes (stand-alone rings / n: contraction 7/8, 1/8, 5/8,
  4/10; relaxation 1/8, 2/8, 3/8, 1/10; conduction 0/3, 2/3, 0/3, 1/3: the others are threaded by the error-bar
  line, sit on a cap or the bar outline, or touch one another), so every group is not countable and returns its bar
  only (mean and upper error-bar end), no points.
Each group is returned once per item it is in (DMSO three times per sub-panel).
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 300
ORDER = ["dmso", "t112", "t623", "combo"]
LABEL = {"dmso": "DMSO", "t112": "T112", "t623": "T623", "combo": "Combo"}
COLOURS = {"dmso": (0, 50, 255), "t112": (255, 38, 0), "t623": (146, 32, 145), "combo": (0, 247, 0)}
PANELS = [  # top to bottom: item prefix, tick values top to bottom, n per group
    ("contr", [35, 30, 25, 20, 15, 10, 5, 0], {"dmso": 8, "t112": 8, "t623": 8, "combo": 10}),
    ("relax", [30, 20, 10, 0], {"dmso": 8, "t112": 8, "t623": 8, "combo": 10}),
    ("cond", [1.4, 1.2, 1.0, 0.8, 0.6, 0.4, 0.2, 0.0], {"dmso": 3, "t112": 3, "t623": 3, "combo": 3}),
]
# stand-alone rings found over each bar when written; the script fails if this evidence changes
EXPECTED = {
    "contr": {"dmso": 7, "t112": 1, "t623": 5, "combo": 4},
    "relax": {"dmso": 1, "t112": 2, "t623": 3, "combo": 1},
    "cond": {"dmso": 0, "t112": 2, "t623": 0, "combo": 1},
}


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


def _has_hole(local):
    """True if some clear pixel of the box is enclosed by black ones (not 4-connected to the box's border)."""
    import cv2
    clear = np.pad(~local, 1, constant_values=True).astype(np.uint8)
    mask = np.zeros((clear.shape[0] + 2, clear.shape[1] + 2), np.uint8)
    cv2.floodFill(clear, mask, (0, 0), 2, flags=4)
    return bool((clear == 1).any())


def _rings(black):
    out = []
    for bl in blobs(black, 6, 150):
        x0, y0, w, h = bl["box"]
        if not (4 <= w <= 11 and 4 <= h <= 11 and abs(w - h) <= 2):
            continue
        if not _has_hole(black[y0: y0 + h, x0: x0 + w]):
            continue
        out.append((x0 + (w - 1) / 2, y0 + (h - 1) / 2))
    return out


def _axes(black):
    h, w = black.shape
    found = []
    for c in range(w // 3):
        for a, b in _runs(black[:, c]):
            if b - a >= 150:
                found.append((c, a, b))
    groups = []  # one y axis per distinct row span; keep the leftmost column of each
    for c, a, b in sorted(found):
        if not any(abs(a - g[1]) <= 3 and abs(b - g[2]) <= 3 for g in groups):
            groups.append((c, a, b))
    groups.sort(key=lambda g: g[1])
    if len(groups) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, got {groups}")
    return groups


def _sub_panel(img, black, col, top, bottom, ticks_values, n_per):
    h, w = black.shape
    a0 = col
    a1 = col
    while black[(top + bottom) // 2, a1 + 1]:
        a1 += 1
    # x axis: rows near the axis foot with a long black run right of the axis
    base = [r for r in range(bottom - 8, min(h, bottom + 3)) if black[r, a1 + 1:a1 + 80].mean() > 0.95]
    if not base:
        raise ValueError("x axis not found")
    b0, b1 = min(base), max(base)
    thick = b1 - b0 + 1
    # inward ticks: black stubs just right of the axis line, above the x axis (which gives 0)
    stub = black[:, a1 + 1] & black[:, a1 + 2]
    stub[:top - 2] = False
    stub[b0 - 2:] = False
    ticks = [(r0 + r1) / 2 for r0, r1 in _runs(stub)]
    if len(ticks) != len(ticks_values) - 1:
        raise ValueError(f"expected {len(ticks_values) - 1} ticks above 0, got {ticks}")
    marks = list(zip(ticks, ticks_values[:-1])) + [((b0 + b1) / 2, ticks_values[-1])]
    cal = calibrate(marks)
    misfit = max(abs((v - cal.intercept) / cal.slope - p) for p, v in marks)
    if misfit > 2.0:
        raise ValueError(f"ticks are not evenly spaced: misfit {misfit:.2f} px")
    ink = img.max(2) < 200  # looser than `black`: thin glyph strokes of the labels are grey after resampling
    band = ink[:, max(0, a0 - 30):a0 - 3].any(1)
    lines = [(r0 + r1) / 2 for r0, r1 in _runs(band) if r1 - r0 >= 5]
    for p, v in marks:
        if not any(abs(c - p) <= 6 for c in lines):
            raise ValueError(f"no tick label level with tick {v} at row {p}")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit
    # bars from their fill colours just above the x axis
    bars = []
    for key, rgb in COLOURS.items():
        m = colour_mask(img, rgb, 45)[b0 - 8:b0 - 2].sum(0) >= 4
        bars += [(c0, c1, key) for c0, c1 in _runs(m) if c1 - c0 > 15]
    bars.sort()
    if [k for _, _, k in bars] != ORDER:
        raise ValueError(f"bars not in the printed order: {bars}")
    rings = [(x, y) for x, y in _rings(black) if top - 40 <= y < b0]
    out = {}
    for c0, c1, key in bars:
        width = c1 - c0 + 1
        full = black[:, c0:c1 + 1].mean(1) >= 0.9
        fill = colour_mask(img, COLOURS[key], 45)[:, c0:c1 + 1].mean(1)
        up = [r for r in range(b0 - 4, top - 40, -1) if full[r]]
        if not up:
            raise ValueError(f"{key}: bar outline not found")
        o_low = up[0]
        if fill[o_low + 1:o_low + 4].max() < 0.2:
            raise ValueError(f"{key}: no bar fill under the outline at row {o_low}")
        o_top = o_low
        while full[o_top - 1]:
            o_top -= 1
        # the outline's centre; when a cap is fused onto it (run thicker than the axis line + 1), from its lowest row
        mean_pos = (o_top + o_low) / 2 if o_low - o_top + 1 <= thick + 1 else o_low - (thick - 1) / 2
        cc = int(round((c0 + c1) / 2))
        wide = []
        r = o_low
        while r > top - 40 and black[r, cc - 1:cc + 2].any():
            x = cc if black[r, cc] else (cc - 1 if black[r, cc - 1] else cc + 1)
            lft = x
            while lft > 0 and black[r, lft - 1]:
                lft -= 1
            rgt = x
            while rgt < w - 1 and black[r, rgt + 1]:
                rgt += 1
            if rgt - lft + 1 >= 0.4 * width:
                wide.append(r)
            r -= 1
        err_pos = min(min(wide) + (thick - 1) / 2, mean_pos)
        mine = sorted((p for p in rings if c0 - 4 <= p[0] <= c1 + 4), key=lambda p: (p[0], p[1]))
        out[key] = {
            "mean": [cal.value(mean_pos), *cal.interval(mean_pos, unc)],
            "error": [cal.value(err_pos), *cal.interval(err_pos, unc)],
            "rings": mine, "n": n_per[key], "cal": cal, "unc": unc,
        }
    return out


def read(fig):
    img, scale = fig.render(DPI)
    black = img.max(2) < 120
    groups = {}
    for (prefix, ticks, n_per), (col, top, bottom) in zip(PANELS, _axes(black)):
        bars = _sub_panel(img, black, col, top, bottom, ticks, n_per)
        found = {k: len(b["rings"]) for k, b in bars.items()}
        if found != EXPECTED[prefix]:
            raise ValueError(f"{prefix}: stand-alone rings changed: {found} (pinned {EXPECTED[prefix]})")
        for treated in ORDER[1:]:
            item = f"{prefix}_{treated}"
            for g in (treated, "dmso"):
                b = bars[g]
                countable = len(b["rings"]) == b["n"]
                pts = [point(b["cal"], y, b["unc"], fig.to_page(x, y, scale)) for x, y in b["rings"]] if countable else []
                groups[f"{item}: {LABEL[g]}"] = {
                    "points": pts, "countable": countable,
                    "bar": {"mean": [float(v) for v in b["mean"]], "error": [float(v) for v in b["error"]]},
                }
    return {"groups": groups}
