"""Supp. Fig. 3B (AK release, % Rep, immature constructs): mean and upper SD cap per group; markers touch the lines,
so no points (see _util)."""
from _util import read_panel_s3

LABELS = {"Norm": ["S3B_AK_Rep_Norm/Norm"], "Rep": ["S3B_AK_Rep_Norm/Rep"]}


def read(fig):
    return read_panel_s3(fig, [0, 50, 100, 150], LABELS)
