"""2021_Melby Fig. 3B bottom (journal version, p. 5): three box plots of relative phosphorylation
(P_tot, mol Pi/mol protein) with individual points, Day 23 (orange, circles) and Day 51 (blue,
squares), n = 4 hiPSC-ECTs per group.

The figure is one raster image (300 dpi); the crop is the strip of the image holding the three box
plots (Fig. 3A and the spectra of 3B above are not read). Panel windows are px of the 300 dpi render
and start at each y-axis line, so the rotated axis title is not taken for the axis. Tick values are
the printed y labels, top to bottom.

Marker-size limits: a marker sitting on a whisker cap keeps a little of the cap after the opening
(one marker reads 10 x 12 px, area 104), so a blob counts as one marker up to 14 px and area 130;
two touching markers read 25 px wide, area >= 235, and make the group not countable.
"""
from _util import read_box_panel

PANELS = {
    # name: (window x0, y0, x1, y1 in px, y tick labels top-down)
    "pTpm": ((165, 20, 560, 300), [0.5, 0.4, 0.3, 0.2]),
    "pcTnT6": ((790, 20, 1180, 300), [0.95, 0.90, 0.85, 0.80]),
    "pcTnI": ((1370, 20, 1727, 300), [0.25, 0.20, 0.15, 0.10, 0.05]),
}
GROUPS = ["d23", "d51"]  # category ticks left to right: Day 23, Day 51
MAX_PX = 14
MAX_AREA = 130


def read(fig):
    img, scale = fig.render(300)
    out = {}
    for name, (window, ticks) in PANELS.items():
        out.update(read_box_panel(fig, img, scale, window, ticks, [f"{name} {g}" for g in GROUPS],
                                  max_px=MAX_PX, max_area=MAX_AREA))
    return {"groups": out}
