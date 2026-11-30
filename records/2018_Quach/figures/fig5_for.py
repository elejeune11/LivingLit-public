"""Fig. 5C (individual cells at 2 Hz) and Fig. 5D (mean and SEM by pacing frequency): fraction of repolarization.

Vector, main.pdf p. 6. Dots are EDC (orange) and ODC (green); the gray '_' glyphs are the controls.
Helpers and checks in _util.py.
"""
import _util

LABEL_X = (68, 84)        # strip-plot y tick labels
BAR_LABEL_X = (390, 406)  # bar-chart y tick labels
CELL_ROW = (285, 293)     # cell numbers under the strip plot
STRIP_X = (84.5, 380)
BAR_X = (395, 560)


def read(fig):
    return {"groups": _util.fig5_groups(fig, LABEL_X, BAR_LABEL_X, CELL_ROW, STRIP_X, BAR_X)}
