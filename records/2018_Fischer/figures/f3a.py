"""Fig. 3A (main.pdf p. 6): hybrid scatter/violin plots, events (%) per dissociation reagent.

The figure is one embedded raster image. Panels left to right: single cells, debris, viable cells; each
has three reagent columns (Acc, Pap, Try). Black circles are 8 dpi cardiospheres, black triangles 15 dpi
(legend). Markers are found as black pixels (all channels dark, so the coloured violins are excluded),
opened with a disc that removes asterisks, brackets and text strokes. A component the size of one circle
or one triangle stands alone; a larger one is touching markers, and a group with any such component is
not counted (countable: false, no points). In every column the circles lie left of the column
centre and the triangles right of it, so a merged component's side gives its day. The y axis is calibrated per panel from its blue tick marks,
labelled 0-100 in steps of 20 in the image.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, colour_mask, point

DPI = 300
TICK_VALUES = [100, 80, 60, 40, 20, 0]  # printed tick labels, top to bottom
PANELS = ["single", "debris", "viable"]
REAGENTS = ["Acc", "Pap", "Try"]
Y_TOP = 150.0  # px: below the legend markers, above the 100% tick
CIRCLE_AREA = (150, 230)    # opened area of one circle (px at 300 dpi)
TRIANGLE_AREA = (60, 120)   # opened area of one triangle

# label -> (panel, reagent, day); labels are "<item>/<group>" so one group can serve several items
WANTED = {
    "F3A_single_Pap_age/Pap_d8": ("single", "Pap", 8),
    "F3A_single_Pap_age/Pap_d15": ("single", "Pap", 15),
    "F3A_single_Try_age/Try_d8": ("single", "Try", 8),
    "F3A_single_Try_age/Try_d15": ("single", "Try", 15),
    "F3A_debris_Try_age/Try_d8": ("debris", "Try", 8),
    "F3A_debris_Try_age/Try_d15": ("debris", "Try", 15),
    "F3A_single_d15_PapTry/Pap_d15": ("single", "Pap", 15),
    "F3A_single_d15_PapTry/Try_d15": ("single", "Try", 15),
    "F3A_single_d15_PapAcc/Pap_d15": ("single", "Pap", 15),
    "F3A_single_d15_PapAcc/Acc_d15": ("single", "Acc", 15),
    "F3A_debris_d15_PapTry/Pap_d15": ("debris", "Pap", 15),
    "F3A_debris_d15_PapTry/Try_d15": ("debris", "Try", 15),
    "F3A_debris_d15_PapAcc/Pap_d15": ("debris", "Pap", 15),
    "F3A_debris_d15_PapAcc/Acc_d15": ("debris", "Acc", 15),
}


def _runs(mask_1d):
    """Centres of consecutive True runs."""
    out, start = [], None
    for i, v in enumerate(list(mask_1d) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start + i - 1) / 2)
            start = None
    return out


def _axes(img):
    blue = (img[:, :, 2] > 150) & (img[:, :, 0] < 120) & (img[:, :, 1] < 170)
    h = img.shape[0]
    cols = blue.sum(axis=0)
    y_axes = [x for x in _runs(cols > 0.4 * h)]
    rows = blue.sum(axis=1)
    x_axis = _runs(rows > 0.5 * img.shape[1])[0]
    panels = []
    for xa in y_axes:
        seg = blue[:, int(xa) - 14:int(xa) - 2].sum(axis=1) > 3
        ticks = _runs(seg)
        if len(ticks) != len(TICK_VALUES):
            raise ValueError(f"y axis at {xa}: {len(ticks)} ticks, expected {len(TICK_VALUES)}")
        cal = calibrate(list(zip(ticks, TICK_VALUES)))
        panels.append({"axis": xa, "cal": cal})
    band = blue[int(x_axis) + 3:int(x_axis) + 15].sum(axis=0) > 5
    xticks = [x for x in _runs(band) if not any(abs(x - p["axis"]) < 5 for p in panels)]
    if len(xticks) != 3 * len(panels):
        raise ValueError(f"{len(xticks)} x ticks, expected {3 * len(panels)}")
    for i, p in enumerate(panels):
        p["columns"] = xticks[3 * i:3 * i + 3]
    return panels, x_axis


def _markers(img, panels, x_axis, y_top):
    black = colour_mask(img, (0, 0, 0), 110).astype(np.uint8)
    opened = cv2.morphologyEx(black, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    groups = {}
    for b in blobs(opened, 10):
        if not (y_top < b["y"] < x_axis) or any(abs(b["x"] - p["axis"]) < 6 for p in panels):
            continue
        pi = max(i for i, p in enumerate(panels) if b["x"] > p["axis"])
        cols = panels[pi]["columns"]
        ci = int(np.argmin([abs(b["x"] - c) for c in cols]))
        x, y, w, h = b["box"]
        raw = black[max(0, y - 4):y + h + 4, max(0, x - 4):x + w + 4]
        ys, xs = np.nonzero(raw)
        y0, y1 = ys.min() + max(0, y - 4), ys.max() + max(0, y - 4)
        a = b["area"]
        if CIRCLE_AREA[0] <= a <= CIRCLE_AREA[1]:
            kind, alone = 8, True
        elif TRIANGLE_AREA[0] <= a <= TRIANGLE_AREA[1]:
            kind, alone = 15, True
        else:
            kind, alone = None, False  # touching markers (or an unrecognised shape)
        centre = (y0 + y1) / 2
        # a triangle's data position is taken as its bounding-box centre; its centroid lies lower
        shift = abs(ys.mean() + max(0, y - 4) - centre) if kind == 15 else 0.0
        day = 8 if b["x"] < cols[ci] else 15  # circles are drawn left of the column centre, triangles right
        groups.setdefault((PANELS[pi], REAGENTS[ci]), []).append(
            {"x": b["x"], "y": centre, "kind": kind, "day": day, "alone": alone, "shift": shift, "panel": pi})
    return groups


def read(fig):
    img, scale = fig.render(DPI)
    panels, x_axis = _axes(img)
    found = _markers(img, panels, x_axis, Y_TOP)
    out = {}
    for label, (panel, reagent, day) in WANTED.items():
        ms = found.get((panel, reagent), [])
        side = [m for m in ms if m["day"] == day]
        if any(not m["alone"] for m in side):
            out[label] = {"points": [], "countable": False}  # touching markers: not counted
            continue
        if any(m["kind"] != day for m in side):
            raise ValueError(f"{label}: a marker of the other shape on the {day} dpi side")
        pts = []
        for m in sorted(side, key=lambda m: m["y"]):
            cal = panels[m["panel"]]["cal"]
            unc = 0.6 + cal.residual / abs(cal.slope) + m["shift"]
            pts.append(point(cal, m["y"], unc, fig.to_page(m["x"], m["y"], scale)))
        out[label] = {"points": pts, "countable": True}
    return {"groups": out}
