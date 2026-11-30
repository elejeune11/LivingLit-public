"""Supplementary Fig. 2b (CM purity, % cTnT+ cells) and 2c (cell count, % to before purification).

The figure is one embedded raster image (axes, labels and markers all in pixels; no vector objects or words).
Both panels: black filled-circle markers (one per sample) with a black mean line and black s.d. bar
(cap, stem, cap) at Day 0, 2, 4 and 6 of treatment with purification media.

Method
- Render at 300 dpi, dark mask. Each panel's y axis is the tallest dark column in its half; its tick marks are
  the short dark runs just left of it. Tick values are the printed labels in order from the top
  (b: 100, 90, 80, 70, 60, 50; c: 120, 100, 80, 60); the script checks the tick count and spacing.
- Markers: morphological opening with a 13 px disc removes the 6 px lines (axes, stems, caps, mean lines) and keeps
  the 18 px discs. A component is one disc if its area is that of one disc; its centre is where the distance
  transform of the dark mask peaks (so a stem or cap touching it does not move the centre).
- Categories: markers clustered by x (gaps > 100 px), four per panel, in the printed order Day 0, 2, 4, 6.
- Mean line: rows within +-90 px of the stem with >= 120 dark px (a 129 px line). s.d. caps: rows with 58-72 dark
  px (a 64 px cap); the upper cap gives the error bar's upper end.
- Panel c shows four discs per day (Day 0 has two merged into one component) against the printed n = 5, so its
  markers do not each stand alone: c returns the bar only (countable false). Panel b shows five separate discs
  per day: points are returned.
- Intervals: half a native pixel of the source image (it is ~220 dpi; 0.68 px at 300 dpi), never less than
  0.6 px at 300 dpi, plus the calibration misfit.
Day 2 is plotted but is not a group of the record's unit, so it is not returned.
"""
import cv2
import numpy as np

from livinglit.figures.source import blobs, calibrate, dark_mask, point

DPI = 300
LABELS = {"b": [100, 90, 80, 70, 60, 50], "c": [120, 100, 80, 60]}
DAYS = ["d0", "d2", "d4", "d6"]
KEEP = {"d0", "d4", "d6"}
DISC_AREA = (200, 360)  # one 18 px disc after opening, allowing a small line stub


def _runs(flags):
    out, cur = [], None
    for i, f in enumerate(flags):
        if f:
            cur = [i, i] if cur is None else [cur[0], i]
        elif cur is not None:
            out.append(cur)
            cur = None
    if cur is not None:
        out.append(cur)
    return out


def read(fig):
    img, s = fig.render(DPI)
    m = dark_mask(img, 128).astype(np.uint8)
    H, W = m.shape
    # source raster resolution: half a native pixel in rendered pixels
    info = [i for i in fig.page.get_image_info() if i["width"] > 500]
    native_dpi = info[0]["width"] / ((info[0]["bbox"][2] - info[0]["bbox"][0]) / 72.0)
    unc_px = max(0.6, 0.5 * DPI / native_dpi)

    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    opened = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)
    dist = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    xaxis_rows = [y for y in range(H) if m[y].sum() > W * 0.5]
    plot_bottom = min(xaxis_rows)

    colsum = m.sum(0)
    halves = {"b": (0, W // 2), "c": (W // 2, W)}
    groups = {}
    for panel, (x0, x1) in halves.items():
        axis_cols = [x for x in range(x0, x1) if colsum[x] > 0.75 * colsum[x0:x1].max()]
        a0, a1 = min(axis_cols), max(axis_cols)
        if a1 - a0 > 10:
            raise ValueError(f"panel {panel}: y axis not found as one line")
        seg = m[:, a0 - 12:a0].sum(1)
        ticks = [(a + b) / 2 for a, b in _runs(seg >= 6)]
        labels = LABELS[panel]
        if len(ticks) != len(labels):
            raise ValueError(f"panel {panel}: {len(ticks)} ticks for {len(labels)} labels")
        gaps = np.diff(ticks)
        if gaps.max() - gaps.min() > 2:
            raise ValueError(f"panel {panel}: uneven tick spacing {gaps}")
        # calibrate in page points
        cal = calibrate([(fig.crop[1] + t / s, v) for t, v in zip(ticks, labels)])
        unc = unc_px / s + cal.residual / abs(cal.slope)

        # markers in the plot area of this panel
        bl = [b for b in blobs(opened > 0, 20)
              if a1 + 3 < b["x"] < x1 and b["y"] < plot_bottom - 2]
        bl.sort(key=lambda b: b["x"])
        clusters = []
        for b in bl:
            if clusters and b["x"] - clusters[-1][-1]["x"] <= 100:
                clusters[-1].append(b)
            else:
                clusters.append([b])
        if len(clusters) != 4:
            raise ValueError(f"panel {panel}: {len(clusters)} marker clusters, expected 4")

        for day, cl in zip(DAYS, clusters):
            lo_x = int(min(b["x"] for b in cl)) - 15
            hi_x = int(max(b["x"] for b in cl)) + 15
            stem = lo_x + int(np.argmax(m[:plot_bottom - 2, lo_x:hi_x].sum(0)))
            sub = m[:plot_bottom - 2, stem - 90:stem + 90]
            cnt = sub.sum(1)
            mean_runs = _runs(cnt >= 120)
            cap_runs = _runs((cnt >= 58) & (cnt <= 72))
            if len(mean_runs) != 1 or len(cap_runs) != 2:
                raise ValueError(f"panel {panel} {day}: {len(mean_runs)} mean lines, {len(cap_runs)} caps")
            mean_y = sum(mean_runs[0]) / 2
            up_y = sum(cap_runs[0]) / 2
            if day not in KEEP:
                continue
            label = f"{panel}_{day}"
            mean_pos = fig.crop[1] + mean_y / s
            up_pos = fig.crop[1] + up_y / s
            mp = point(cal, mean_pos, unc, (0, 0))
            up = point(cal, up_pos, unc, (0, 0))
            g = {"bar": {"mean": [mp["value"], mp["lo"], mp["hi"]], "error": [up["value"], up["lo"], up["hi"]]}}

            singles = [b for b in cl if DISC_AREA[0] <= b["area"] <= DISC_AREA[1]]
            stand_alone = len(singles) == len(cl) == 5
            if panel == "b" and not stand_alone:
                raise ValueError(f"panel b {day}: {len(cl)} components, {len(singles)} single discs, n = 5 printed")
            if stand_alone:
                pts = []
                for b in cl:
                    bx, by, bw, bh = b["box"]
                    region = (opened[by:by + bh, bx:bx + bw] > 0) * dist[by:by + bh, bx:bx + bw]
                    ys, xs = np.nonzero(region >= region.max() - 0.5)
                    cx, cy = bx + xs.mean(), by + ys.mean()
                    at = fig.to_page(cx, cy, s)
                    pts.append(point(cal, at[1], unc, at))
                pts.sort(key=lambda p: -p["value"])
                g.update(points=pts, countable=True)
            else:
                g.update(points=[], countable=False)
            groups[label] = g
    return {"groups": groups}
