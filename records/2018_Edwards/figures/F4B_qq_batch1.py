"""Fig. 4B, batch 1: the Q-Q plot insets of APD30 (left) and APD80 (right), main.pdf p. 6 (printed p. 527).

Each inset plots one open circle per electrode mean of the batch (sample quantile on the y axis, in ms,
against the normal quantile); the y value of each circle is the electrode mean. The batch-1 histograms
themselves are binned, so only the Q-Q circles give individual points. Batches 2 and 3 have Q-Q insets
with no tick labels and are not read (see ambiguity log).

Calibration: each inset's y axis carries short tick lines every 100 ms; the end labels are "0" and
"600" (APD30) or "0" and "700" (APD80). Tick values follow from the labelled bottom tick (0) and the
tick spacing. For APD80 the "700" label sits at the frame top, but the frame extends past the last tick
(as in the batch-1 APD80 histogram, whose x axis runs to 750 with "700" on the last tick), so 700 is
taken as the last tick; the script checks that the number of ticks equals 700/100 + 1.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

# inset frames (page pt): x0, top, x1, bottom; top label value
INSETS = {
    "APD30 batch 1": ((244.0, 445.0, 280.5, 471.0), 600.0),
    "APD80 batch 1": ((451.0, 445.0, 487.7, 471.0), 700.0),
}
STEP = 100.0  # ms between y ticks


def _inside(r, box, pad=0.05):
    return r.x0 >= box[0] - pad and r.x1 <= box[2] + pad and r.y0 >= box[1] - pad and r.y1 <= box[3] + pad


def read(fig):
    drawings = fig.drawings()
    words = fig.words()
    out = {}
    for label, (box, top_value) in INSETS.items():
        x_axis = box[0] + 0.16  # the y-axis line of the inset frame
        # y ticks: short horizontal stroked lines starting on the y axis
        ticks = sorted({round(d["rect"].y0, 3) for d in drawings
                        if d["type"] == "s" and len(d["items"]) == 1 and d["items"][0][0] == "l"
                        and abs(d["rect"].x0 - x_axis) < 0.3 and 0.2 < d["rect"].width < 0.6
                        and d["rect"].height == 0 and _inside(d["rect"], box)}, reverse=True)
        n_ticks = int(round(top_value / STEP)) + 1
        if len(ticks) != n_ticks:
            raise ValueError(f"{label}: {len(ticks)} y ticks, expected {n_ticks}")
        # the end labels are printed left of the axis: "0" at the bottom, top_value at the top
        left = [(w, float(w[4])) for w in words if w[4] in ("0", f"{top_value:.0f}")
                and box[0] - 20 < w[2] <= box[0] + 0.5 and box[1] - 6 < w[1] < box[3] + 6]
        assert {v for _, v in left} == {0.0, top_value}, f"{label}: end labels not found"
        bottom_label = [w for w, v in left if v == 0.0][0]
        assert abs((bottom_label[1] + bottom_label[3]) / 2 - ticks[0]) < 1.5, f"{label}: '0' not at bottom tick"
        cal = calibrate([(y, i * STEP) for i, y in enumerate(ticks)])
        unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
        # markers: open circles drawn as four Bezier curves, stroked, inside the inset frame
        circles = [d["rect"] for d in drawings
                   if d["type"] == "s" and [it[0] for it in d["items"]] == ["c"] * 4
                   and d["rect"].width < 0.6 and _inside(d["rect"], box)]
        pts = []
        for r in sorted(circles, key=lambda r: (r.x0 + r.x1)):
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            pts.append(point(cal, cy, unc, (cx, cy)))
        out[label] = {"points": pts, "countable": True}
    return {"groups": out}
