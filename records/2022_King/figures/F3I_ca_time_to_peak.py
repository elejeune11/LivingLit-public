"""2022_King Fig. 3I (calcium transient Time to Peak, ms), main.pdf page 7: one panel of the 300 dpi raster Fig. 3.

Same layout as Fig. 3H (see F3H_ca_amplitude.py); Vascularised Static markers are hollow orange circles,
Vascularised Perfused filled orange circles. Read with _util.read_columns.
"""
from _util import read_columns

TICKS = [300, 200, 100, 0]
FLOOR = 80           # ms: below the lowest marker (~130 ms), above the group-name text (~10–45 ms)
MAX_DOT = 16         # px at 300 dpi: lone markers in Fig. 3H–J measure 11–13 px
ORDER = ("CM_static", "CM_perfused", "V_static", "V_perfused")
HOLLOW = ("CM_static", "V_static")
ITEMS = ["CMperfused_vs_CMstatic", "Vstatic_vs_CMstatic", "Vperfused_vs_CMstatic", "Vperfused_vs_Vstatic"]
ID = {"Vstatic": "V_static", "Vperfused": "V_perfused", "CMstatic": "CM_static", "CMperfused": "CM_perfused"}
LABELS = {f"TTP_{it}/{ID[g]}": ID[g] for it in ITEMS for g in it.split("_vs_")}


def read(fig):
    out, _ = read_columns(fig, TICKS, order=ORDER, hollow=HOLLOW, floor=FLOOR, max_dot=MAX_DOT)
    return {"groups": {lab: out[g] for lab, g in LABELS.items()}}
