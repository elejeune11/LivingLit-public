"""Fig. 6D (main.pdf p. 10): FSTL1 media concentrations (pg/mL) by Luminex, five cultures x three conditions.

Open (white, outlined) bars with SEM error bars and filled dots: black = 24h 21% O2, blue = 1% O2 4h, red = 1% O2 24h;
in each culture cluster the bars run black, blue, red from left to right. Each error bar is one path (top cap, vertical
line, bottom cap), so its upper end is the path's top. Tick labels are outlined glyphs, so the y axis is calibrated from
the five tick lines at the y axis (x = 126.09) with values 0, 5000, ..., 20000 read off the panel.

Most dots are one path with fill and stroke; some are drawn as a fill-only path plus a stroke-only path at the same
centre, which is one dot. Each dot goes to the bar of its colour whose x range (widened by 2.5 pt) holds its centre;
the crop starts below the legend, and dots more than 25 pt above their bar top are not taken.
Only the groups the panel's evidence items compare are returned; 80/20% 24h 21% O2 is returned twice, once per item.
"""
from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate, point

AXIS_X = 126.09
COLOURS = {"n24": (0.03, 0.03, 0.03), "h4": (0.07, 0.41, 0.68), "h24": (0.97, 0.14, 0.22)}
CULTURES = ["cFBs-only", "CMs-only", "80/20%", "70/30%", "50/50%"]
COND_LABEL = {"n24": "24h 21% O2", "h4": "4h 1% O2", "h24": "24h 1% O2"}
# label -> (culture index, condition)
GROUPS = {
    "cFBs-only 24h 21% O2": (0, "n24"),
    "cFBs-only 24h 1% O2": (0, "h24"),
    "CMs-only 24h 21% O2": (1, "n24"),
    "CMs-only 4h 1% O2": (1, "h4"),
    "80/20% 24h 21% O2": (2, "n24"),
    "80/20% 24h 21% O2 (vs 24h 1% O2)": (2, "n24"),
    "80/20% 4h 1% O2": (2, "h4"),
    "80/20% 24h 1% O2": (2, "h24"),
    "70/30% 24h 21% O2": (3, "n24"),
    "70/30% 4h 1% O2": (3, "h4"),
    "50/50% 4h 1% O2": (4, "h4"),
    "50/50% 24h 1% O2": (4, "h24"),
}


def _near(c, rgb, tol=0.03):
    return c is not None and max(abs(a - b) for a, b in zip(c, rgb)) <= tol


def _ticks(fig):
    ys = sorted({round(d["rect"].y0, 3) for d in fig.drawings()
                 if d.get("fill") is None and d["rect"].height < 0.01 and 2.8 < d["rect"].width < 3.5
                 and abs(d["rect"].x1 - AXIS_X) < 0.2}, reverse=True)
    if len(ys) != 5:
        raise ValueError(f"expected 5 y ticks, found {len(ys)}")
    return [(y, 5000.0 * i) for i, y in enumerate(ys)]


def _bars(fig):
    """Outlined bars (stroke-only five-segment paths, about 8 pt wide), left to right: (x0, x1, top)."""
    out = sorted({(round(d["rect"].x0, 3), round(d["rect"].x1, 3), round(d["rect"].y0, 3)) for d in fig.drawings()
                  if d.get("fill") is None and 7.8 < d["rect"].width < 8.2 and d["rect"].height > 5
                  and len(d["items"]) == 5 and all(i[0] == "l" for i in d["items"])})
    if len(out) != 15:
        raise ValueError(f"expected 15 bars, found {len(out)}")
    return out


def _error_top(fig, xc):
    tops = [d["rect"].y0 for d in fig.drawings()
            if d.get("fill") is None and 3.8 < d["rect"].width < 4.2 and abs(0.5 * (d["rect"].x0 + d["rect"].x1) - xc) < 0.2
            and len(d["items"]) == 5 and all(i[0] == "l" for i in d["items"])]
    if len(tops) != 1:
        raise ValueError(f"expected one error-bar path at x={xc:.2f}, found {len(tops)}")
    return tops[0]


def _dots(fig, rgb):
    """Centres of circular dots of one colour (about 3 pt across); a fill-only and a stroke-only path at one centre
    count once."""
    seen = set()
    out = []
    for d in fig.drawings():
        r = d["rect"]
        if not (2.7 < r.width < 3.3 and 2.7 < r.height < 3.3 and {i[0] for i in d["items"]} == {"c"}):
            continue
        if not (_near(d.get("fill"), rgb) or (d.get("fill") is None and _near(d.get("color"), rgb))):
            continue
        c = (round((r.x0 + r.x1) / 2, 2), round((r.y0 + r.y1) / 2, 2))
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def read(fig):
    cal = calibrate(_ticks(fig))
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)
    bars = _bars(fig)
    order = ["n24", "h4", "h24"]
    dots = {k: _dots(fig, rgb) for k, rgb in COLOURS.items()}
    groups = {}
    for label, (cult, cond) in GROUPS.items():
        x0, x1, top = bars[3 * cult + order.index(cond)]
        xc = 0.5 * (x0 + x1)
        mine = sorted((p for p in dots[cond] if x0 - 2.5 <= p[0] <= x1 + 2.5 and p[1] > top - 25),
                      key=lambda p: (p[1], p[0]))
        mean = point(cal, top, unc, (xc, top))
        etop = _error_top(fig, xc)
        err = point(cal, etop, unc, (xc, etop))
        groups[label] = {
            "points": [point(cal, y, unc, (x, y)) for x, y in mine],
            "countable": True,
            "bar": {"mean": [mean["value"], mean["lo"], mean["hi"]], "error": [err["value"], err["lo"], err["hi"]]},
        }
    return {"groups": groups}
