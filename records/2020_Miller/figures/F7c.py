"""Fig. 7c (journal_version.pdf p. 11): transverse conduction velocity CV_T (m/s), Control vs DOX (50 μM).

Raster panel. Control is a box plot (q1, median, q3, whisker caps) with its dots drawn over the box and
whisker lines; DOX is drawn in red in the same style, with q1, median and q3 merged into one thick band
(the band is ~8 px thick at 300 dpi against ~5 px for every single line, and its caps have the same width
as Control's), and only 3 dots visible for n = 7. No dot stands alone (each touches a box, whisker or cap
line, and DOX dots overlap), so no point is returned and both groups are `countable: False`; the script
returns the box-plot lines only.

Axis: y tick marks are the short horizontal strokes left of the y axis, labelled 0.3, 0.2, 0.1, 0.0 from
top to bottom (the labels are raster text, read from the figure). Each line's centre is the ink-weighted
centroid of its rows on columns clear of dots and vertical lines. Interval: 0.6 px at 300 dpi plus the
calibration misfit.
"""
import numpy as np

from livinglit.figures.source import RASTER_UNCERTAINTY_PX_300DPI, calibrate, dark_mask

DPI = 300
TICK_VALUES = [0.3, 0.2, 0.1, 0.0]  # top to bottom, as printed


def _runs(flags):
    out, start = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def _centre(ink, r0, r1):
    """Ink-weighted row centroid of a line between rows r0..r1 (with a 3-row margin)."""
    lo, hi = max(r0 - 3, 0), min(r1 + 3, len(ink) - 1)
    rows = np.arange(lo, hi + 1)
    w = ink[lo:hi + 1]
    w = np.where(w >= 0.5 * w.max(), w, 0.0)
    return float((rows * w).sum() / w.sum())


def _edges(ink, r0, r1):
    """Half-maximum top and bottom edges (sub-pixel) of a band between rows r0..r1."""
    half = 0.5 * ink[r0:r1 + 1].max()
    top = r0 - 1 + (half - ink[r0 - 1]) / (ink[r0] - ink[r0 - 1]) if ink[r0 - 1] < half else float(r0)
    bot = r1 + (ink[r1] - half) / (ink[r1] - ink[r1 + 1]) if ink[r1 + 1] < half else float(r1)
    return float(top), float(bot)


def _lines(mask, ink_img, c0, c1, min_count):
    """Horizontal lines in columns c0..c1: (row0, row1, x0, x1, ink profile on clear columns)."""
    sub = mask[:, c0:c1 + 1]
    out = []
    for r0, r1 in _runs(sub.sum(1) >= min_count):
        core = sub[(r0 + r1) // 2]
        xs = np.nonzero(core)[0] + c0
        x0, x1 = int(xs.min()), int(xs.max())
        cols = slice(x0 + 8, x0 + 20)  # past the box's side line, left of every dot
        out.append((r0, r1, x0, x1, ink_img[:, cols].mean(1)))
    return out


def read(fig):
    img, scale = fig.render(DPI)
    u = RASTER_UNCERTAINTY_PX_300DPI * DPI / 300
    ink_img = 255.0 - img.min(axis=2).astype(float)
    dark = dark_mask(img, 100)
    rgb = img.astype(int)
    red = (rgb[:, :, 0] > 150) & (rgb[:, :, 1] < 110) & (rgb[:, :, 2] < 110)
    h, w = dark.shape

    # y axis: the one vertical line that is neither panel-frame edge (those run the full crop height)
    colsum = dark.sum(0)
    axis_cols = [c for c in range(w) if 0.4 * h < colsum[c] < 0.9 * h]
    ax0, ax1 = min(axis_cols), max(axis_cols)

    # tick marks: short strokes just left of the axis; drop the frame's top edge (a full-width row)
    tick_prof = dark[:, ax0 - 9:ax0 - 1].sum(1) >= 6
    rowsum = dark.sum(1)
    ticks = [(a, b) for a, b in _runs(tick_prof) if rowsum[a:b + 1].max() < 0.9 * w]
    if len(ticks) != len(TICK_VALUES):
        raise ValueError(f"expected {len(TICK_VALUES)} tick marks, found {len(ticks)}")
    tick_ink = ink_img[:, ax0 - 9:ax0 - 1].mean(1)
    tick_pos = [_centre(tick_ink, a, b) for a, b in ticks]
    cal = calibrate(list(zip(tick_pos, TICK_VALUES)))
    x_axis_row = ticks[-1][1]

    def val(pos, lo_pos=None, hi_pos=None):
        lo_pos = pos if lo_pos is None else lo_pos
        hi_pos = pos if hi_pos is None else hi_pos
        v = cal.value(pos)
        a, b = cal.interval(lo_pos, u)
        c, d = cal.interval(hi_pos, u)
        lo, hi = min(a, b, c, d, v) - cal.residual, max(a, b, c, d, v) + cal.residual
        return [v, lo, hi]

    red_cols = np.nonzero(red[:x_axis_row].any(0))[0]
    r0c = int(red_cols.min())
    above_axis = np.zeros_like(dark)
    above_axis[ticks[0][0] - 10:x_axis_row - 3] = True  # plot area only: not the frame, not the x axis

    # Control: black lines between the axis and the red group
    ctrl = _lines(dark & ~red & above_axis, ink_img, ax1 + 3, r0c - 10, 50)
    ctrl_box = [l for l in ctrl if l[3] - l[2] >= 100]
    ctrl_cap = [l for l in ctrl if 50 <= l[3] - l[2] < 100]
    if len(ctrl_box) != 3 or len(ctrl_cap) != 2:
        raise ValueError(f"Control: expected 3 box lines and 2 caps, found {len(ctrl_box)} and {len(ctrl_cap)}")
    q3, med, q1 = [_centre(l[4], l[0], l[1]) for l in ctrl_box]
    wh, wl = [_centre(l[4], l[0], l[1]) for l in ctrl_cap]
    control = {"points": [], "countable": False,
               "bar": {"median": val(med), "q1": val(q1), "q3": val(q3),
                       "whisker_lo": val(wl), "whisker_hi": val(wh)}}

    # DOX: red lines; the box is one band (q3 on top, q1 at the bottom, median inside)
    dox = _lines(red & above_axis, ink_img, r0c, w - 10, 50)
    dox_box = [l for l in dox if l[3] - l[2] >= 100]
    dox_cap = [l for l in dox if 50 <= l[3] - l[2] < 100]
    if len(dox_box) != 1 or len(dox_cap) != 2:
        raise ValueError(f"DOX: expected 1 box band and 2 caps, found {len(dox_box)} and {len(dox_cap)}")
    b = dox_box[0]
    top, bot = _edges(b[4], b[0], b[1])
    # half-thickness of a single line, from Control's median line
    m = ctrl_box[1]
    mt, mb = _edges(m[4], m[0], m[1])
    half_t = (mb - mt) / 2
    q3_pos, q1_pos, mid = top + half_t, bot - half_t, (top + bot) / 2
    dwh, dwl = [_centre(l[4], l[0], l[1]) for l in dox_cap]
    doxg = {"points": [], "countable": False,
            "bar": {"median": val(mid, q3_pos, q1_pos), "q3": val(q3_pos, top, mid), "q1": val(q1_pos, mid, bot),
                    "whisker_lo": val(dwl), "whisker_hi": val(dwh)}}
    return {"groups": {"Control": control, "DOX": doxg}}
