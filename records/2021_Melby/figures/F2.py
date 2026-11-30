"""2021_Melby Fig. 2 (journal version, p. 5): four box-and-whisker plots with individual points,
Day 23 (orange, circles) and Day 51 (blue, squares), n = 4 hiPSC-ECTs per group.

The figure is one raster image (300 dpi); the crop is the image's box. Panel windows are in px
of the 300 dpi render. Tick values are the printed y labels, top to bottom.
"""
from _util import read_box_panel

PANELS = {
    # name: (window x0, y0, x1, y1 in px, y tick labels top-down)
    "TF": ((780, 30, 1150, 300), [30, 20, 10, 0]),
    "RT50": ((1190, 30, 1554, 300), [0.20, 0.18, 0.16, 0.14, 0.12]),
    "CT100": ((780, 330, 1150, 618), [0.30, 0.25, 0.20, 0.15]),
    "RT50_90": ((1190, 330, 1554, 618), [0.13, 0.12, 0.11, 0.10, 0.09, 0.08]),
}
GROUPS = ["d23", "d51"]  # category ticks left to right: Day 23, Day 51


def read(fig):
    img, scale = fig.render(300)
    out = {}
    for name, (window, ticks) in PANELS.items():
        got = read_box_panel(fig, img, scale, window, ticks, [f"{name} {g}" for g in GROUPS])
        out.update(got)
    return {"groups": out}
