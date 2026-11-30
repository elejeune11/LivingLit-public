"""Fig. 2G of 2022_Chen: cell area (μm2) after 24 hours and 7 days on TCPS, random and aligned scaffolds.

Raster panel (the whole of Fig. 2 is one embedded image, ~450 dpi native). Boxes show mean ± SE (n = 6),
black hatched = 24 hours, blue open = 7 days, with individual diamonds beside the mean line.
In every group some diamonds overlap each other or the box outline, so no group's markers all stand
alone: points are not returned (countable: false); each group gives its box only: the middle line
(mean) and the top edge (mean + SE, the upper end of the error).
"""
import numpy as np

from livinglit.figures.source import Calibration, calibrate, colour_mask, dark_mask

DPI = 600
# y-axis tick labels as printed, top to bottom
TICK_VALUES = [2000, 1500, 1000, 500, 0]
# group label -> (approximate marker column centre in render px, colour of the box)
GROUPS = {
    "tcps_d1": (269, "black"), "tcps_d7": (452, "blue"),
    "rnd_d1": (635, "black"), "rnd_d7": (818, "blue"),
    "aln_d1": (1001, "black"), "aln_d7": (1185, "blue"),
}
UNC_PX = 0.6 * DPI / 300  # raster uncertainty at this render


def _runs(idx):
    """Centres of runs of consecutive indices."""
    out, start = [], None
    for i, v in enumerate(idx):
        if start is None:
            start = v
        if i == len(idx) - 1 or idx[i + 1] != v + 1:
            out.append((start + v) / 2)
            start = None
    return out


def _calibration(img) -> Calibration:
    d = dark_mask(img, 110)
    axis_col = int(np.argmax(d.sum(0)[:400]))
    tick_rows = _runs(list(np.where(d[:, axis_col - 18:axis_col - 3].sum(1) >= 10)[0]))
    if len(tick_rows) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} major ticks, found {len(tick_rows)}")
    return calibrate(list(zip(tick_rows, TICK_VALUES)))


def _box_lines(mask, centre, top_row):
    """Rows of the horizontal box lines in the marker-free columns left of the marker column."""
    cols = mask[:, centre - 46:centre - 15]
    full = np.where(cols.mean(1) >= 0.9)[0]
    full = full[full > top_row]
    return _runs(list(full))[:3]  # box top, mean, box bottom (legend boxes lie lower in the aligned column)


def read(fig):
    img, s = fig.render(DPI)
    cal = _calibration(img)
    top_row = (1600 - cal.intercept) / cal.slope  # below the significance brackets
    masks = {"black": dark_mask(img, 90), "blue": colour_mask(img, (0, 0, 255), 90)}
    groups = {}
    for label, (cx, colour) in GROUPS.items():
        lines = _box_lines(masks[colour], cx, top_row)
        if len(lines) != 3:
            raise ValueError(f"{label}: expected 3 box lines, found {len(lines)}")
        top, mid, _bottom = lines

        def iv(row):
            v = cal.value(row)
            lo, hi = cal.interval(row, UNC_PX)
            return [v, min(lo, v) - cal.residual, max(hi, v) + cal.residual]

        groups[label] = {"points": [], "countable": False, "bar": {"mean": iv(mid), "error": iv(top)}}
    return {"groups": groups}
