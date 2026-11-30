"""Fig. 3G (main.pdf p. 5): pH3+ cardiomyocytes (%), glylow- and glyhigh-FSTL1 bars with open grey dots.

y ticks 0.0-2.5 in steps of 0.5 (labels are outlined glyphs; values read from the panel). Axis line at x = 430.01.
Only the two groups item F3_ph3_hi_vs_lo compares are read; the Control bar is left out.
"""
from _util import read_panel


def read(fig):
    return read_panel(fig, axis_x=430.01, first=0, step=0.5, grey=0.57,
                      colours={"glylow-FSTL1": (0.10, 0.39, 0.92), "glyhigh-FSTL1": (0.98, 0.38, 0.04)})
