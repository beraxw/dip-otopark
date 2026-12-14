"""Fotoğraftaki şablonu bulup üstten görünüşe (düzeltilmiş görüntü) çevirir.

İşlem zinciri:
  1. Gri + bulanıklaştırma, ardından iki ayrı ikilileştirme (uyarlamalı ve Otsu).
  2. Koyu bileşenlerin dış konturları -> dışbükey zarf -> dört köşeli adaylar.
  3. Her aday ve dört dönüş için homografi ile düzeltme; çerçeve/işaret
     bölgelerinin koyuluğuna bakarak en iyi eşleşen seçilir (şablon doğrulama).
"""
from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np

from . import template as T

WORK_MAX_SIDE = 1600  # aday arama bu boyuta küçültülmüş görüntüde yapılır


@dataclass
class Alignment:
    canon: np.ndarray        # düzeltilmiş BGR görüntü (CANON_H x CANON_W)
    quad: np.ndarray         # çerçevenin 4 köşesi, orijinal görüntü pikseli (SÜ, SaÜ, SaA, SoA)
    score: float             # hizalama puanı (yaklaşık 0..2, yüksek iyi)
    binary: np.ndarray       # seçilen adayın çıktığı ikili görüntü (hata ayıklama için)


def _binarize(gray: np.ndarray) -> list[np.ndarray]:
    """Koyu pikselleri 255 yapan iki farklı ikili görüntü döndürür."""
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    block = max(31, (min(gray.shape) // 25) | 1)   # tek sayı olmalı
    adaptive = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                     cv2.THRESH_BINARY_INV, block, 12)
    _, otsu = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return [adaptive, otsu]


def _quad_candidates(binary: np.ndarray, min_area_frac: float = 0.04) -> list[np.ndarray]:
    """İkili görüntüdeki koyu bileşenlerden dört köşeli adayları çıkarır."""
    h, w = binary.shape
    contours, hierarchy = cv2.findContours(binary, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    quads = []
    if hierarchy is None:
        return quads
    for c, hinfo in zip(contours, hierarchy[0]):
        if hinfo[3] != -1:            # delik konturu; yalnızca dış sınırlar
            continue
        if cv2.contourArea(c) < min_area_frac * h * w:
            continue
        x, y, bw, bh = cv2.boundingRect(c)
        if x <= 1 or y <= 1 or x + bw >= w - 1 or y + bh >= h - 1:
            continue                  # görüntü kenarına değen bileşen (masa vb.)
        hull = cv2.convexHull(c)
        approx = cv2.approxPolyDP(hull, 0.02 * cv2.arcLength(hull, True), True)
        if len(approx) == 4:
            quads.append(approx.reshape(4, 2).astype(np.float32))
    return quads


def _order_clockwise(pts: np.ndarray) -> np.ndarray:
    """Köşeleri ağırlık merkezi etrafında saat yönünde sıralar (görüntü koordinatı)."""
    c = pts.mean(axis=0)
    ang = np.arctan2(pts[:, 1] - c[1], pts[:, 0] - c[0])
    return pts[np.argsort(ang)]


_DST = np.array([[0, 0], [T.CANON_W, 0], [T.CANON_W, T.CANON_H], [0, T.CANON_H]], np.float32)
_ZONES = None


def _score(canon_gray: np.ndarray) -> float:
    """Düzeltilmiş görüntünün şablona ne kadar uyduğunu ölçer."""
    global _ZONES
    if _ZONES is None:
        _ZONES = T.alignment_zones()
    z = _ZONES
    frame = cv2.mean(canon_gray, z["cerceve"])[0]
    white = cv2.mean(canon_gray, z["beyaz"])[0]
    marker = cv2.mean(canon_gray, z["isaret"])[0]
    other = cv2.mean(canon_gray, z["diger"])[0]
    return (white - frame) / 255.0 + (other - marker) / 255.0


def find_sheet(image_bgr: np.ndarray, min_score: float = 0.5) -> Alignment | None:
    """Fotoğraftaki şablonu bulur ve düzeltilmiş görüntüyü döndürür.

    image_bgr : telefonla çekilmiş fotoğraf (BGR).
    min_score : bu puanın altındaki en iyi aday reddedilir (şablon yok sayılır).
    Dönüş     : Alignment ya da şablon bulunamazsa None.
    """
    h, w = image_bgr.shape[:2]
    scale = min(1.0, WORK_MAX_SIDE / max(h, w))
    small = cv2.resize(image_bgr, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA) if scale < 1 else image_bgr
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

    best = None
    for binary in _binarize(gray):
        for quad in _quad_candidates(binary):
            quad = _order_clockwise(quad)
            for k in range(4):
                src = np.roll(quad, -k, axis=0)
                H = cv2.getPerspectiveTransform(src, _DST)
                canon_gray = cv2.warpPerspective(gray, H, (T.CANON_W, T.CANON_H))
                s = _score(canon_gray)
                if best is None or s > best[0]:
                    best = (s, src, binary)
    if best is None or best[0] < min_score:
        return None

    score, src_small, binary = best
    src = src_small / scale
    H = cv2.getPerspectiveTransform(src.astype(np.float32), _DST)
    canon = cv2.warpPerspective(image_bgr, H, (T.CANON_W, T.CANON_H), flags=cv2.INTER_AREA)
    return Alignment(canon=canon, quad=src, score=float(score), binary=binary)
