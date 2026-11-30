"""Helpers for 2018_Quach Fig. 5 (vector, main.pdf p. 6) and Fig. S8 (raster, mmc1.pdf p. 11).

Fig. 5 C/E: per-cell EDC (orange) and ODC (green) dots are filled paths, split into pieces by the publisher's
transparency flattening (pieces of a dot differ in colour where they lie over a yellow band or under the other
dot); the pieces of one dot are joined by cell column and their union box gives the centre. Control values are
gray "_" text glyphs (R pch "_"); their value is the centre of the glyph's ink, measured on a 600 dpi render of
the glyph box (checked: the 16 control pre-stimulation potentials of panel A read this way average -65.0 mV,
Table S1 prints -64.9 ± 2.5). Fig. 5 D/F: bar tops and the upper caps of the SEM error bars.

Fig. S8: an embedded raster image. Dots are colour blobs, controls gray dash blobs; tick labels are part of the
image, so each script passes the printed tick values (bottom to top) and the tick marks are found as pixels.
"""
from __future__ import annotations

import numpy as np

from livinglit.figures.source import blobs, calibrate, colour_mask, point

VEC_UNC = 0.5          # pt
RASTER_UNC = 0.6       # px at 300 dpi
DPI = 300

GREY_GLYPH = (131, 131, 131)   # Fig. 5 control glyph ink, RGB 0-255


def _widen(p: dict, res: float) -> dict:
    p["lo"] -= res
    p["hi"] += res
    return p


# ------------------------------------------------------------------ vector (Fig. 5)
def _is_orange(f):
    return f is not None and f[0] > 0.9 and 0.55 < f[1] < 0.75 and f[2] < 0.5


def _is_green(f):
    return f is not None and f[0] < 0.5 and f[1] > 0.8 and f[2] < 0.52


def _is_blend(f):  # green drawn over orange
    return _is_green(f) and f[2] < 0.36


def vector_ticks(fig, label_x: tuple[float, float]) -> list[tuple[float, float]]:
    """(tick line y, printed value): numeric words between label_x, each matched to the short black tick to its right."""
    ticks = [d["rect"] for d in fig.drawings()
             if d.get("fill") == (0.0, 0.0, 0.0) and d["rect"].height < 0.6 and 0.8 < d["rect"].width < 1.6]
    out = []
    for x0, y0, x1, y1, t in fig.words():
        if not (label_x[0] <= x0 and x1 <= label_x[1]):
            continue
        try:
            v = float(t.replace("−", "-"))
        except ValueError:
            continue
        yc = (y0 + y1) / 2
        near = [r for r in ticks if 0 <= r.x0 - x1 < 3 and abs((r.y0 + r.y1) / 2 - yc) < 2.5]
        if len(near) != 1:
            raise ValueError(f"tick label {t} at y {yc:.1f}: {len(near)} tick marks beside it")
        out.append(((near[0].y0 + near[0].y1) / 2, v))
    if len(out) < 3:
        raise ValueError(f"only {len(out)} y ticks found")
    return sorted(out)


def cell_columns(fig, row_y: tuple[float, float], x_max: float) -> dict[int, float]:
    """Cell number -> x centre, from the integer labels under the strip plot."""
    out = {}
    for x0, y0, x1, y1, t in fig.words():
        if row_y[0] <= y0 and y1 <= row_y[1] and x1 <= x_max and t.isdigit():
            out[int(t)] = (x0 + x1) / 2
    return out


def vector_dots(fig, cal, cells: dict[int, float], box, which: str) -> list[dict]:
    """One point per cell column for 'orange' or 'green' dots, from the union box of the dot's flattened pieces."""
    own = _is_orange if which == "orange" else _is_green
    pieces: dict[int, list] = {}
    for d in fig.drawings():
        r, f = d["rect"], d.get("fill")
        if not (box[0] <= r.x0 and r.x1 <= box[2] and box[1] <= r.y0 and r.y1 <= box[3]):
            continue
        if r.width > 3 or r.height > 3 or not (own(f) or _is_blend(f)):
            continue
        cx = (r.x0 + r.x1) / 2
        cell = min(cells, key=lambda c: abs(cells[c] - cx))
        if abs(cells[cell] - cx) > 6:
            raise ValueError(f"{which} piece at x {cx:.1f} is not in a cell column")
        pieces.setdefault(cell, []).append((r, own(f)))
    pts = []
    for cell in sorted(pieces):
        rs = [r for r, mine in pieces[cell]]
        if not any(mine for r, mine in pieces[cell]):
            continue  # only blend pieces: no dot of this colour here
        y0, y1 = min(r.y0 for r in rs), max(r.y1 for r in rs)
        x0, x1 = min(r.x0 for r in rs), max(r.x1 for r in rs)
        if not (2.4 < y1 - y0 < 2.8 and x1 - x0 < 2.8):
            raise ValueError(f"{which} dot of cell {cell}: union box {x1 - x0:.2f} x {y1 - y0:.2f} pt, not one dot")
        yc = (y0 + y1) / 2
        pts.append(_widen(point(cal, yc, VEC_UNC, ((x0 + x1) / 2, yc)), cal.residual))
    return pts


