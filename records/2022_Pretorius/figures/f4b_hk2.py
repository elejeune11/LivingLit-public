"""Fig. 4B, HK2 panel (main.pdf p. 7): relative expression (GAPDH-normalized mRNA), Control, Stretch, High Voltage.

The figure is one embedded raster image (~300 dpi, no text layer); read at 300 dpi with the helpers in _util.py.
Tick labels 0-8 (step 2) are raster text, written here; their positions are found by code.
Markers overlap: Control shows one marker, Stretch two, High Voltage two (n = 3 per group), so no group's
markers each stand alone; the helper finds fewer than 3 blobs, returns no points and countable: false.
Only bar means and upper error ends are read. The Control bar shows no error bar (hidden by its marker or
too small to draw), so its mean is returned alone. High Voltage serves two items (vs Control, vs Stretch);
one label links one item, so it is returned under two labels.
"""
from _util import read_bars

TICK_VALUES = [8, 6, 4, 2, 0]                     # top to bottom
BARS = {                                         # label -> (x0, x1, marker colour, error bar visible)
    "Control": (105, 142, "black", False),
    "Stretch": (160, 196, "orange", True),
    "High Voltage": (214, 251, "blue", True),
}
N_PER_GROUP = 3                                  # legend: n = 3 per group


def read(fig):
    groups = read_bars(fig, TICK_VALUES, BARS, N_PER_GROUP)
    groups["High Voltage (vs Stretch)"] = groups["High Voltage"]
    return {"groups": groups}
