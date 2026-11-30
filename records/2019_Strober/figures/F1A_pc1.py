"""Fig. 1A, PC1 loading of each RNA-seq sample (x axis), grouped by day of collection (dot colour)."""
from _util import read_pc


def read(fig):
    return read_pc(fig, "x")