def glyph_controls(fig, cal, box) -> list[dict]:
    """Control values: centre of the ink of each gray '_' glyph inside box, by cell order (x)."""
    import pymupdf
    pts = []
    for tr in fig.page.get_texttrace():
        for ch in tr["chars"]:
            if chr(ch[0]) != "_":
                continue
            b = pymupdf.Rect(ch[3])
            cx = (b.x0 + b.x1) / 2
            if not (box[0] <= cx <= box[2] and box[1] <= b.y0 and b.y1 <= box[3] + 6):
                continue
            pix = fig.page.get_pixmap(clip=b, dpi=600)
            a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
            m = colour_mask(a, GREY_GLYPH, 25)
            rows = np.nonzero(m.any(axis=1))[0]
            if len(rows) == 0:
                raise ValueError(f"no ink in '_' glyph at x {cx:.1f}")
            yc = b.y0 + (rows.min() + rows.max() + 1) / 2 / (600 / 72)
            pts.append((cx, yc))
    # a glyph may be listed twice in the text layer (same position): keep one
    uniq = []
    for cx, yc in sorted(pts):
        if not any(abs(cx - u[0]) < 0.2 and abs(yc - u[1]) < 0.2 for u in uniq):
            uniq.append((cx, yc))
    return [_widen(point(cal, yc, VEC_UNC, (cx, yc)), cal.residual) for cx, yc in uniq]


def vector_bars(fig, cal, box) -> dict[tuple[str, str], dict]:
    """(frequency label, 'control'|'EDC'|'ODC') -> {mean, error} from bar tops and SEM caps inside box."""
    hz = [w for w in fig.words() if w[4] == "Hz" and box[0] <= w[0] <= box[2] and box[1] <= w[1] <= box[3]]
    labels = []
    for w in hz:
        prev = [v for v in fig.words() if abs(v[1] - w[1]) < 1 and 0 <= w[0] - v[2] < 4]
        labels.append((prev[0][4], (prev[0][0] + w[2]) / 2))
    bars, errs = [], []
    for d in fig.drawings():
        r, f = d["rect"], d.get("fill")
        if not (box[0] <= r.x0 and r.x1 <= box[2] and box[1] <= r.y0 and r.y1 <= box[3]) or f is None:
            continue
        if r.width > 10 and r.height > 3:
            kind = ("control" if abs(f[0] - f[1]) < 0.02 and abs(f[1] - f[2]) < 0.02 else
                    "EDC" if _is_orange(f) else "ODC" if _is_green(f) else None)
            if kind is None:
                raise ValueError(f"bar of unknown colour {f}")
            bars.append((kind, r))
        elif f == (0.0, 0.0, 0.0) and r.width < 0.5 and r.height > 1 and r.x0 > box[0] + 8:
            errs.append(r)
    out = {}
    for kind, r in bars:
        cx = (r.x0 + r.x1) / 2
        freq = min(labels, key=lambda l: abs(l[1] - cx))[0]
        e = [s for s in errs if r.x0 < (s.x0 + s.x1) / 2 < r.x1]
        if len(e) != 1:
            raise ValueError(f"bar {freq} {kind}: {len(e)} error bars")
        mean = point(cal, r.y0, VEC_UNC, (cx, r.y0))
        top = point(cal, e[0].y0, VEC_UNC, (cx, e[0].y0))
        if (freq, kind) in out:
            raise ValueError(f"two bars for {freq} {kind}")
        out[(freq, kind)] = {"mean": [mean["value"], mean["lo"] - cal.residual, mean["hi"] + cal.residual],
                             "error": [top["value"], top["lo"] - cal.residual, top["hi"] + cal.residual]}
    return out


FREQ_SUFFIX = {"0.5": "05", "1": "1", "2": "2"}
KIND_PREFIX = {"control": "c", "EDC": "e", "ODC": "o"}


def fig5_groups(fig, label_x, bar_label_x, cell_row, strip_x, bar_x) -> dict:
    """Points of the 2 Hz strip plot (c2, e2, o2) and the bars of all three frequencies (c05 ... o2)."""
    top, bottom = fig.crop[1], fig.crop[3]
    cal = calibrate(vector_ticks(fig, label_x))
    cells = cell_columns(fig, cell_row, strip_x[1])
    box = (strip_x[0], top, strip_x[1], cell_row[0] - 3)
    groups = {
        "c2": {"points": glyph_controls(fig, cal, box), "countable": True},
        "e2": {"points": vector_dots(fig, cal, cells, box, "orange"), "countable": True},
        "o2": {"points": vector_dots(fig, cal, cells, box, "green"), "countable": True},
    }
    calb = calibrate(vector_ticks(fig, bar_label_x))
    for (freq, kind), bar in vector_bars(fig, calb, (bar_x[0], top, bar_x[1], bottom)).items():
        label = KIND_PREFIX[kind] + FREQ_SUFFIX[freq]
        groups.setdefault(label, {"points": [], "countable": True})["bar"] = bar
    return groups


