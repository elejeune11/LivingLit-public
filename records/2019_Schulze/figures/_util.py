"""Helpers for 2019_Schulze figures (this paper only).

The supplementary figures are PNG images embedded in mmc5.docx. PyMuPDF opens the
.docx but renders it without its images, so a script reads the embedded image from
the .docx archive in memory (nothing is written to disk). For these figures the
FigureEntry crop is in pixels of that embedded image, and reported positions
("at") are image pixels too.
"""
from __future__ import annotations

import zipfile
from pathlib import Path

import numpy as np


def docx_image(docx: Path, member: str, crop) -> np.ndarray:
    """RGB array of the crop (x0, y0, x1, y1, image pixels) of an image embedded in a .docx."""
    import cv2
    with zipfile.ZipFile(docx) as z:
        buf = np.frombuffer(z.read(member), np.uint8)
    img = cv2.imdecode(buf, cv2.IMREAD_COLOR)[:, :, ::-1]
    x0, y0, x1, y1 = (int(round(v)) for v in crop)
    return np.ascontiguousarray(img[y0:y1, x0:x1])


def darkness(img: np.ndarray) -> np.ndarray:
    """0 (white) to 1 (black)."""
    return 1.0 - img.astype(float).mean(axis=2) / 255.0


def weighted_centre(w: np.ndarray, axis: int) -> float:
    """Darkness-weighted centre of a 2-D window along one axis (0 = rows, 1 = columns)."""
    prof = w.sum(axis=1 - axis)
    idx = np.arange(prof.size, dtype=float)
    return float((prof * idx).sum() / prof.sum())


def fit_disks(mask: np.ndarray, k: int, radius: float, step: float = 0.25) -> list[tuple[float, float]]:
    """Centres of k equal disks of a known radius that best reproduce a binary blob (least XOR).

    For markers that overlap one another; brute force over sub-pixel centre positions
    inside the blob, one disk after another, then a joint refinement.
    """
    h, w = mask.shape
    yy, xx = np.mgrid[0:h, 0:w]
    tgt = mask.astype(bool)

    def disk(cx, cy):
        return (xx - cx) ** 2 + (yy - cy) ** 2 <= radius ** 2

    def cost(cs):
        u = np.zeros_like(tgt)
        for cx, cy in cs:
            u |= disk(cx, cy)
        return int((u ^ tgt).sum())

    grid = [(cx, cy) for cy in np.arange(0, h, step) for cx in np.arange(0, w, step) if tgt[int(cy), int(cx)]]
    cs: list[tuple[float, float]] = []
    for _ in range(k):
        best = min(grid, key=lambda c: cost(cs + [c]))
        cs.append(best)
    for _ in range(3):  # refine each centre with the others held
        for i in range(k):
            others = cs[:i] + cs[i + 1:]
            cx0, cy0 = cs[i]
            cand = [(cx0 + dx, cy0 + dy) for dx in np.arange(-1.5, 1.51, step) for dy in np.arange(-1.5, 1.51, step)]
            cs[i] = min(cand, key=lambda c: cost(others + [c]))
    return cs
