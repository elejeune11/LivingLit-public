"""Online Figure IX A–C (res-124-1172-s001.pdf p. 12): MYK-461 dose groups, every field of view as an open circle,
red mean line with SEM caps. One raster image (embedded at ~200 dpi), rendered at 300 dpi.

The open circles touch and overlap in every group and many sit under the red mean and SEM lines, so no group's
markers all stand alone: points are not readable (countable: false). Only the red mean line and the upper SEM cap
are read.
"""
import numpy as np

from livinglit.figures.source import calibrate

DPI = 300
# Raster uncertainty: 0.6 px at 300 dpi measured for 300-dpi images; this image is embedded at ~200 dpi,
# so one image pixel is 1.5 render pixels and the allowance is scaled accordingly.
UNC_PX = 0.6 * 1.5

# panel rectangles on the page (PDF points) and the y tick labels as printed, bottom to top
PANELS = {
    "short": {"rect": (90, 100, 300, 290), "ticks": [0, 5, 10, 15]},
    "relax": {"rect": (295, 100, 505, 290), "ticks": [0, 50, 100, 150, 200]},
    "ct": {"rect": (90, 285, 300, 460), "ticks": [0, 100, 200, 300]},
}
GROUPS = ["myk_0", "myk_0p1", "myk_0p3", "myk_1", "myk_3", "myk_10"]  # x-axis order, left to right


def _runs(idx):
    """Contiguous runs of sorted integer indices."""
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(int(i))
    if cur:
        out.append(cur)
    return out


def _centre(run):
    return (run[0] + run[-1]) / 2.0


def read(fig):
    img, scale = fig.render(DPI)
    rgb = img.astype(int)
    dark = rgb.mean(axis=2) < 110
    red = (rgb[:, :, 0] > 180) & (rgb[:, :, 1] < 110) & (rgb[:, :, 2] < 110)
    groups = {}
    for panel, spec in PANELS.items():
        x0 = int(round((spec["rect"][0] - fig.crop[0]) * scale))
        y0 = int(round((spec["rect"][1] - fig.crop[1]) * scale))
        x1 = int(round((spec["rect"][2] - fig.crop[0]) * scale))
        y1 = int(round((spec["rect"][3] - fig.crop[1]) * scale))
        dk, rd = dark[y0:y1, x0:x1], red[y0:y1, x0:x1]
        ax = int(np.argmax(dk.sum(0)))  # y-axis line: darkest column
        ay = int(np.argmax(dk.sum(1)))  # x-axis line: darkest row
        # y ticks: short dark strokes just left of the axis line, at or above the x axis
        left = dk[: ay + 3, ax - 12: ax - 2].sum(1)
        yt = [_centre(r) for r in _runs(np.where(left >= 8)[0])]
        if len(yt) != len(spec["ticks"]):
            raise ValueError(f"{panel}: found {len(yt)} y ticks, expected {len(spec['ticks'])}")
        cal = calibrate(list(zip(sorted(yt, reverse=True), spec["ticks"])))
        # x ticks: short dark strokes just below the x axis, right of the y axis
        below = dk[ay + 3: ay + 12, :].sum(0)
        xt = [_centre(r) for r in _runs(np.where(below >= 7)[0]) if _centre(r) > ax + 20]
        if len(xt) != len(GROUPS):
            raise ValueError(f"{panel}: found {len(xt)} x ticks, expected {len(GROUPS)}")
        half = (xt[1] - xt[0]) / 2
        unc = UNC_PX + cal.residual / abs(cal.slope)
        for g, xc in zip(GROUPS, xt):
            w = rd[: ay, int(xc - half): int(xc + half)].sum(1)
            wmax = w.max()
            mean_rows = [r for r in _runs(np.where(w >= 0.8 * wmax)[0])]
            if len(mean_rows) != 1:
                raise ValueError(f"{panel}/{g}: {len(mean_rows)} mean lines")
            mrun = mean_rows[0]
            caps = _runs([i for i in np.where((w >= 0.4 * wmax) & (w < 0.6 * wmax))[0] if i < mrun[0]])
            if not caps:
                raise ValueError(f"{panel}/{g}: no upper SEM cap")
            top = caps[0]
            ym, ye = _centre(mrun), _centre(top)
            # the line thickness adds to the interval: the centre of a line of t rows is known to ±t/4
            um = unc + len(mrun) / 4
            ue = unc + len(top) / 4
            mv = cal.value(ym)
            ml, mh = cal.interval(ym, um)
            ev = cal.value(ye)
            el, eh = cal.interval(ye, ue)
            groups[f"{panel}/{g}"] = {
                "points": [],
                "countable": False,
                "bar": {"mean": [mv, min(ml, mv), max(mh, mv)], "error": [ev, min(el, ev), max(eh, ev)]},
            }
    return {"groups": groups}
