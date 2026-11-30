"""Fig. 2D left: infarct size (% LV) scatter with mean and SEM, read from the embedded 300 dpi image.

hEET: six triangles, none touching another (some overlap the error bar or the axis line), each located
by its apex. hEHT circles and cell-free squares touch their neighbours: bar only.
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

PX = 0.6
MARKER_PX = 1.0  # the apex row of a small triangle is good to about one pixel

# horizontal strokes: (column range clear of markers, row window), px of the 300 dpi crop
TICKS = [((114, 122), (28, 42), 40), ((114, 122), (132, 148), 30), ((114, 122), (236, 252), 20),
         ((114, 122), (341, 357), 10), ((114, 122), (445, 461), 0)]
BARS = {
    "hEHT": (((258, 278), (180, 194)), ((236, 246), (166, 180))),
    "cellfree": (((341, 360), (260, 276)), ((421, 426), (245, 260))),
    "hEET": (((525, 550), (262, 278)), ((594, 599), (208, 224))),
}
# triangles: (centre column, row window starting above the apex)
APEX = [(585.5, (105, 130)), (607.5, (185, 211)), (563.5, (190, 211)), (585.5, (200, 211)),
        (596.5, (415, 440)), (574.5, (436, 450))]


def stroke(mask, xs, ys):
    rows = np.flatnonzero(mask[ys[0]:ys[1], xs[0]:xs[1]].mean(axis=1) > 0.7)
    if not rows.size or rows[-1] - rows[0] + 1 != rows.size:
        raise ValueError(f"no single stroke in {xs} {ys}")
    return ys[0] + float(rows.mean())


def read(fig):
    img, s = fig.render(300)
    mask = dark_mask(img, 128)
    cal = calibrate([(stroke(mask, xs, ys), v) for xs, ys, v in TICKS])
    misfit = cal.residual / abs(cal.slope)

    def val(row):
        p = point(cal, row, PX + misfit, (0, 0))
        return [p["value"], p["lo"], p["hi"]]

    # half height of the triangles that touch nothing, from the figure itself
    alone = [b for b in blobs(mask[:, 540:640]) if b["box"][2] == 14 and b["box"][3] in (16, 17) and b["box"][1] < 460]
    half = float(np.mean([(b["box"][3] - 1) / 2 for b in alone]))

    pts = []
    for cx, (r0, r1) in APEX:
        col = mask[r0:r1, int(cx) - 1:int(cx) + 3]
        row = r0 + int(np.flatnonzero(col.any(axis=1))[0]) + half
        pts.append(point(cal, row, MARKER_PX + misfit, fig.to_page(cx, row, s)))

    groups = {}
    for label, (m, e) in BARS.items():
        groups[label] = {"points": [], "countable": False,
                         "bar": {"mean": val(stroke(mask, *m)), "error": val(stroke(mask, *e))}}
    groups["hEET"].update(points=pts, countable=True)
    return {"groups": groups}
