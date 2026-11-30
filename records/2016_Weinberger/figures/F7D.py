"""Fig. 7D: change in FAC (day 35 versus day 7), hEET triangles with mean and SEM, from the embedded 300 dpi image.

Eight triangles, none touching another. Five meet the mean line or the error bar and one the dotted zero line,
so each is located by an edge row that is clear of them: its base where that shows, otherwise its apex, and half
the height of the two triangles that touch nothing.
"""
import numpy as np

from livinglit.figures.source import calibrate, dark_mask, point

PX = 0.6
MARKER_PX = 1.0  # an edge row of a small triangle is good to about one pixel

TICK_COLS = (101, 106)
TICKS = [((54, 62), 60), ((139, 147), 40), ((223, 232), 20), ((308, 316), 0), ((392, 401), -20)]
MEAN = ((500, 505), (276, 284))
ERROR = ((506, 522), (257, 269))
# triangles: edge used, columns examined, row window (px of the 300 dpi crop)
TRIANGLES = [("base", (526, 537), (182, 192)), ("apex", (489, 493), (262, 276)), ("apex", (570, 574), (262, 276)),
             ("base", (507, 516), (283, 293)), ("base", (548, 557), (283, 293)), ("base", (526, 536), (285, 293)),
             ("base", (526, 537), (318, 331)), ("base", (526, 537), (344, 356))]
ALONE = [((526, 537), (168, 180), (182, 192)), ((526, 537), (332, 343), (344, 356))]  # columns, apex rows, base rows


def centre(img, xs, ys):
    """Darkness-weighted row of one horizontal stroke."""
    ink = 255 - img[ys[0]:ys[1], xs[0]:xs[1]].mean(axis=(1, 2))
    ink[ink < 40] = 0
    if not ink.any():
        raise ValueError(f"no stroke in {xs} {ys}")
    return ys[0] + float((ink * np.arange(len(ink))).sum() / ink.sum())


def edge_row(mask, edge, xs, ys):
    sub = mask[ys[0]:ys[1], xs[0]:xs[1]]
    if edge == "apex":
        return ys[0] + int(np.flatnonzero(sub.any(axis=1))[0])
    return ys[0] + int(np.flatnonzero(sub.mean(axis=1) > 0.7)[-1])


def read(fig):
    img, s = fig.render(300)
    mask = dark_mask(img, 128)
    cal = calibrate([(centre(img, TICK_COLS, ys), v) for ys, v in TICKS])
    misfit = cal.residual / abs(cal.slope)

    def val(row):
        p = point(cal, row, PX + misfit, (0, 0))
        return [p["value"], p["lo"], p["hi"]]

    half = float(np.mean([(edge_row(mask, "base", xs, b) - edge_row(mask, "apex", xs, a)) / 2 for xs, a, b in ALONE]))
    pts = []
    for edge, xs, ys in TRIANGLES:
        row = edge_row(mask, edge, xs, ys) + (half if edge == "apex" else -half)
        pts.append(point(cal, row, MARKER_PX + misfit, fig.to_page((xs[0] + xs[1] - 1) / 2, row, s)))
    return {"groups": {"hEET": {"points": pts, "countable": True,
                                "bar": {"mean": val(centre(img, *MEAN)), "error": val(centre(img, *ERROR))}}}}
