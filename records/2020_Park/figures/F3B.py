"""Fig. 3B: peak force (mN), cross-sectional area (mm^2) and peak stress (kPa) of non-enCMs vs enCMs+HCFs EHTs.

The whole of Fig. 3 is one embedded JPEG (~300 dpi native); panel B holds three scatter plots, each with two
groups (non-enCMs: teal circles, left; enCMs+HCFs: navy squares, right), a mean line and SEM error bars
(Methods: "means +/- standard error of the mean"). Tick labels are part of the raster, so tick values are
written here as printed and matched to the tick marks drawn left of each y axis.

Markers: several sit on the vertical error-bar line or on an error-bar cap (same colour as the marker), but
no two markers overlap each other. The coloured lines are ~7 px thick at 600 dpi and the markers ~15 px wide,
so a morphological opening with an 11 px disk removes the lines and leaves every marker as its own blob
(checked against a 1200 dpi look: the CSA non-enCMs marker on the lower cap is a real marker). Each group
must give exactly 6 blobs of single-marker size, else the script fails rather than guess. A marker fused
with a cap end gives a slightly larger blob whose centroid can shift; its interval is widened by half the
excess of its box over a single marker.

Mean line and upper SEM cap: horizontal coloured runs >= 30 px per group; three lines per group (cap, mean,
cap); the widest is the mean line, the higher of the other two is the upper cap.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 600
PANELS = [  # left to right: (label prefix, printed tick values bottom to top)
    ("Peak Force", [0.0, 0.5, 1.0, 1.5, 2.0]),
    ("Cross-Sectional Area", [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]),
    ("Peak Stress", [0, 1, 2, 3, 4, 5]),
]
GROUPS = ["non-enCMs", "enCMs+HCFs"]  # left to right, as printed under each x axis
N_MARKERS = 6  # expected per group; the script fails if the blob count differs
MARKER_PX = 16  # single-marker box size at 600 dpi (13-16 px)
OPEN_PX = 11
MIN_AXIS_PX = 200
MIN_LINE_PX = 30


def _runs(idx):
    out = []
    for i in idx:
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [tuple(r) for r in out]


def read(fig):
    img, scale = fig.render(DPI)
    f = img.astype(int)
    sat = f.max(axis=2) - f.min(axis=2)
    grey = f.mean(axis=2)
    dark = (grey < 128) & (sat < 40)  # black axes, ticks, text
    colour = sat > 50  # teal and navy markers and error bars
    h, w = dark.shape

    # y axes: columns holding a long vertical dark run
    axis_cols = []
    for c in range(w):
        for a, b in _runs(np.flatnonzero(dark[:, c])):
            if b - a >= MIN_AXIS_PX:
                axis_cols.append((c, a, b))
    axes = []  # (left col, right col, top, bottom)
    for c, a, b in axis_cols:
        if axes and c == axes[-1][1] + 1:
            axes[-1] = (axes[-1][0], c, min(axes[-1][2], a), max(axes[-1][3], b))
        else:
            axes.append((c, c, a, b))
    if len(axes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {len(axes)}: {axes}")

    opened = cv2.morphologyEx(colour.astype(np.uint8), cv2.MORPH_OPEN,
                              cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (OPEN_PX, OPEN_PX)))
    marks = blobs(opened, min_area=60, max_area=600)
    base_unc = 0.6 * DPI / 300  # 0.6 px at 300 dpi, in 600 dpi pixels

    out = {}
    for k, ((prefix, ticks_v), (c0, c1, top, bot)) in enumerate(zip(PANELS, axes)):
        x_end = axes[k + 1][0] if k + 1 < len(axes) else w
        # tick marks: rows where the 4 px left of the axis are all dark
        zone = dark[:, c0 - 4:c0].all(axis=1)
        rows = [r for r in np.flatnonzero(zone) if top - 3 <= r <= bot + 3]
        ticks = sorted(((a + b) / 2 for a, b in _runs(rows)), reverse=True)  # bottom first
        if len(ticks) != len(ticks_v):
            raise ValueError(f"{prefix}: expected {len(ticks_v)} tick marks, found {len(ticks)}: {ticks}")
        cal = calibrate(list(zip(ticks, ticks_v)))
        unc = base_unc + cal.residual / abs(cal.slope)

        pm = sorted([m for m in marks if c1 + 3 < m["x"] < x_end and top <= m["y"] <= bot], key=lambda m: m["x"])
        xs = [m["x"] for m in pm]
        cut = int(np.argmax(np.diff(xs))) + 1
        clusters = [pm[:cut], pm[cut:]]
        for g, cl in zip(GROUPS, clusters):
            if len(cl) != N_MARKERS:
                raise ValueError(f"{prefix} {g}: expected {N_MARKERS} markers, found {len(cl)}")
        for g, cl in zip(GROUPS, clusters):
            gx0 = min(m["box"][0] for m in cl) - 40
            gx1 = max(m["box"][0] + m["box"][2] for m in cl) + 40
            pts = []
            for m in sorted(cl, key=lambda m: m["y"]):
                extra = max(0, max(m["box"][2], m["box"][3]) - MARKER_PX) / 2
                pts.append(point(cal, m["y"], unc + extra, fig.to_page(m["x"], m["y"], scale)))
            # horizontal coloured lines inside this group's x range
            segs = []
            for r in range(top, bot):
                cols = np.flatnonzero(colour[r, gx0:gx1]) + gx0
                for a, b in _runs(cols):
                    if b - a + 1 >= MIN_LINE_PX:
                        segs.append((r, a, b))
            lines = []
            for r, a, b in segs:
                for L in lines:
                    if L[1] <= r <= L[1] + 1 and a <= L[3] and b >= L[2]:
                        L[1], L[2], L[3] = r, min(L[2], a), max(L[3], b)
                        break
                else:
                    lines.append([r, r, a, b])
            if len(lines) != 3:
                raise ValueError(f"{prefix} {g}: expected 3 horizontal lines (cap, mean, cap), found {lines}")
            mean_l = max(lines, key=lambda L: L[3] - L[2])
            upper = min((L for L in lines if L is not mean_l), key=lambda L: L[0])
            ym, yu = (mean_l[0] + mean_l[1]) / 2, (upper[0] + upper[1]) / 2
            m_, e_ = cal.value(ym), cal.value(yu)
            mlo, mhi = cal.interval(ym, unc)
            elo, ehi = cal.interval(yu, unc)
            out[f"{prefix} {g}"] = {"points": pts, "countable": True,
                                    "bar": {"mean": [m_, min(mlo, m_), max(mhi, m_)],
                                            "error": [e_, min(elo, e_), max(ehi, e_)]}}
    return {"groups": out}
