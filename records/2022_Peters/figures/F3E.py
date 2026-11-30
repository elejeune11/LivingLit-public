"""Fig. 3E (main.pdf p. 5): Aurora b+ cardiomyocytes (%), glylow- and glyhigh-FSTL1 bars with open grey dots.

y ticks 0-10 in steps of 2 (labels are outlined glyphs; values read from the panel). Axis line at x = 281.79.
The panel's y-axis label is Aurora b (the legend assigns pH3 to D-E; the record follows the panel).
Only the two groups item F3_aurb_hi_vs_lo compares are read; the Control bar is left out.
"""
from _util import read_panel


def read(fig):
    return read_panel(fig, axis_x=281.79, first=0, step=2, grey=0.57,
                      colours={"glylow-FSTL1": (0.10, 0.39, 0.92), "glyhigh-FSTL1": (0.98, 0.38, 0.04)})
