"""2019_Strober helpers for Fig. 1A (journal_version.pdf p. 1): a vector scatter of PC1 vs PC2 loadings,
one dot per RNA-seq sample, coloured by day on a continuous grey-to-red colour bar.

Tick labels are drawn as glyph outlines (no text layer), so they are decoded from the outlines' path
operators; the dot colours are mapped to days through the colour bar (a 1 x 20 px image) and its
tick labels, also decoded from outlines.
"""
from __future__ import annotations

import numpy as np
import pymupdf

from livinglit.figures.source import VECTOR_UNCERTAINTY_PT, calibrate

# glyph outlines in this panel, keyed by their sequence of path operators (and size for rectangles)
_GLYPHS = {
    "cccccccccccccccccccc": "0",
    "llcclccll": "1",
    "llccccccccclcccccccccl": "2",
    "lccccccccllllllccccccc": "5",
}
DOT_SIZE = (1.9, 2.1)  # pt, the scatter's circle markers


def _glyph(d) -> str | None:
    ops = "".join(i[0] for i in d["items"])
    r = d["rect"]
    if ops == "re":
        if r.width > 2 * r.height:
            return "-"
        if abs(r.width - r.height) < 0.2 and r.width < 1:
            return "."
        return None
    return _GLYPHS.get(ops)


def _labels(fig, box):
    """Decoded glyph strings inside box (x0, y0, x1, y1), one per line of glyphs, as (centre x, centre y, text)."""
    gl = []
    for d in fig.drawings():
        r = d["rect"]
        if d["type"] == "f" and box[0] <= r.x0 and r.x1 <= box[2] and box[1] <= r.y0 and r.y1 <= box[3]:
            c = _glyph(d)
            if c is not None:
                gl.append((r.x0, r.x1, (r.y0 + r.y1) / 2, r.y1, c))
    # group by baseline (glyph bottoms within 1 pt; the minus sits mid-height, so use the digits' baseline)
    lines = []
    for g in sorted(gl, key=lambda g: g[0]):
        for ln in lines:
            if abs(ln["y"] - g[2]) < 3 and g[0] - ln["x1"] < 2.5:
                ln["g"].append(g)
                ln["x1"] = g[1]
                break
        else:
            lines.append({"y": g[2], "x1": g[1], "g": [g]})
    out = []
    for ln in lines:
        x0 = min(g[0] for g in ln["g"])
        x1 = max(g[1] for g in ln["g"])
        ys = [g[2] for g in ln["g"] if g[4] not in "-."]
        out.append(((x0 + x1) / 2, sum(ys) / len(ys), "".join(g[4] for g in ln["g"])))
    return out


def _strokes(fig, colour_dark: bool):
    out = []
    for d in fig.drawings():
        if d["type"] != "s" or d.get("color") is None:
            continue
        dark = max(d["color"]) < 0.5
        if dark == colour_dark:
            out.append(d["rect"])
    return out


def axes(fig):
    """Calibrations (x, y) from the axis tick marks and their decoded tick labels."""
    lines = _strokes(fig, True)
    yaxis = max((r for r in lines if r.width < 0.01), key=lambda r: r.height)
    xaxis = max((r for r in lines if r.height < 0.01), key=lambda r: r.width)
    yticks = [(r.y0, r) for r in lines if r.height < 0.01 and r.x1 <= yaxis.x0 + 0.01 and r.width < 4
              and yaxis.y0 - 0.01 <= r.y0 <= yaxis.y1 + 0.01]
    xticks = [(r.x0, r) for r in lines if r.width < 0.01 and r.y0 >= xaxis.y0 - 0.01 and r.height < 4
              and xaxis.x0 - 0.01 <= r.x0 <= xaxis.x1 + 0.01]
    ylab = _labels(fig, (yaxis.x0 - 25, yaxis.y0 - 6, yaxis.x0, yaxis.y1 + 6))
    xlab = _labels(fig, (xaxis.x0 - 15, xaxis.y0, xaxis.x1 + 15, xaxis.y0 + 12))
    ymarks, xmarks = [], []
    for pos, _ in yticks:
        lab = [l for l in ylab if abs(l[1] - pos) < 2]
        assert len(lab) == 1, f"y tick at {pos}: labels {lab}"
        ymarks.append((pos, float(lab[0][2])))
    for pos, _ in xticks:
        lab = [l for l in xlab if abs(l[0] - pos) < 2]
        assert len(lab) == 1, f"x tick at {pos}: labels {lab}"
        xmarks.append((pos, float(lab[0][2])))
    assert len(ymarks) >= 3 and len(xmarks) >= 3
    return calibrate(xmarks), calibrate(ymarks)


