"""Fig. 3C (main.pdf p. 5): KI67+ cardiomyocytes (%), glylow- and glyhigh-FSTL1 bars with open grey dots.

y ticks 0-5 in steps of 1 (labels are outlined glyphs; values read from the panel). Axis line at x = 140.68.
Error bars are drawn as two segments meeting at the mean. Only the two groups item F3_ki67_hi_vs_lo
compares are read; the Control (light grey) bar is left out.
"""
from _util import read_panel


def read(fig):
    return read_panel(fig, axis_x=140.68, first=0, step=1, grey=0.57,
                      colours={"glylow-FSTL1": (0.06, 0.49, 0.93), "glyhigh-FSTL1": (0.98, 0.38, 0.04)})
