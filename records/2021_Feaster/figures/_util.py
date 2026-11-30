"""Helpers for 2021_Feaster figure scripts (this paper's alone).

The supplement is a .docx whose figures are embedded PNG images. PyMuPDF opens the
.docx but does not render its images, so a script decodes the embedded image in
memory (nothing is written to disk) and works in its pixel coordinates.
"""
from __future__ import annotations

import zipfile

import numpy as np


def docx_image(path, member: str) -> np.ndarray:
    """RGB array of one image embedded in a .docx, transparent pixels composited onto white."""
    import cv2
    with zipfile.ZipFile(str(path)) as z:
        raw = z.read(member)
    a = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_UNCHANGED)
    if a.ndim == 2:
        a = np.stack([a] * 3, axis=2)
    if a.shape[2] == 4:
        al = a[:, :, 3:4].astype(float) / 255.0
        a = a[:, :, :3].astype(float) * al + 255.0 * (1 - al)
    return np.ascontiguousarray(a[:, :, :3][:, :, ::-1]).astype(np.uint8)


def tick_rows(mask: np.ndarray, x0: int, x1: int, y0: int, y1: int) -> list[float]:
    """Centres of horizontal tick marks: runs of rows where mask[y, x0:x1] is entirely dark."""
    rows = [y for y in range(y0, y1) if mask[y, x0:x1].all()]
    return _runs(rows)


def tick_cols(mask: np.ndarray, y0: int, y1: int, x0: int, x1: int) -> list[float]:
    """Centres of vertical tick marks: runs of columns where mask[y0:y1, x] is entirely dark."""
    cols = [x for x in range(x0, x1) if mask[y0:y1, x].all()]
    return _runs(cols)


def _runs(idx: list[int]) -> list[float]:
    out, run = [], []
    for i in idx:
        if run and i != run[-1] + 1:
            out.append(sum(run) / len(run))
            run = []
        run.append(i)
    if run:
        out.append(sum(run) / len(run))
    return out
