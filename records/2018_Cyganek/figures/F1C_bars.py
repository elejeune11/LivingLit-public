"""Fig. 1C (2018_Cyganek): semiquantitative RT-PCR, relative expression, control (blue) and +RA (red), d0–d14.

Raster panel (embedded image, ~300 dpi). Individual markers (open squares, circles, triangles per iPSC line) are
plotted, but in every group they overlap one another, pile up on the x axis at 0, or sit under the black mean and
SEM lines, so no group's markers all stand alone: points are not read (countable: false). The mean and SEM are drawn
in black and are separated from the coloured markers by colour; each is read here.

Panel C stacks five panels (WNT3A, WNT8A, LEF1, HOXA1, RARB) sharing one y axis column. Each panel's x axis is found
as a long black row; its y ticks (0, 0.2, ..., 1 from the bottom, as labelled) are the short black runs left of the
y axis. Each error-bar structure is a black connected component with a vertical line and a mean line; the mean is the
centre of the widest rows, the upper end of the error bar is the centre of the topmost rows (the top cap).
"""
import numpy as np

from livinglit.figures.source import blobs, calibrate, RASTER_UNCERTAINTY_PX_300DPI

DPI = 300
TICK_VALUES = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]  # as labelled on every panel, bottom to top
GENES = ["WNT3A", "WNT8A", "LEF1", "HOXA1", "RARB"]  # top to bottom
# slots left to right (component centres, px at 300 dpi in the crop): control then +RA at d0, d2, d4, d6, d10, d14
SLOT_X = [180.5, 216.0, 263.4, 298.8, 346.0, 381.5, 428.8, 464.2, 511.5, 546.9, 594.2, 629.8]
SLOT_NAMES = [f"{c} {d}" for d in ("d0", "d2", "d4", "d6", "d10", "d14") for c in ("ctrl", "RA")]
WANTED = {  # gene -> slots read for the record's items
    "WNT3A": SLOT_NAMES,
    "WNT8A": SLOT_NAMES,
    "HOXA1": [s for s in SLOT_NAMES if s.startswith("ctrl")],
}


def _black(img):
    a = img.astype(int)
    return (a.max(axis=2) < 110) & ((a.max(axis=2) - a.min(axis=2)) < 40)


def _weight(img, blk):
    """Darkness of black (grey, unsaturated) pixels only; coloured marker pixels weigh nothing."""
    a = img.astype(float)
    grey = (a.max(axis=2) - a.min(axis=2)) < 40
    return np.where(grey, 255.0 - a.mean(axis=2), 0.0)


def _centre(w, rows, cols):
    """Darkness-weighted row centre (pixel centres at i + 0.5) over rows and cols."""
    sub = w[np.ix_(rows, cols)].sum(axis=1)
    return float((sub * (np.array(rows) + 0.5)).sum() / sub.sum())


def _runs(idx):
    out, cur = [], [idx[0]]
    for i in idx[1:]:
        if i == cur[-1] + 1:
            cur.append(i)
        else:
            out.append(cur)
            cur = [i]
    out.append(cur)
    return out


