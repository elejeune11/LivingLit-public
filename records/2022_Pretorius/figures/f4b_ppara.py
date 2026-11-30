"""Fig. 4B, PPAR-α panel (main.pdf p. 7): relative expression (GAPDH-normalized mRNA), Control and High Voltage.

The figure is one embedded raster image (~300 dpi, no text layer); read at 300 dpi with the helpers in _util.py.
Tick labels 0.0-2.5 (step 0.5) are raster text, written here; their positions are found by code.
Bar spans are px columns of the crop at 300 dpi. Two Control markers touch the upper error cap and one
High Voltage marker lies on the whisker; the 5-px opening strips the lines. Stretch is not read: no listed
item uses it.
"""
from _util import read_bars

TICK_VALUES = [2.5, 2.0, 1.5, 1.0, 0.5, 0.0]      # top to bottom
BARS = {                                         # label -> (x0, x1, marker colour, error bar visible)
    "Control": (111, 152, "black", True),
    "High Voltage": (233, 273, "blue", True),
}
N_PER_GROUP = 3                                  # legend: n = 3 per group


def read(fig):
    return {"groups": read_bars(fig, TICK_VALUES, BARS, N_PER_GROUP)}
