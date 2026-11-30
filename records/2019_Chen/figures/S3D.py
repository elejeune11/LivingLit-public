"""Supp. Fig. 3D (relative 528:590 nm ratio, JC-1, immature constructs): mean and upper SD cap per group; markers
touch the lines, so no points (see _util)."""
from _util import read_panel_s3

LABELS = {"Norm": ["S3D_MMP_Rep_Norm/Norm"], "Rep": ["S3D_MMP_Rep_Norm/Rep"]}


def read(fig):
    return read_panel_s3(fig, [0.6, 0.8, 1.0, 1.2, 1.4], LABELS)
