"""Fig. 2F (main.pdf p. 3): KI67+ cardiomyocytes (%), Control and glylow-FSTL1 bars with open grey dots.

y ticks 0-25 in steps of 5 (labels are outlined glyphs; values read from the panel). Axis line at x = 170.98.
Only the two groups item F2F_ki67_lo_vs_ctrl compares are read; the glyhigh (orange) bar is left out.
"""
from _util import read_panel


def read(fig):
    return read_panel(fig, axis_x=170.98, first=0, step=5,
                      colours={"Control": (0.8, 0.8, 0.8), "glylow-FSTL1": (0.06, 0.4, 0.99)})
