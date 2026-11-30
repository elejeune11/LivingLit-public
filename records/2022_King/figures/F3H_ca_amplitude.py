"""2022_King Fig. 3H (calcium transient Amplitude, F/F0), main.pdf page 7: one panel of the 300 dpi raster Fig. 3.

Prism scatter-dot plot, one marker per chip, black mean line with SEM bar and caps per group, four groups left
to right: CM only Static (hollow red squares), CM only Perfused (filled dark red squares), Vascularised Static
(hollow orange diamonds), Vascularised Perfused (filled orange diamonds). Coloured group-name text ("CM only",
"Vascularised") sits inside the axes below every marker and is cut off by FLOOR. Read with _util.read_columns
(groups split by column; points only when every marker stands alone, else the mean line and SEM upper cap).
Tick values are the printed y labels (raster), top to bottom.
"""
from _util import read_columns

TICKS = [3, 2, 1, 0]
FLOOR = 0.9          # F/F0: below the lowest marker (~1.25), above the group-name text (~0.2–0.45)
MAX_DOT = 16         # px at 300 dpi: lone markers in Fig. 3H–J measure 11–13 px
ORDER = ("CM_static", "CM_perfused", "V_static", "V_perfused")
HOLLOW = ("CM_static", "V_static")
ITEMS = ["Vstatic_vs_CMperfused", "Vperfused_vs_Vstatic"]
ID = {"Vstatic": "V_static", "Vperfused": "V_perfused", "CMstatic": "CM_static", "CMperfused": "CM_perfused"}
LABELS = {f"AMP_{it}/{ID[g]}": ID[g] for it in ITEMS for g in it.split("_vs_")}


def read(fig):
    out, _ = read_columns(fig, TICKS, order=ORDER, hollow=HOLLOW, floor=FLOOR, max_dot=MAX_DOT)
    return {"groups": {lab: out[g] for lab, g in LABELS.items()}}