def colour_to_day(fig):
    """A function mapping a dot's fill (RGB 0-1) to a day, from the colour bar image and its tick labels."""
    doc = fig.page.parent
    bars = []
    for im in fig.page.get_images(full=True):
        for r in fig.page.get_image_rects(im[0]):
            if fig.rect.contains(r):
                pix = pymupdf.Pixmap(doc, im[0])
                if pix.width == 1 and pix.height > 1:
                    bars.append((r, pix))
    assert len(bars) == 1, "expected one colour bar image in the crop"
    r, pix = bars[0]
    cols = np.array([pix.pixel(0, y)[:3] for y in range(pix.height)], float) / 255.0
    centres = np.array([r.y0 + (i + 0.5) * r.height / pix.height for i in range(pix.height)])
    # bar tick marks are short white strokes on the bar's left edge; labels sit to the right of the bar
    ticks = sorted({round(t.y0, 2) for t in _strokes(fig, False) if t.height < 0.01 and abs(t.x0 - r.x0) < 0.1})
    labs = _labels(fig, (r.x1, r.y0 - 6, r.x1 + 15, r.y1 + 6))
    marks = []
    for y in ticks:
        lab = [l for l in labs if abs(l[1] - y) < 2]
        assert len(lab) == 1, f"colour bar tick at {y}: labels {lab}"
        marks.append((y, float(lab[0][2])))
    cal = calibrate(marks)
    days = np.array([cal.value(y) for y in centres])

    def day(fill):
        f = np.array(fill[:3], float)
        best = None
        for i in range(len(cols) - 1):  # project onto the bar's piecewise-linear colour path
            a, b = cols[i], cols[i + 1]
            t = float(np.clip(np.dot(f - a, b - a) / max(np.dot(b - a, b - a), 1e-12), 0, 1))
            dist = float(np.linalg.norm(a + t * (b - a) - f))
            if best is None or dist < best[0]:
                best = (dist, days[i] + t * (days[i + 1] - days[i]))
        return best  # (distance in RGB 0-1, day as a real number)

    return day


def dots(fig):
    """[(centre x, centre y, day)] for every scatter marker, sorted by page position; day from colour."""
    day = colour_to_day(fig)
    out, fills = [], {}
    for d in fig.drawings():
        r = d["rect"]
        if d["type"] == "fs" and DOT_SIZE[0] < r.width < DOT_SIZE[1] and DOT_SIZE[0] < r.height < DOT_SIZE[1]:
            f = tuple(round(v, 4) for v in d["fill"])
            if f not in fills:
                dist, dv = day(f)
                k = int(round(dv))
                assert dist < 0.02 and abs(dv - k) < 0.35, f"colour {f} maps to day {dv:.2f} (off by {dist:.3f})"
                fills[f] = k
            out.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, fills[f]))
    assert len(set(fills.values())) == len(fills), "two dot colours map to the same day"
    return sorted(out)


def read_pc(fig, axis: str) -> dict:
    """Groups 'Day 0'..'Day 15', each the PC loadings (axis 'x' = PC1, 'y' = PC2) of its dots."""
    calx, caly = axes(fig)
    cal = calx if axis == "x" else caly
    unc = VECTOR_UNCERTAINTY_PT + cal.residual / abs(cal.slope)  # 0.5 pt plus the calibration misfit, in pt
    groups: dict[str, dict] = {}
    for cx, cy, k in dots(fig):
        pos = cx if axis == "x" else cy
        v = cal.value(pos)
        lo, hi = cal.interval(pos, unc)
        groups.setdefault(f"Day {k}", {"points": [], "countable": True})["points"].append(
            {"value": v, "lo": min(lo, v), "hi": max(hi, v), "at": [cx, cy]})
    return {"groups": dict(sorted(groups.items(), key=lambda kv: int(kv[0].split()[1])))}
