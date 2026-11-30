"""Fig. 5F (post-rest potentiation), nihms-1528777.pdf p. 23: raster scatter with mean ± SD lines.

The figure is a JPEG (300 dpi on the page). Squares = 1Hz, circles = 0.2Hz. No two markers overlap
each other, but some touch the error-bar lines: two squares abut the 1Hz vertical error line on either
side and the lowest middle 0.2Hz circle sits on its lower SD cap. So the vertical error-line columns are
blanked, thin lines are removed by a morphological opening, and each marker's centre is taken from its
top edge (never touched by a line) plus half the median marker height of its group.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

DPI = 300
TICKS = [0, 1, 2, 3, 4, 5]  # y-axis labels as printed, bottom to top
# x span (crop px at 300 dpi) of each group's column of markers and lines
GROUPS = {"1Hz": (95, 225), "0.2Hz": (320, 420)}
# rows (crop px) between the significance bar above the groups and the x axis
Y_WINDOW = (70, 300)


def _runs(row):
    """Longest run of True in a 1-D boolean array."""
    best = cur = 0
    for v in row:
        cur = cur + 1 if v else 0
        best = max(best, cur)
    return best


def _line_rows(m, x0, x1, min_run=40):
    """Centres of horizontal lines (mean, SD caps) in a column span: (centre_px, run length)."""
    rows = [(y, _runs(m[y, x0:x1])) for y in range(m.shape[0])]
    out, cur = [], []
    for y, r in rows:
        if r >= min_run:
            cur.append((y, r))
        elif cur:
            out.append((float(np.mean([c[0] for c in cur])), max(c[1] for c in cur)))
            cur = []
    if cur:
        out.append((float(np.mean([c[0] for c in cur])), max(c[1] for c in cur)))
    return out


def read(fig):
    img, scale = fig.render(DPI)
    m = dark_mask(img, 110)
    y0 = fig.crop[1]
    to_pt_y = lambda py: y0 + py / scale

    # y axis: the darkest long column; ticks are short dark runs just left of it
    axis_x = int(np.argmax(m.sum(0)))
    tick_rows = [y for y in range(m.shape[0]) if m[y, axis_x - 12:axis_x].sum() >= 5]
    ticks, cur = [], [tick_rows[0]]
    for y in tick_rows[1:]:
        if y - cur[-1] <= 1:
            cur.append(y)
        else:
            ticks.append(float(np.mean(cur)))
            cur = [y]
    ticks.append(float(np.mean(cur)))
    ticks = sorted(ticks, reverse=True)  # bottom (0) first
    assert len(ticks) == len(TICKS), ticks
    cal = calibrate([(to_pt_y(t), v) for t, v in zip(ticks, TICKS)])
    misfit_pt = cal.residual / abs(cal.slope)

    out = {}
    for label, (gx0, gx1) in GROUPS.items():
        sub = m[:, gx0:gx1].copy()
        sub[:Y_WINDOW[0]] = False
        sub[Y_WINDOW[1]:] = False
        # vertical error line: the column with the longest dark run in the span
        vcol = int(np.argmax([_runs(sub[:, x]) for x in range(sub.shape[1])]))
        k = np.ones((7, 7), np.uint8)
        o = cv2.morphologyEx(sub.astype(np.uint8), cv2.MORPH_OPEN, k)
        bl = blobs(o, 60, 600)
        w_ref = float(np.median([b["box"][2] for b in bl]))
        # a blob much wider than one marker is two markers abutting the vertical line from either side:
        # split it by blanking the line's columns inside that blob only
        v = sub.copy()
        v[:, max(vcol - 2, 0):vcol + 3] = False
        o2 = cv2.morphologyEx(v.astype(np.uint8), cv2.MORPH_OPEN, k)
        keep = []
        for b in bl:
            if b["box"][2] <= 1.5 * w_ref:
                keep.append(b)
                continue
            bx, by, bw, bh = b["box"]
            keep += [c for c in blobs(o2, 60, 600)
                     if bx <= c["x"] <= bx + bw and by <= c["y"] <= by + bh]
        bl = keep
        lines = sorted(_line_rows(sub, 0, sub.shape[1]), key=lambda l: l[0])
        assert len(lines) == 3, lines  # upper SD cap, mean, lower SD cap
        # markers are as tall as they are wide; widths are not touched by horizontal lines
        w_ref = float(np.median([b["box"][2] for b in bl]))
        pts = []
        for b in sorted(bl, key=lambda b: (b["box"][1], b["x"])):
            top, bottom = b["box"][1], b["box"][1] + b["box"][3] - 1
            d_top = min(abs(top - l[0]) for l in lines)
            d_bot = min(abs(bottom - l[0]) for l in lines)
            if max(d_top, d_bot) > 3:  # an edge clear of every line (lines are ~3 px thick)
                cy = top + (w_ref - 1) / 2 if d_top >= d_bot else bottom - (w_ref - 1) / 2
                unc_px = 0.6 + 0.5  # read error + half a pixel of marker-size variation
            else:  # both edges touch a line: box centre, widened by the excess height
                cy = (top + bottom) / 2
                unc_px = 0.6 + 0.5 + abs(b["box"][3] - w_ref) / 2
            pts.append(point(cal, to_pt_y(cy), unc_px / scale + misfit_pt,
                             (fig.crop[0] + (gx0 + b["x"]) / scale, to_pt_y(cy))))
        mean_y, top_y = lines[1][0], lines[0][0]
        mp = point(cal, to_pt_y(mean_y), 0.6 / scale + misfit_pt, (0, 0))
        ep = point(cal, to_pt_y(top_y), 0.6 / scale + misfit_pt, (0, 0))
        out[label] = {"points": pts, "countable": True,
                      "bar": {"mean": [mp["value"], mp["lo"], mp["hi"]],
                              "error": [ep["value"], ep["lo"], ep["hi"]]}}
    return {"groups": out}
