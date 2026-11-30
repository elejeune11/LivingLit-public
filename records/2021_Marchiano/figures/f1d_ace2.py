"""Fig. 1D (main.pdf p. 3): ACE2/GADPH intensity ratio (western blot quantification of Fig. 1C).

The panel is part of a raster image (~300 dpi native). Five bars (mean) with an SEM whisker,
each with three open circles (three independent experiments), in the legend's order from
left to right: VERO, hPSCs, RUES2-CMs, H7-CMs, WTC11c-CMs. The LM-SMC and NC-SMC lanes of
the blot (Fig. 1C) are not quantified in this panel.

Points are found as the white interiors of the open circles; every interior is a separate
component (the hPSC and RUES2 circles touch, but their black rings keep the interiors apart).
Circles are grouped by the gaps between bars, which are found as the columns where the bars
stand on the x axis. The y axis is calibrated from the tick marks found in the pixels, whose
labels read 0-5 from bottom to top. Bar means are the centre of the bar's top edge; the upper
end of the error bar is read where the whisker stands clear of the bar and the circles
(VERO, H7-CMs, WTC11c-CMs); the hPSC and RUES2 whiskers are hidden under the circles.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, blobs, calibrate, point

DPI = 300
TICK_VALUES = [5, 4, 3, 2, 1, 0]  # top to bottom, as printed
LABELS = ["VERO", "hPSCs", "RUES2-CMs", "H7-CMs", "WTC11c-CMs"]  # left to right, the legend's order
WHISKER_READ = {"VERO", "H7-CMs", "WTC11c-CMs"}


def _runs(idx):
    """Group consecutive integers into runs; return their centres and the runs."""
    out, cur = [], []
    for i in idx:
        if cur and i != cur[-1] + 1:
            out.append(cur)
            cur = []
        cur.append(i)
    if cur:
        out.append(cur)
    return [float(np.mean(r)) for r in out], out


def read(fig):
    img, scale = fig.render(DPI)
    black = img.max(axis=2) < 110
    ink = img.min(axis=2) < 200            # anything not white: bars of every colour, lines, text
    white = img.min(axis=2) > 200
    h, w = black.shape

    # y axis: the leftmost column that is black over much of the height
    col_frac = black.sum(axis=0) / h
    axis_x = int(np.argmax(col_frac > 0.5))
    tick_rows = [r for r in range(h) if black[r, axis_x - 7:axis_x - 1].sum() >= 4]
    tick_y, _ = _runs(tick_rows)
    if len(tick_y) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} y ticks, found {len(tick_y)}")
    cal = calibrate(list(zip(tick_y, TICK_VALUES)))
    base_y = tick_y[-1]
    unc = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300 + cal.residual / abs(cal.slope)

    # bars: runs of non-white columns just above the x axis line; the white circle interiors that sit on
    # the low hPSC and RUES2 bars split them into pieces, so pieces closer than 9 px are joined
    row = int(round(base_y)) - 2
    _, pieces = _runs([c for c in range(axis_x + 4, w) if ink[row, c]])
    bar_runs = []
    for p in pieces:
        if bar_runs and p[0] - bar_runs[-1][-1] <= 9:
            bar_runs[-1] = bar_runs[-1] + p
        else:
            bar_runs.append(list(p))
    bar_runs = [r for r in bar_runs if len(r) >= 30]
    if len(bar_runs) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} bars, found {len(bar_runs)}")

    # open circles: small, round, enclosed white regions inside the plot area
    circles = []
    for b in blobs(white, min_area=20, max_area=60):
        bw, bh = b["box"][2], b["box"][3]
        if not (5 <= bw <= 10 and 5 <= bh <= 10 and abs(bw - bh) <= 3):
            continue
        if b["x"] <= axis_x + 3 or b["y"] > base_y or b["y"] < tick_y[0] - 10:
            continue
        circles.append(b)

    groups, tops = {}, {}
    base_r = int(round(base_y))
    for i, (label, run) in enumerate(zip(LABELS, bar_runs)):
        x0, x1 = run[0], run[-1]
        lo_x = (bar_runs[i - 1][-1] + x0) / 2 if i else axis_x
        hi_x = (x1 + bar_runs[i + 1][0]) / 2 if i + 1 < len(bar_runs) else w
        mine = sorted((c for c in circles if lo_x < c["x"] < hi_x), key=lambda c: (c["x"], c["y"]))
        pts = [point(cal, c["y"], unc, fig.to_page(c["x"], c["y"], scale)) for c in mine]
        groups[label] = {"points": pts, "countable": True}

        # bar top, in every column inside the bar that is clear of the whisker and the circles: climb the ink
        # from the x axis to its top, then take the topmost black run there (the bar's top outline)
        clear = [c for c in range(x0 + 3, x1 - 2)
                 if not any(abs(c - k["x"]) <= 6 for k in mine) and abs(c - (x0 + x1) / 2) > 3]
        if not clear:
            raise ValueError(f"{label}: no clear column to read the bar top")
        outlines = []
        for c in clear:
            r = base_r
            while r > 0 and ink[r - 1, c]:
                r -= 1
            k = r
            while k < base_r and not black[k, c]:
                k += 1
            j = k
            while j < base_r and black[j, c]:
                j += 1
            outlines.append((k, j - k))   # top row of the outline, its thickness
        tops[label] = (outlines, (x0, x1))

    # the coloured bars have a black outline; its median thickness places the top edge's centre line
    # on the filled black bar too (whose outline cannot be told from its fill)
    thick = [t for lab, (o, _) in tops.items() for _, t in o if t <= 6]
    half = (float(np.median(thick)) - 1) / 2
    for label, (outlines, (x0, x1)) in tops.items():
        centre = float(np.median([k + (t - 1) / 2 if t <= 6 else k + half for k, t in outlines]))
        bar_top = min(k for k, _ in outlines)
        m = point(cal, centre, unc, (0, 0))
        bar = {"mean": [m["value"], m["lo"], m["hi"]]}

        if label in WHISKER_READ:
            mid = int(round((x0 + x1) / 2))
            whisker = [r for r in range(int(tick_y[0]) - 10, int(bar_top)) if black[r, mid - 1:mid + 2].any()]
            _, wr = _runs(whisker)
            stem = wr[-1]                    # the run that ends on the bar
            if bar_top - stem[-1] > 2:
                raise ValueError(f"{label}: whisker does not reach the bar")
            # the cap: black rows at the stem's top, in columns beside the stem
            cap_rows = [r for r in range(stem[0] - 2, stem[0] + 4)
                        if black[r, mid - 6] and black[r, mid + 6]]
            caps, _ = _runs(cap_rows)
            if len(caps) != 1:
                raise ValueError(f"{label}: expected one error bar cap, found {len(caps)}")
            e = point(cal, caps[0], unc, (0, 0))
            bar["error"] = [e["value"], e["lo"], e["hi"]]
        groups[label]["bar"] = bar
    return {"groups": groups}
