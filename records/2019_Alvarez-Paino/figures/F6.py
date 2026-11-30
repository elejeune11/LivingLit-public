"""Fig. 6A and 6C (main.pdf p. 10): bar-and-dot plots per field of view, 8 microparticle groups each.

The figure is one embedded raster image (2700 x 1951 px over 324 x 234 pt, i.e. 600 dpi); it is rendered at 600 dpi.
Markers are black discs (~15 px across) found by opening the dark mask with a 9 px disc, which removes the axes,
SD bars, brackets and bar edges. A group's points are returned only when every marker stands alone (single-marker
blobs, centres at least 16 px apart) and all 15 expected markers (3 wells x 5 fields) are seen; otherwise the group
returns its bar (mean, upper end of the SD bar) only. Panels B and D are box plots (no points) and are not read.
"""
from livinglit.figures.source import dark_mask, point

from _util import (axis_cal, bar_top, cap_row, gray, group_blobs, marker_mask, stand_alone, x_ticks, y_ticks)

DPI = 600
UNC_PT = 0.6 / (300 / 72)  # 0.6 px at 300 dpi
EXPECTED = 15  # five fields of view from each of three wells (methods)
GROUPS = ["SM_U", "SM_Am", "SM_P", "SM_A", "D_U", "D_Am", "D_P", "D_A"]  # x-axis order as printed

# panel layout in the 600 dpi render (px): y-axis column, x-axis row, top of plot, tick strip, printed tick labels
PANELS = {
    "A": dict(yaxis=333, xaxis=719, top=100, tick_cols=(314, 331), labels=[8000, 6000, 4000, 2000, 0]),
    "C": dict(yaxis=355, xaxis=1688, top=1130, tick_cols=(335, 352), labels=[250, 200, 150, 100, 50, 0]),
}

# items per panel and the groups each involves (record.yaml); one label per item and group
ITEMS = {
    "A": {"F6A_SM_A_SM_U": ["SM_A", "SM_U"], "F6A_SM_A_SM_Am": ["SM_A", "SM_Am"], "F6A_SM_A_SM_P": ["SM_A", "SM_P"],
          "F6A_D_U_SM_U": ["D_U", "SM_U"], "F6A_D_A_SM_A": ["D_A", "SM_A"], "F6A_D_A_D_U": ["D_A", "D_U"],
          "F6A_D_A_D_P": ["D_A", "D_P"]},
    "C": {"F6C_SM_Am_SM_U": ["SM_Am", "SM_U"], "F6C_SM_P_SM_U": ["SM_P", "SM_U"], "F6C_SM_A_SM_U": ["SM_A", "SM_U"],
          "F6C_SM_A_SM_Am": ["SM_A", "SM_Am"], "F6C_D_U_SM_U": ["D_U", "SM_U"], "F6C_D_A_SM_A": ["D_A", "SM_A"],
          "F6C_D_A_D_Am": ["D_A", "D_Am"], "F6C_D_P_D_U": ["D_P", "D_U"], "F6C_D_Am_D_U": ["D_Am", "D_U"],
          "F6C_D_A_D_P": ["D_A", "D_P"]},
}


def _interval(cal, pos):
    lo, hi = cal.interval(pos, UNC_PT)
    v = cal.value(pos)
    return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]


def read_panel(fig, img, scale, p):
    g = gray(img)
    dm = dark_mask(img, 110)
    ticks = y_ticks(dm, p["tick_cols"][0], p["tick_cols"][1], p["top"] - 60, p["xaxis"] + 6, 8)
    cal = axis_cal(fig, scale, ticks, p["labels"])
    cents = x_ticks(dm, p["xaxis"] + 4, p["xaxis"] + 14, p["yaxis"] + 5, p["yaxis"] + 1000, 8)
    if len(cents) != len(GROUPS):
        raise ValueError(f"found {len(cents)} category ticks for {len(GROUPS)} groups")
    op = marker_mask(img)
    out = {}
    for gid, c in zip(GROUPS, cents):
        bl = group_blobs(op, c, 55, p["top"], p["xaxis"] + 12)
        countable = len(bl) == EXPECTED and stand_alone(bl, max_area=210, max_side=18, min_gap=16)
        pts = []
        if countable:
            for b in sorted(bl, key=lambda b: (b["y"], b["x"])):
                px, py = fig.to_page(b["x"], b["y"], scale)
                d = point(cal, py, UNC_PT, (px, py))
                d["lo"] -= cal.residual
                d["hi"] += cal.residual
                pts.append(d)
        top = bar_top(g, c, 28, p["top"], p["xaxis"] - 2)
        bar = {"mean": _interval(cal, fig.to_page(0, top, scale)[1])}
        cap = cap_row(g, c, top, 10)
        if cap is not None:
            bar["error"] = _interval(cal, fig.to_page(0, cap, scale)[1])
        out[gid] = {"points": pts, "countable": countable, "bar": bar, "seen": len(bl)}
    return out


def read(fig):
    img, scale = fig.render(DPI)
    groups = {}
    for panel, p in PANELS.items():
        res = read_panel(fig, img, scale, p)
        for item, gids in ITEMS[panel].items():
            for gid in gids:
                r = res[gid]
                groups[f"{item}__{gid}"] = {"points": r["points"], "countable": r["countable"], "bar": r["bar"]}
    return {"groups": groups}


if __name__ == "__main__":  # a summary per panel group, for the reader
    import sys
    from livinglit.figures.source import FigureSource
    fig = FigureSource(sys.argv[1], 10, (150.463, 69.165, 474.463, 303.25))
    img, scale = fig.render(DPI)
    for panel, p in PANELS.items():
        for gid, r in read_panel(fig, img, scale, p).items():
            vals = [q["value"] for q in r["points"]]
            m = sum(vals) / len(vals) if vals else None
            print(panel, gid, "seen", r["seen"], "countable", r["countable"], "pt mean", m and round(m, 1),
                  "bar", [round(v, 1) for v in r["bar"]["mean"]], "err", r["bar"].get("error") and round(r["bar"]["error"][0], 1))
    fig.close()
