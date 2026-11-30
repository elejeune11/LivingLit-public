"""Fig. 1F (2021_Querdel): myofibril alignment (OCF) and cardiomyocyte circularity, bar charts with
one dot per cell, in one embedded raster image (~200 dpi native).

The dots are not read: in the EHT Day 21 bars they pile into a solid cluster over the bar top and the
error bar, and in both 2D Day 21 bars a row of dots sits on the error-bar cap, so no dot can be shown
to stand alone. Only each bar's mean (its top outline) is returned, countable false. The top
outline is located from where the bar's side walls end; where the two walls disagree by more than
1 px (dots swallow one), the value is the lower wall's and the interval spans up to the higher's. The error bars
are not read either: their caps merge with dots, so the cap cannot be told from a dot row.
"""
from __future__ import annotations

from _util import DARK, axis_column, bar_top, bars, calibrate_axis, fill_mask, interval_px, tick_rows

FILL = (205, 203, 203)
# the crop holds both panels; the OCF panel lies left of this x (pt), circularity right of it
SPLIT_PT = 443.0
PANELS = {
    "ocf": {"ticks": [1.0, 0.8, 0.6, 0.4, 0.2, 0.0], "bars": ["2D Day 1", "2D Day 21", "EHT Day 21"]},
    "circ": {"ticks": [1.0, 0.5, 0.0], "bars": ["2D Day 1", "2D Day 21", "EHT Day 21"]},
}
WANTED = {"2D Day 21": "c2d_d21", "EHT Day 21": "eht_d21"}  # the groups the items compare


def read(fig):
    img, scale = fig.render(300)
    split = int(round((SPLIT_PT - fig.crop[0]) * scale))
    out = {}
    for name, (lo, hi) in (("ocf", (0, split)), ("circ", (split, img.shape[1]))):
        sub = img[:, lo:hi]
        dark = sub.astype(int).mean(axis=2) < DARK
        ax = axis_column(dark, 110)
        cal = calibrate_axis(tick_rows(dark, ax), PANELS[name]["ticks"])
        unc = interval_px(cal, scale)
        fill = fill_mask(sub, FILL)
        found = [b for b in bars(fill) if b[0] > ax]
        if len(found) != len(PANELS[name]["bars"]):
            raise ValueError(f"{name}: found {len(found)} bars")
        for label, (c0, c1) in zip(PANELS[name]["bars"], found):
            if label not in WANTED:
                continue
            y, edges, stroke = bar_top(sub, fill, c0, c1)
            span = [y - unc, y + unc]
            if abs(edges[0] - edges[1]) > 1:  # dots swallow a wall: span both walls' estimates
                span = [min(edges) + stroke / 2 - unc, span[1]]
            v = cal.value(y)
            a, b = sorted((cal.value(span[0]), cal.value(span[1])))
            out[f"{name} {WANTED[label]}"] = {"points": [], "countable": False,
                                              "bar": {"mean": [v, min(a, v), max(b, v)]}}
    return {"groups": out}
