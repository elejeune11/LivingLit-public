"""Fig. 7B (main.pdf p. 9): relative band intensity of four biomarkers, Fabry2_CMs vs Corr_CMs, vector dot plot.

Log2 y axis (0.125-4, printed tick labels). Each of the eight columns (marker x line) has three open circles,
a mean line (6.2 pt wide) and an SD error bar (stem with 3.1 pt caps; legend: "Error bars show SD").
Each circle is one white-filled vector path (some are repeated as a stroke-only path at the same place,
which is not a second marker). The three points per column are taken as the three day-50 lanes of the blot
in Fig. 7A (lanes: 35, 50, 50, 50 per line); the day-35 lane is not plotted (see the ambiguity log).

Calibration: the six y tick-mark lines left of the y axis, matched to the tick labels beside them.
Columns: the eight short x tick-mark lines below the x axis; each marker and bar goes to the nearest one.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

MARKERS = ["SCARB2/LIMP-2", "HSPA2/HSP70-2", "CASQ2", "GBA"]  # top labels, left to right
LINES = ["Fabry2_CMs", "Corr_CMs"]  # x labels within each marker, left to right
LABELS = [f"{m} {ln}" for m in MARKERS for ln in LINES]
WHITE = (1.0, 1.0, 1.0)


def _is_line(d):
    return len(d["items"]) == 1 and d["items"][0][0] == "l"


def read(fig):
    draws = fig.drawings()
    words = fig.words()
    # axes: the long vertical line at the left is the y axis; the long horizontal one at the bottom the x axis
    vlines = [d for d in draws if _is_line(d) and d["rect"].width < 0.01 and d["rect"].height > 40]
    hlines = [d for d in draws if _is_line(d) and d["rect"].height < 0.01 and d["rect"].width > 40]
    yaxis_x = min(d["rect"].x0 for d in vlines)
    xaxis_y = max(d["rect"].y0 for d in hlines)
    top_y = min(d["rect"].y0 for d in hlines)

    # y ticks: short horizontal lines ending at the y axis; value from the numeric word on the same row
    yticks = [d["rect"] for d in draws if _is_line(d) and d["rect"].height < 0.01 and d["rect"].width < 2.5
              and abs(d["rect"].x1 - yaxis_x) < 0.2]
    nums = []
    for x0, y0, x1, y1, t in words:
        try:
            nums.append(((y0 + y1) / 2, float(t), x1))
        except ValueError:
            pass
    marks = []
    for r in yticks:
        y, v, _ = min(nums, key=lambda n: abs(n[0] - r.y0))
        if abs(y - r.y0) > 2:
            raise ValueError(f"no tick label beside tick at y={r.y0}")
        marks.append((r.y0, v))
    if sorted(v for _, v in marks) != [0.125, 0.25, 0.5, 1.0, 2.0, 4.0]:
        raise ValueError(f"unexpected y ticks {marks}")
    cal = calibrate(marks, log=True)
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)

    # x ticks: short vertical lines hanging below the x axis, one per column
    xt = sorted(d["rect"].x0 for d in draws if _is_line(d) and d["rect"].width < 0.01 and d["rect"].height < 2.5
                and abs(d["rect"].y0 - xaxis_y) < 0.2)
    if len(xt) != len(LABELS):
        raise ValueError(f"expected {len(LABELS)} x ticks, found {len(xt)}")
    # check the x labels alternate Fabry2_CMs, Corr_CMs under the ticks
    xl = sorted((w for w in words if w[4] in LINES), key=lambda w: (w[0] + w[2]) / 2)
    if [w[4] for w in xl] != LINES * len(MARKERS):
        raise ValueError(f"x labels not as expected: {[w[4] for w in xl]}")

    def col(x):
        i = min(range(len(xt)), key=lambda k: abs(xt[k] - x))
        if abs(xt[i] - x) > 3.2:
            raise ValueError(f"object at x={x} is not near a column")
        return i

    # markers: white-filled closed curves (circles ~2.2 pt) inside the plot frame
    circles = [d["rect"] for d in draws if d.get("fill") is not None
               and max(abs(a - b) for a, b in zip(d["fill"], WHITE)) < 0.02
               and all(it[0] == "c" for it in d["items"]) and 1.5 < d["rect"].width < 3.0
               and yaxis_x < d["rect"].x0 and top_y < (d["rect"].y0 + d["rect"].y1) / 2 < xaxis_y]
    pts = {i: [] for i in range(len(LABELS))}
    for r in circles:
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        pts[col(cx)].append((cx, cy))

    # bars: mean lines ~6.2 pt wide; error caps ~3.1 pt wide (stroke 0.99 pt)
    means, caps = {}, {i: [] for i in range(len(LABELS))}
    for d in draws:
        r = d["rect"]
        if not _is_line(d) or r.height > 0.01 or not (yaxis_x < r.x0 and r.y0 < xaxis_y - 0.2) or d.get("width", 0) < 0.9:
            continue
        cx = (r.x0 + r.x1) / 2
        if 5.5 < r.width < 7.0:
            i = col(cx)
            if i in means:
                raise ValueError(f"two mean lines in column {i}")
            means[i] = r.y0
        elif 2.5 < r.width < 3.6:
            caps[col(cx)].append(r.y0)

    groups = {}
    for i, label in enumerate(LABELS):
        if len(caps[i]) != 2 or i not in means:
            raise ValueError(f"{label}: mean line or two caps not found")
        upper_y = min(caps[i])  # higher on the page = larger value
        points = [point(cal, y, unc, (x, y)) for x, y in sorted(pts[i], key=lambda p: p[1])]
        m = point(cal, means[i], unc, (xt[i], means[i]))
        e = point(cal, upper_y, unc, (xt[i], upper_y))
        groups[label] = {"points": points, "countable": True,
                         "bar": {"mean": [m["value"], m["lo"], m["hi"]], "error": [e["value"], e["lo"], e["hi"]]}}
    return {"groups": groups}