def read(fig):
    img, scale = fig.render(DPI)
    blk = _black(img)
    w = _weight(img, blk)
    H, W = blk.shape
    # y axis: the long vertical black line at the left of every panel
    col_sum = blk.sum(axis=0)
    yax = [c for c in range(W) if col_sum[c] > 0.5 * H]
    yax_x0, yax_x1 = min(yax), max(yax)
    # x axes: long black rows
    row_sum = blk.sum(axis=1)
    axes = _runs([r for r in range(H) if row_sum[r] > 300])
    if len(axes) != len(GENES):
        raise ValueError(f"expected {len(GENES)} x axes, found {len(axes)}")
    unc_px = RASTER_UNCERTAINTY_PX_300DPI * scale / (300 / 72)
    groups = {}
    for gene, ax_rows in zip(GENES, axes):
        if gene not in WANTED:
            continue
        ax_top = ax_rows[0]
        # ticks: rows black across the short span left of the y axis, above and including the x axis
        tcols = list(range(yax_x0 - 8, yax_x0))
        trow = [r for r in range(ax_top - 230, ax_rows[-1] + 1) if blk[r, yax_x0 - 8:yax_x0].all()]
        ticks = [_centre(w, list(range(t[0] - 1, t[-1] + 2)), tcols) for t in _runs(trow)]
        ticks = sorted(ticks, reverse=True)  # bottom (0) first
        if len(ticks) != len(TICK_VALUES):
            raise ValueError(f"{gene}: expected {len(TICK_VALUES)} ticks, found {len(ticks)}")
        cal_px = calibrate(list(zip(ticks, TICK_VALUES)))
        res_px = cal_px.residual / abs(cal_px.slope)
        # calibration in page points, so readings carry page positions
        cal = calibrate([(fig.to_page(0, t, scale)[1], v) for t, v in zip(ticks, TICK_VALUES)])
        u = (unc_px + res_px) / scale  # pt
        top = int(ticks[-1]) - 25
        x0 = yax_x1 + 3
        sub = blk[top:ax_top, x0:]
        comps = blobs(sub, min_area=20)
        found = {}
        for k, sx in enumerate(SLOT_X):
            # widths over the slot window, so a mean line broken by an overprinted marker still counts whole
            win = list(range(int(sx) - 17, int(sx) + 18))

            def span(b):
                bx, by, bw, bh = b["box"]
                rows = list(range(by + top, by + top + bh))
                return rows, [int(blk[r, win[0]:win[-1] + 1].sum()) for r in rows]

            # error-bar components in this slot: a row as wide as a mean line (excludes significance lines, text)
            near = [b for b in comps if abs(b["x"] + x0 - sx) <= 8 and max(span(b)[1]) >= 22]
            if not near:
                continue
            b = max(near, key=lambda b: b["area"])  # the component holding the vertical line and mean line
            rows, widths = span(b)
            vx = int(round(b["x"] + x0))
            # mean line: the widest rows; centred on columns away from the vertical line
            mrun = _runs([r for r, wd in zip(rows, widths) if wd >= 22])
            if len(mrun) != 1:
                raise ValueError(f"{gene} {SLOT_NAMES[k]}: mean line not one run")
            mrun = mrun[0]
            wd_of = dict(zip(rows, widths))

            def free(r):
                """A row next to a line that holds no other line (cap, mean line or axis), used for its edge."""
                return r < ax_top and wd_of.get(r, 0) <= 3

            # mean line centred on its columns past the cap ends (caps are narrower), away from the vertical line
            side = [c for c in win if abs(c - vx) > 8 and any(blk[r, c] for r in mrun)]
            m_y = _centre(w, [r for r in range(mrun[0] - 1, mrun[-1] + 2) if r in mrun or free(r)], side)
            # upper end of the error bar: the topmost rows wider than the vertical line (the top cap), above the mean
            cap = [rows[0]]
            for r, wd in zip(rows[1:], widths[1:]):
                if wd > 3 and r == cap[-1] + 1 and r < mrun[0]:
                    cap.append(r)
                else:
                    break
            if cap[0] >= mrun[0]:
                raise ValueError(f"{gene} {SLOT_NAMES[k]}: no error bar above the mean")
            ccols = [c for c in win if abs(c - vx) > 2 and blk[cap[0], c]] or [c for c in win if blk[cap[0], c]]
            e_y = _centre(w, [r for r in range(cap[0] - 1, cap[-1] + 2) if r in cap or free(r)], ccols)
            # a 2-px line showing one row (the other overprinted by a marker) is centred up to 0.5 px off
            um = u + (0.5 / scale if len(mrun) < 2 else 0.0)
            ue = u + (0.5 / scale if len(cap) < 2 else 0.0)
            pm = fig.to_page(vx + 0.5, m_y, scale)
            pe = fig.to_page(vx + 0.5, e_y, scale)
            mv = cal.value(pm[1]); mlo, mhi = cal.interval(pm[1], um)
            ev = cal.value(pe[1]); elo, ehi = cal.interval(pe[1], ue)
            found[SLOT_NAMES[k]] = {"points": [], "countable": False,
                                    "bar": {"mean": [mv, min(mlo, mv), max(mhi, mv)],
                                            "error": [ev, min(elo, ev), max(ehi, ev)]}}
        for s in WANTED[gene]:
            if s not in found:
                raise ValueError(f"{gene}: no error bar found for {s}")
            groups[f"{gene} {s}"] = found[s]
    return {"groups": groups}
