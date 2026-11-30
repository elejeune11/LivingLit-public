"""Supplementary Fig. 4b (right) of 2021_Miki: basal respiration, maximal respiration and ATP production (OCR,
pmol/min/10ug protein as printed on the axis) of hiPSC (409B2)-CMs treated with DMSO, T623, T112 or Combo. Three
sections of four bars (mean ± SEM, n = 5 biologically independent samples per group), each bar with one open ring per
sample; bars are blue (DMSO), purple (T623), red (T112) and green (Combo), in that order in every section. One y axis
(0 to 600 in steps of 100) serves all three sections. The left half of panel b (OCR time course, S4b_ocr) plots one mean
± SEM per time point and group, no samples, and is not read.

The supplementary page is one embedded raster image (about 224 dpi), so the panel is read from a 300-dpi render.
- Axis: the y axis is the longest dark column; its seven tick marks (short dark runs just right of it) are 600 ... 0 top
  to bottom (the printed labels); the calibration is a least-squares line through the tick-mark middles, and its largest
  residual is added to every interval as the calibration misfit.
- Bars: found from their fill colours just above the x axis (12 expected, left to right); they only place the rings.
  Bar means and error bars are not read: no check uses a mean read from a bar, and in the basal and ATP sections the
  SEM is about 1-2 px, so bar top, both caps and the ring cluster merge into one dark band.
- Points: open dark rings, about 8 px across at 300 dpi. A ring stands alone only if it is its own connected component
  of the dark mask with a ring's shape (both sides 6-11 px, near square, with an enclosed hole, which
  the asterisks of the significance labels lack). Rings that touch the bar
  outline, the error bar, a cap or another ring merge into larger components and are not counted. A group's points are
  returned only if exactly n = 5 stand-alone rings lie over its bar (02-audit, Reading figures); otherwise it is not
  countable and gives no readings. When written, no bar passes (stand-alone rings per bar, DMSO/T623/T112/Combo:
  basal 0/0/0/0, maximal 2/2/1/4, ATP 0/0/1/0): basal and ATP rings sit in a tight cluster on the bar top and caps;
  in maximal respiration rings touch the bar top or the error bar, and two T112 rings touch each other above the cap.
  The counts are pinned in EXPECTED and the script fails if they change.
Each item of the unit compares one treatment bar with the DMSO bar of the same section, so a DMSO bar is returned once
per item it is in.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, colour_mask, point

DPI = 300
N = 5
TICK_VALUES = [600, 500, 400, 300, 200, 100, 0]
COLOURS = {"DMSO": (4, 50, 255), "T623": (146, 32, 145), "T112": (255, 38, 0), "Combo": (0, 247, 0)}
ORDER = ["DMSO", "T623", "T112", "Combo"]
SECTIONS = ["basal", "max", "atp"]
# stand-alone rings found over each bar when written; the script fails if this evidence changes
EXPECTED = {
    "basal": {"DMSO": 0, "T623": 0, "T112": 0, "Combo": 0},
    "max": {"DMSO": 2, "T623": 2, "T112": 1, "Combo": 4},
    "atp": {"DMSO": 0, "T623": 0, "T112": 1, "Combo": 0},
}


def _runs(idx):
    idx = np.asarray(idx)
    if len(idx) == 0:
        return []
    cut = np.where(np.diff(idx) > 1)[0] + 1
    return [(int(r[0]), int(r[-1])) for r in np.split(idx, cut)]


def _axes(dark):
    """The y axis column, the x axis line's rows and the middles of the tick marks left of the y axis."""
    h, w = dark.shape
    col = int(np.argmax(dark[:, : w // 3].sum(0)))
    axis_rows = [r for r in range(h) if dark[r].sum() > 0.6 * w]
    if not axis_rows:
        raise ValueError("x axis line not found")
    ticks = [r for r in _runs(np.where(dark[:, col + 3] & dark[:, col + 5])[0]) if r[1] - r[0] <= 4]
    return col, axis_rows, [(a + b) / 2 for a, b in ticks]


def _bars(img, axis_top):
    band = slice(axis_top - 10, axis_top - 3)
    out = []
    for label, colour in COLOURS.items():
        m = colour_mask(img, colour, 40)[band].sum(0) >= 5
        out += [(a, b, label) for a, b in _runs(np.where(m)[0]) if b - a > 12]
    out.sort()
    if [lab for _, _, lab in out] != ORDER * len(SECTIONS):
        raise ValueError(f"bars found {out}, expected {ORDER} x {len(SECTIONS)}")
    return out


def _has_hole(local):
    """True if some clear pixel of the box is enclosed by dark ones (not 4-connected to the box's border)."""
    import cv2
    clear = np.pad(~local, 1, constant_values=True).astype(np.uint8)
    mask = np.zeros((clear.shape[0] + 2, clear.shape[1] + 2), np.uint8)
    cv2.floodFill(clear, mask, (0, 0), 2, flags=4)
    return bool((clear == 1).any())


def _rings(dark):
    """Connected dark components shaped like one ring: both sides 6-11 px, near square, with an enclosed hole
    (asterisks of the significance labels have the size but no hole)."""
    out = []
    for bl in blobs(dark, 8, 200):
        x0, y0, w, h = bl["box"]
        if not (6 <= w <= 11 and 6 <= h <= 11 and abs(w - h) <= 2):
            continue
        if not _has_hole(dark[y0: y0 + h, x0: x0 + w]):
            continue
        out.append((x0 + (w - 1) / 2, y0 + (h - 1) / 2))
    return out


def read(fig):
    img, scale = fig.render(DPI)
    dark = img.max(axis=2) < 120
    ycol, axis_rows, ticks = _axes(dark)
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, got {ticks}")
    cal = calibrate(list(zip(ticks, TICK_VALUES)))
    misfit = max(abs(t - (v - cal.intercept) / cal.slope) for t, v in zip(ticks, TICK_VALUES))
    if misfit > 2.0:
        raise ValueError(f"tick marks are not evenly spaced: misfit {misfit:.1f} px")
    unc = RASTER_UNCERTAINTY_PX_300DPI + misfit

    rings = _rings(dark)
    axis_top = axis_rows[0]
    groups = {}
    for i, (a, b, label) in enumerate(_bars(img, axis_top)):
        section = SECTIONS[i // len(ORDER)]
        mine = [r for r in rings if a - 4 <= r[0] <= b + 4 and r[1] < axis_top]
        if len(mine) != EXPECTED[section][label]:
            raise ValueError(f"{section} {label}: {len(mine)} stand-alone rings, expected "
                             f"{EXPECTED[section][label]}: the source or the rendering changed, reread the panel")
        g = {"points": [], "countable": len(mine) == N}
        if len(mine) == N:
            g["points"] = [point(cal, y, unc, fig.to_page(x, y, scale)) for x, y in sorted(mine, key=lambda r: r[1])]
        groups[(section, label)] = g
    out = {}
    for section in SECTIONS:
        for label in ORDER[1:]:
            item = f"{section}_{label.lower()}"
            out[f"{item}: {label}"] = groups[(section, label)]
            out[f"{item}: DMSO"] = groups[(section, "DMSO")]
    return {"groups": out}
