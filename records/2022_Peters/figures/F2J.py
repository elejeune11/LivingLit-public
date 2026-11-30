"""Fig. 2J (main.pdf p. 3): pH3+ cardiomyocytes (%), glylow- and glyhigh-FSTL1 bars with open grey dots.

y ticks 0-8 in steps of 2 (labels are outlined glyphs; values read from the panel). Axis line at x = 436.70.
Only the two groups item F2J_ph3_hi_vs_lo compares are read; the Control (grey) bar is left out.
"""
from _util import read_panel


def read(fig):
    return read_panel(fig, axis_x=436.70, first=0, step=2,
                      colours={"glylow-FSTL1": (0.06, 0.4, 0.99), "glyhigh-FSTL1": (0.98, 0.5, 0.01)})
