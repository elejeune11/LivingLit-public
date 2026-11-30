"""Fig. 5F (main.pdf p. 8): FSTL1 protein expression in fcFBs, ~50 kDa (blue) and ~37 kDa (red) bands.

White bars (outlined) with SEM error bars and filled coloured dots, one bar per band at each condition
(24h 21% O2, 4h 1% O2, 24h 1% O2). Only the 24h 21% O2 and 24h 1% O2 bars are read (the groups items
F5F_fc50_h24_vs_n24 and F5F_fc37_h24_vs_n24 compare). Tick labels are outlined glyphs, so the y axis is
calibrated from the tick lines at the y axis (x = 344.45) with values 0.0, 0.5, ..., 2.0 read off the panel.
Each dot is assigned to the bar of its colour whose x range (widened by one dot width) holds its centre.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

AXIS_X = 344.45
BLUE = (0.078, 0.495, 0.729)  # FSTL1 ~50kDa
RED = (0.982, 0.242, 0.273)   # FSTL1 ~37kDa
# label -> (colour, condition index: 0 = 24h 21% O2, 2 = 24h 1% O2)
GROUPS = {
    "24h 21% O2 ~50kDa": (BLUE, 0),
    "24h 21% O2 ~37kDa": (RED, 0),
    "24h 1% O2 ~50kDa": (BLUE, 2),
    "24h 1% O2 ~37kDa": (RED, 2),
}


def _near(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _ticks(fig):
    ys = sorted({round(d["rect"].y0, 3) for d in fig.drawings()
                 if d.get("fill") is None and d["rect"].height < 0.01 and 2.5 < d["rect"].width < 3.2
                 and abs(d["rect"].x1 - AXIS_X) < 0.2}, reverse=True)
    if len(ys) != 5:
        raise ValueError(f"expected 5 y ticks, found {len(ys)}")
    return [(y, 0.5 * i) for i, y in enumerate(ys)]


def _bars(fig):
    """White filled bar rectangles, left to right: (x0, x1, top)."""
    out = sorted({(round(d["rect"].x0, 3), round(d["rect"].x1, 3), round(d["rect"].y0, 3)) for d in fig.drawings()
                  if _near(d.get("fill"), (1, 1, 1), 0.01) and 8 < d["rect"].width < 9 and d["rect"].height > 5})
    if len(out) != 6:
        raise ValueError(f"expected 6 bars, found {len(out)}")
    return out


def _error_top(fig, xc):
    tops = [d["rect"].y0 for d in fig.drawings()
            if d.get("fill") is None and d["rect"].width < 0.01 and d["rect"].height > 0.5
            and abs(d["rect"].x0 - xc) < 0.2 and abs(d.get("width", 0) - 0.558) < 0.01]
    if len(tops) != 2:
        raise ValueError(f"expected an error bar in two segments at x={xc:.2f}, found {len(tops)}")
    return min(tops)


def _dots(fig, rgb):
    return [((d["rect"].x0 + d["rect"].x1) / 2, (d["rect"].y0 + d["rect"].y1) / 2) for d in fig.drawings()
            if _near(d.get("fill"), rgb) and 2.2 < d["rect"].width < 2.7 and 2.2 < d["rect"].height < 2.7]


def read(fig):
    cal = calibrate(_ticks(fig))
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    bars = _bars(fig)  # order: (cond0 blue, cond0 red, cond1 blue, cond1 red, cond2 blue, cond2 red)
    groups = {}
    for label, (rgb, cond) in GROUPS.items():
        x0, x1, top = bars[2 * cond + (0 if rgb is BLUE else 1)]
        xc = 0.5 * (x0 + x1)
        mine = sorted((p for p in _dots(fig, rgb) if x0 - 2.5 <= p[0] <= x1 + 2.5), key=lambda p: (p[1], p[0]))
        mean = point(cal, top, unc, (xc, top))
        etop = _error_top(fig, xc)
        err = point(cal, etop, unc, (xc, etop))
        groups[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in mine],
            "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "error": [err["value"], err["lo"], err["hi"]]},
        }
    return {"groups": groups}
