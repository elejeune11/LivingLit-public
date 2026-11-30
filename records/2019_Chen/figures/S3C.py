"""Supp. Fig. 3C (relative cell viability, immature constructs): mean and upper SD cap per group; markers touch the
lines, so no points (see _util)."""
from _util import read_panel_s3

LABELS = {"Norm": ["S3C_Viab_Rep_Norm/Norm"], "Rep": ["S3C_Viab_Rep_Norm/Rep"]}


def read(fig):
    return read_panel_s3(fig, [0.0, 0.5, 1.0, 1.5], LABELS)
