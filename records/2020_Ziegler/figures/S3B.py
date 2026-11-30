"""Fig. S3B (supp_RA120.013990_160314_2_supp_612815_qd8tqd.pdf p. 5): qRT-PCR, Norm. mRNA expression of ZEB1
(left) and TBX5 (right) at days 4, 8, 10, 12 and 15 of differentiation in WT (black bar), PRKAB1-/- (mid grey,
0.66) and PRKAB2-/- (light grey, 0.92); individual values are dark grey dots.

The panel is vector. Each sub-panel has a y axis (a vertical stroke) with short horizontal tick strokes just left of
it; tick values are the printed numeric words left of the ticks, matched to the nearest tick stroke.

Error bars: one stroke path per bar whose box is ~1.35 pt wide (cap width), stem at its centre; its top (box y0) is
the upper end of the error bar. These exist for all 15 bars per sub-panel (also where a bar has zero height), so they
fix the bar slots: sorted by x, slot i is day DAYS[i // 3], line LINES[i % 3].
Bars: filled paths (not legend 're' boxes) ~5.7 pt wide whose centre is a slot's centre; mean = top of the fill
(the top outline is drawn on the same edge). The fill grey must match the slot's line (checked). A slot with no
bar path (TBX5 day 4 PRKAB2-/-: drawn at zero height, only its error bar remains) returns no mean.
Dots: filled 2x2 pt paths of grey ~0.26, each assigned to the nearest slot centre (must be within 5 pt). Vector dots
are separate objects even where they overlap, so every group is countable.
Intervals: 0.5 pt plus the calibration misfit.
"""
from livinglit.figures.source import calibrate, point

PANELS = ["zeb1", "tbx5"]  # left to right
DAYS = [4, 8, 10, 12, 15]
LINES = ["wt", "ko1", "ko2"]
FILL = {"wt": 0.0, "ko1": 0.664, "ko2": 0.921}
DOT_GREY = 0.26
UNC = 0.5


def _grey(f):
    return None if f is None else sum(f) / 3


def read(fig):
    drs = fig.drawings()
    axes = sorted(d["rect"].x0 for d in drs if d["type"] == "s" and d["rect"].width < 0.01 and d["rect"].height > 50)
    if len(axes) != len(PANELS):
        raise ValueError(f"expected {len(PANELS)} y axes, found {axes}")
    words = fig.words()
    groups = {}
    for k, gene in enumerate(PANELS):
        ax = axes[k]
        right = axes[k + 1] - 20 if k + 1 < len(axes) else fig.crop[2]
        ticks = sorted(d["rect"].y0 for d in drs if d["type"] == "s" and abs(d["rect"].x1 - ax) < 0.05
                       and 2.5 < d["rect"].width < 4.5 and d["rect"].height < 0.01)
        labels = []
        for x0, y0, x1, y1, t in words:
            if ax - 30 < x1 < ax and x0 > ax - 40:
                try:
                    labels.append(((y0 + y1) / 2, float(t)))
                except ValueError:
                    pass
        if len(ticks) < 4 or len(labels) != len(ticks):
            raise ValueError(f"{gene}: ticks {ticks} vs labels {labels}")
        marks = []
        for ty in ticks:
            ly, v = min(labels, key=lambda l: abs(l[0] - ty))
            if abs(ly - ty) > 2:
                raise ValueError(f"{gene}: tick at {ty} has no label")
            marks.append((ty, v))
        cal = calibrate(marks)
        base = max(ticks)

        def val(y, x, day):
            p = point(cal, y, UNC, (x, y), x=day)
            p["lo"], p["hi"] = p["lo"] - cal.residual, p["hi"] + cal.residual
            return p

        inside = [d for d in drs if ax < d["rect"].x0 < right]
        errs = sorted((d for d in inside if d["type"] == "s" and 1.2 < d["rect"].width < 1.5),
                      key=lambda d: d["rect"].x0)
        if len(errs) != len(DAYS) * len(LINES):
            raise ValueError(f"{gene}: expected {len(DAYS) * len(LINES)} error bars, found {len(errs)}")
        centres = [(d["rect"].x0 + d["rect"].x1) / 2 for d in errs]
        bars = [d for d in inside if d["type"] == "f" and 5.0 < d["rect"].width < 6.0
                and d["items"][0][0] != "re" and abs(d["rect"].y1 - base) < 0.3]
        dots = [d for d in inside if d["type"] == "f" and abs(d["rect"].width - 2) < 0.1
                and abs(d["rect"].height - 2) < 0.1 and abs(_grey(d.get("fill")) - DOT_GREY) < 0.05]
        owned = {i: [] for i in range(len(centres))}
        for d in dots:
            cx, cy = (d["rect"].x0 + d["rect"].x1) / 2, (d["rect"].y0 + d["rect"].y1) / 2
            i = min(range(len(centres)), key=lambda j: abs(centres[j] - cx))
            if abs(centres[i] - cx) > 5:
                raise ValueError(f"{gene}: dot at {cx:.1f} far from any bar")
            owned[i].append((cx, cy))

        for i, c in enumerate(centres):
            day, line = DAYS[i // 3], LINES[i % 3]
            bar = {"x": day}
            mine = [b for b in bars if abs((b["rect"].x0 + b["rect"].x1) / 2 - c) < 1.0]
            if len(mine) > 1:
                raise ValueError(f"{gene} {line} d{day}: {len(mine)} bars")
            if mine:
                b = mine[0]
                if abs(_grey(b["fill"]) - FILL[line]) > 0.05:
                    raise ValueError(f"{gene} {line} d{day}: fill {b['fill']} is not {line}")
                m = val(b["rect"].y0, c, day)
                bar["mean"] = [m["value"], m["lo"], m["hi"]]
            e = val(errs[i]["rect"].y0, c, day)
            bar["error"] = [e["value"], e["lo"], e["hi"]]
            pts = [val(cy, cx, day) for cx, cy in sorted(owned[i], key=lambda p: (p[1], p[0]))]
            groups[f"{gene}/{line}/d{day}"] = {"points": pts, "countable": True, "bar": bar}
    return {"groups": groups}
