"""Fig. 6B (LVIDd) and 6C (LVIDs), page 7: raster box plots (n = 4 rats per group) with filled square
markers for the rats and an open circle for the mean. Groups AMI (black), GP (red), NP (blue).

The panel is one embedded image (~150 dpi), with no text layer, so the tick labels are read from the
printed figure (B: 0, 2, 4, 6, 8 mm; C: 2, 4, 6, 8 mm) and matched to major tick marks found in pixels.
Markers are found per colour by a morphological opening that removes box, whisker and circle lines
(about 3 px at 300 dpi) and keeps the filled squares (about 20 px). A group is countable only when it
shows four separate squares (the legend's n); otherwise only its box (median, q1, q3) and mean are read.
AMI and the treated group are linked per item, so AMI's readings are returned under two labels.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, point

DPI = 300
PANELS = {  # page y-range of each panel inside the crop; major tick values bottom to top
    "B": {"y": (250.0, 430.0), "ticks": [0, 2, 4, 6, 8]},
    "C": {"y": (435.0, 611.0), "ticks": [2, 4, 6, 8]},
}
GROUPS = {"AMI": 377.0, "GP": 445.7, "NP": 513.8}  # page x of each group's box centre
HALF = 26.0  # pt either side of a group's centre
N = 4  # n = 4 in each group (legend)
LABELS = {  # returned label -> (panel, group)
    "B GP": ("B", "GP"), "B AMI (GP vs AMI)": ("B", "AMI"),
    "B NP": ("B", "NP"), "B AMI (NP vs AMI)": ("B", "AMI"),
    "C GP": ("C", "GP"), "C AMI (GP vs AMI)": ("C", "AMI"),
    "C NP": ("C", "NP"), "C AMI (NP vs AMI)": ("C", "AMI"),
}


def _masks(img):
    I = img.astype(int)
    return {
        "AMI": I.max(axis=2) < 110,
        "GP": (I[:, :, 0] > 170) & (I[:, :, 1] < 120) & (I[:, :, 2] < 120),
        "NP": (I[:, :, 2] > 110) & (I[:, :, 0] < 90) & (I[:, :, 2] - I[:, :, 0] > 60),
    }


def _clusters(idx):
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(int(i))
    if cur:
        out.append(cur)
    return out


def _native_px_per_pt(fig):
    for im in fig.page.get_image_info():
        x0, y0, x1, y1 = im["bbox"]
        if x0 <= fig.crop[0] + 1 and x1 >= fig.crop[2] - 1 and y0 <= fig.crop[1] + 1 and y1 >= fig.crop[3] - 1:
            return im["width"] / (x1 - x0)
    raise ValueError("no embedded image covers the crop")


def _panel(fig, img, s, name, spec, unc_px_pt):
    r0 = int(round((spec["y"][0] - fig.crop[1]) * s))
    r1 = int(round((spec["y"][1] - fig.crop[1]) * s))
    sub = img[r0:r1]
    dark = _masks(sub)["AMI"]
    axis_col = int(np.argmax(dark[:, : int(40 * s)].sum(axis=0)))
    band = dark[:, axis_col - 14: axis_col - 3].sum(axis=1)
    x_axis_row = int(np.argmax(dark.sum(axis=1)))
    ticks = [float(np.mean(c)) for c in _clusters(np.where(band >= 6)[0])]
    if len(ticks) != len(spec["ticks"]):
        raise ValueError(f"panel {name}: found {len(ticks)} major ticks, expected {len(spec['ticks'])}")
    ticks_pt = [fig.crop[1] + (r0 + t + 0.5) / s for t in sorted(ticks, reverse=True)]  # bottom to top
    cal = calibrate(list(zip(ticks_pt, spec["ticks"])))
    unc = unc_px_pt + cal.residual / abs(cal.slope)
    to_y = lambda row: fig.crop[1] + (r0 + row + 0.5) / s
    to_x = lambda col: fig.crop[0] + (col + 0.5) / s

    out = {}
    masks = _masks(sub)
    for g, cx in GROUPS.items():
        c0 = int(round((cx - HALF - fig.crop[0]) * s))
        c1 = int(round((cx + HALF - fig.crop[0]) * s))
        m = np.zeros_like(masks[g])
        m[:, c0:c1] = masks[g][:, c0:c1]
        m[: int(8 * s)] = False  # panel letter row
        m[x_axis_row - 4:] = False  # x axis and group names
        # mean: the white hole inside the open circle
        cnts, hier = cv2.findContours(m.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        holes = []
        for i, c in enumerate(cnts):
            if hier[0][i][3] < 0:
                continue
            a = cv2.contourArea(c)
            x, y, w, h = cv2.boundingRect(c)
            if 30 <= a <= 600 and 0.75 <= w / max(h, 1) <= 1.33 and 4 * np.pi * a / max(cv2.arcLength(c, True) ** 2, 1) > 0.6:
                mo = cv2.moments(c)
                holes.append((mo["m10"] / mo["m00"], mo["m01"] / mo["m00"]))
        if len(holes) != 1:
            raise ValueError(f"panel {name} {g}: found {len(holes)} mean circles")
        mx, my = holes[0]
        mean = point(cal, to_y(my), unc, (to_x(mx), to_y(my)))
        # box: the three longest horizontal lines between the box's vertical edges
        cols = m.sum(axis=0)
        mid = (c0 + c1) // 2
        left = c0 + int(np.argmax(cols[c0:mid - 20]))
        right = mid + 20 + int(np.argmax(cols[mid + 20:c1]))
        cover = m[:, left + 4: right - 3].sum(axis=1)
        lines = [c for c in _clusters(np.where(cover >= 0.6 * (right - left - 7))[0])]
        if len(lines) != 3:
            raise ValueError(f"panel {name} {g}: found {len(lines)} box lines {[(c[0], c[-1]) for c in lines]} {left} {right}")
        rows = sorted(float(np.average(c, weights=cover[c])) for c in lines)  # top (q3) to bottom (q1)
        box = {k: point(cal, to_y(r), unc, (to_x((left + right) / 2), to_y(r))) for k, r in zip(("q3", "median", "q1"), rows)}
        # markers: filled squares that survive an opening which removes 3 px lines
        op = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((11, 11), np.uint8))
        sq = [b for b in blobs(op, 150) if 14 <= b["box"][2] <= 30]
        full = [b for b in sq if abs(b["box"][3] - b["box"][2]) <= 2]
        side = float(np.median([min(b["box"][2:]) for b in full])) if full else 20.0
        pts = []
        for b in sorted(sq, key=lambda b: b["y"]):
            y, extra = b["y"], 0.0
            top, bottom = b["box"][1], b["box"][1] + b["box"][3]
            if b in full:
                pass
            elif b["box"][3] < b["box"][2]:  # partly under the mean circle: centre from the edge away from it
                est = bottom - side / 2 if my < b["y"] else top + side / 2
                extra = abs(est - y) + 1.0
                y = est
            else:  # merged with a box line on an unknown side: interval covers both edge-based centres
                a, c = top + side / 2, bottom - side / 2
                y = (a + c) / 2
                extra = abs(a - c) / 2 + 1.0
            pts.append(point(cal, to_y(y), unc + extra / s, (to_x(b["x"]), to_y(y))))
        bar = {"mean": [mean["value"], mean["lo"], mean["hi"]]}
        bar.update({k: [v["value"], v["lo"], v["hi"]] for k, v in box.items()})
        countable = len(pts) == N
        out[g] = {"points": pts if countable else [], "countable": countable, "bar": bar}
    return out


def read(fig):
    img, s = fig.render(DPI)
    unc_px_pt = 0.6 / _native_px_per_pt(fig)  # 0.6 px of the embedded image, in pt
    panels = {name: _panel(fig, img, s, name, spec, unc_px_pt) for name, spec in PANELS.items()}
    return {"groups": {label: panels[p][g] for label, (p, g) in LABELS.items()}}