# ------------------------------------------------------------------ raster (Fig. S8)
ORANGE = (252, 170, 85)
GREEN = (50, 235, 105)
GREY_DASH = (129, 129, 129)


def raster_panel(fig, tick_values: list[float]) -> dict:
    """Read one S8 strip-plot panel: {'control'|'EDC'|'ODC': [points by x]} plus a countable flag per group.

    tick_values are the printed y tick labels, bottom to top (they are part of the image)."""
    img, scale = fig.render(DPI)
    dark = img.astype(int).max(axis=2) < 90
    xa = int(np.argmax(dark.sum(axis=0)))          # y axis line (column)
    ya = int(np.argmax(dark.sum(axis=1)))          # x axis line (row)
    xs = np.nonzero(dark[ya])[0]
    x_end = int(xs.max())
    y_top = int(np.nonzero(dark[:, xa])[0].min())  # top of the y axis line
    # tick marks: 4-px dark runs just left of the y axis; centre = darkness-weighted row
    ink = 255 - img.astype(float).mean(axis=2)[:, xa - 4:xa].mean(axis=1)
    ink = ink - np.median(ink[y_top:ya])   # the axis line's anti-aliasing can shade these columns
    rows = np.nonzero(ink > 40)[0]
    rows = rows[(rows > y_top - 3) & (rows < ya - 3)]
    groups_ = np.split(rows, np.nonzero(np.diff(rows) > 1)[0] + 1) if len(rows) else []
    tick_rows = sorted(float((g * ink[g]).sum() / ink[g].sum()) for g in groups_ if len(g))
    if len(tick_rows) != len(tick_values):
        raise ValueError(f"{len(tick_rows)} tick marks for {len(tick_values)} printed values")
    cal = calibrate([(r, v) for r, v in zip(sorted(tick_rows, reverse=True), tick_values)])

    def inside(m):
        m = m.copy()
        m[:, : xa + 3] = False
        m[:, x_end + 1:] = False
        m[ya - 2:, :] = False
        m[:y_top, :] = False
        return m

    out = {}
    for kind, rgb, tol in (("EDC", ORANGE, 45), ("ODC", GREEN, 45)):
        bl = blobs(inside(colour_mask(img, rgb, tol)), min_area=30)
        diam = float(np.median([max(b["box"][2], b["box"][3]) for b in bl]))
        pts, countable = [], True
        for b in sorted(bl, key=lambda b: b["x"]):
            w, h = b["box"][2], b["box"][3]
            if abs(h - diam) > 1.5:      # vertical extent not whole: centre unknown
                countable = False
                continue
            yc = b["box"][1] + h / 2 - 0.5
            unc = RASTER_UNC + (0.0 if abs(w - diam) <= 1.5 else 0.5)
            pts.append(_widen(point(cal, yc, unc, fig.to_page(b["x"], yc, scale)), cal.residual))
        out[kind] = (pts, countable)
    # control dashes: gray blobs, fragments on the same row (split where a dot touches) joined
    gb = blobs(inside(colour_mask(img, GREY_DASH, 30)), min_area=8)
    gb = sorted(gb, key=lambda b: b["x"])
    dashes: list[list[dict]] = []
    for b in gb:
        for d in dashes:
            last = d[-1]
            if abs(last["y"] - b["y"]) < 2.5 and b["box"][0] - (last["box"][0] + last["box"][2]) < 14:
                d.append(b)
                break
        else:
            dashes.append([b])
    # dash centre: gray-ink-weighted row over the dash's columns (coloured pixels of a touching dot excluded)
    red = img[:, :, 0].astype(float)
    grey = np.ptp(img.astype(int), axis=2) < 30
    pts = []
    for d in dashes:
        area = sum(b["area"] for b in d)
        if area < 20:
            raise ValueError(f"stray gray blob of {area} px at x {d[0]['x']:.0f}")
        x0 = min(b["box"][0] for b in d)
        x1 = max(b["box"][0] + b["box"][2] for b in d)
        yc = int(round(sum(b["y"] * b["area"] for b in d) / area))
        r0, r1 = yc - 4, yc + 5
        w = np.clip(250 - red[r0:r1, x0:x1], 0, None) * grey[r0:r1, x0:x1]
        prof = w.sum(axis=1)
        y = r0 + float((np.arange(r1 - r0) * prof).sum() / prof.sum())
        x = (x0 + x1 - 1) / 2
        pts.append(_widen(point(cal, y, RASTER_UNC, fig.to_page(x, y, scale)), cal.residual))
    out["control"] = (pts, True)
    return out


def s8_groups(fig, tick_values: list[float], suffix: str) -> dict:
    """Groups c<suffix>, e<suffix>, o<suffix> of one S8 panel; a group whose markers do not all stand alone gets no points."""
    panel = raster_panel(fig, tick_values)
    out = {}
    for kind, (pts, countable) in panel.items():
        out[KIND_PREFIX[kind] + suffix] = {"points": pts if countable else [], "countable": countable}
    return out
