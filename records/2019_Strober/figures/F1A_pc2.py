"""Fig. 1A, PC2 loading of each RNA-seq sample (y axis), grouped by day of collection (dot colour)."""
from _util import read_pc


def read(fig):
    return read_pc(fig, "y")
