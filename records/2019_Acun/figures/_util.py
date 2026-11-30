"""2019_Acun helpers: figures embedded as images in the supplement .docx.

PyMuPDF opens the .docx but drops its embedded images, so a script takes the image
straight from the .docx (a zip) in memory. Nothing is written to disk.
"""
from __future__ import annotations

import zipfile

import numpy as np


def docx_image(fig, member: str) -> np.ndarray:
    """RGB array of an image inside the .docx that fig was opened on, composited over white."""
    import cv2
    with zipfile.ZipFile(fig.pdf) as z:
        buf = np.frombuffer(z.read(member), np.uint8)
    im = cv2.imdecode(buf, cv2.IMREAD_UNCHANGED)
    if im.ndim == 2:
        im = np.stack([im] * 3, axis=2)
    if im.shape[2] == 4:
        a = im[:, :, 3:4].astype(float) / 255.0
        rgb = im[:, :, 2::-1].astype(float) * a + 255.0 * (1 - a)
    else:
        rgb = im[:, :, ::-1].astype(float)
    return rgb.round().astype(np.uint8)


def label_rows(img: np.ndarray, x0: int, x1: int, y0: int, y1: int, threshold: int = 160) -> list[tuple[int, int]]:
    """Row runs (top, bottom) of dark text inside a strip: one per stacked tick label."""
    strip = img[y0:y1, x0:x1].astype(int).mean(axis=2) < threshold
    rows = strip.any(axis=1)
    runs, start = [], None
    for i, r in enumerate(rows):
        if r and start is None:
            start = i
        if not r and start is not None:
            runs.append((y0 + start, y0 + i - 1))
            start = None
    if start is not None:
        runs.append((y0 + start, y0 + len(rows) - 1))
    return runs
