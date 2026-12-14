"""Otopark şablonunun geometrisi.

Bütün ölçüler milimetre cinsinden, çerçevenin SOL ÜST DIŞ köşesine göre
tanımlıdır. Fotoğraf hizalandıktan sonra elde edilen "düzeltilmiş görüntü"
tam olarak bu çerçeveyi kaplar; bu yüzden park yerlerinin konumu her
fotoğrafta aynı piksellere düşer.
"""
from __future__ import annotations

import cv2
import numpy as np

# --- Şablon ölçüleri (mm) ---------------------------------------------------
PAGE_W_MM, PAGE_H_MM = 297.0, 210.0      # A4 yatay
PAGE_MARGIN_MM = 10.0                    # çerçevenin sayfa kenarına uzaklığı
FRAME_W_MM, FRAME_H_MM = 277.0, 190.0    # çerçevenin dış ölçüsü
FRAME_LINE_MM = 4.0                      # çerçeve çizgi kalınlığı
MARKER_X_MM, MARKER_Y_MM, MARKER_SIZE_MM = 8.0, 8.0, 12.0  # yön işareti (dolu kare)
SPOT_W_MM, SPOT_H_MM = 68.0, 60.0        # park yeri dış ölçüsü
SPOT_LINE_MM = 2.5                       # park yeri çizgi kalınlığı
COL_X_MM = (28.0, 104.5, 181.0)          # 3 sütunun sol kenarı
ROW_Y_MM = (22.0, 108.0)                 # 2 satırın üst kenarı
ROI_INSET_MM = 6.0                       # ölçüm bölgesi çizgiden bu kadar içeride

# --- Düzeltilmiş görüntü ----------------------------------------------------
PX_PER_MM = 4
CANON_W = int(round(FRAME_W_MM * PX_PER_MM))   # 1108
CANON_H = int(round(FRAME_H_MM * PX_PER_MM))   # 760
N_SPOTS = len(COL_X_MM) * len(ROW_Y_MM)        # 6


def _px(mm: float, scale: float = PX_PER_MM) -> int:
    return int(round(mm * scale))


def spot_rects_mm() -> list[tuple[float, float, float, float]]:
    """Park yerlerinin dış dikdörtgenleri (x0, y0, x1, y1), mm.

    Sıra: P1 P2 P3 üst satır (soldan sağa), P4 P5 P6 alt satır.
    """
    rects = []
    for y in ROW_Y_MM:
        for x in COL_X_MM:
            rects.append((x, y, x + SPOT_W_MM, y + SPOT_H_MM))
    return rects


def spot_rois_px() -> list[tuple[int, int, int, int]]:
    """Her park yerinin ölçüm bölgesi (x0, y0, x1, y1), düzeltilmiş görüntü pikseli.

    Çizilmiş çizgiler ölçüme karışmasın diye bölge ROI_INSET_MM kadar içeri alınır.
    """
    rois = []
    for x0, y0, x1, y1 in spot_rects_mm():
        rois.append((_px(x0 + ROI_INSET_MM), _px(y0 + ROI_INSET_MM),
                     _px(x1 - ROI_INSET_MM), _px(y1 - ROI_INSET_MM)))
    return rois


def paper_zone_mask() -> np.ndarray:
    """Her zaman boş kâğıt olması beklenen bölge: iki satır arasındaki şerit.

    Aydınlatma seviyesini referans görüntüyle eşitlemek için kullanılır.
    """
    m = np.zeros((CANON_H, CANON_W), np.uint8)
    y0 = _px(ROW_Y_MM[0] + SPOT_H_MM + 4)
    y1 = _px(ROW_Y_MM[1] - 4)
    m[y0:y1, _px(COL_X_MM[0]):_px(COL_X_MM[-1] + SPOT_W_MM)] = 255
    return m


def alignment_zones() -> dict[str, np.ndarray]:
    """Hizalamayı doğrulamak için kullanılan bölge maskeleri.

    cerceve : çerçeve mürekkebinin üstü (koyu olmalı)
    beyaz   : çerçevenin hemen içindeki boş bant (açık olmalı)
    isaret  : yön işareti karesi (koyu olmalı)
    diger   : diğer üç köşede işaretin simetriği (açık olmalı)
    """
    h, w = CANON_H, CANON_W
    frame = np.zeros((h, w), np.uint8)
    a, b = _px(0.8), _px(FRAME_LINE_MM - 0.8)
    frame[a:b, :] = 255
    frame[h - b:h - a, :] = 255
    frame[:, a:b] = 255
    frame[:, w - b:w - a] = 255

    white = np.zeros((h, w), np.uint8)
    c, d = _px(FRAME_LINE_MM + 1.2), _px(MARKER_Y_MM - 1.0)
    white[c:d, c:w - c] = 255
    white[h - d:h - c, c:w - c] = 255
    white[c:h - c, c:d] = 255
    white[c:h - c, w - d:w - c] = 255

    s0, s1 = _px(MARKER_X_MM + 2), _px(MARKER_X_MM + MARKER_SIZE_MM - 2)
    marker = np.zeros((h, w), np.uint8)
    marker[s0:s1, s0:s1] = 255
    other = np.zeros((h, w), np.uint8)
    other[s0:s1, w - s1:w - s0] = 255
    other[h - s1:h - s0, s0:s1] = 255
    other[h - s1:h - s0, w - s1:w - s0] = 255
    return {"cerceve": frame, "beyaz": white, "isaret": marker, "diger": other}


def draw_template(px_per_mm: float = 300 / 25.4) -> np.ndarray:
    """Yazdırılacak A4 yatay şablonu çizer (varsayılan 300 dpi), gri görüntü döndürür."""
    s = px_per_mm
    img = np.full((_px(PAGE_H_MM, s), _px(PAGE_W_MM, s)), 255, np.uint8)
    ox = oy = PAGE_MARGIN_MM

    def rect(x0, y0, x1, y1, color):
        cv2.rectangle(img, (_px(ox + x0, s), _px(oy + y0, s)),
                      (_px(ox + x1, s) - 1, _px(oy + y1, s) - 1), color, -1)

    # Çerçeve: dışı siyah, içi beyaz dolu dikdörtgen
    rect(0, 0, FRAME_W_MM, FRAME_H_MM, 0)
    rect(FRAME_LINE_MM, FRAME_LINE_MM, FRAME_W_MM - FRAME_LINE_MM, FRAME_H_MM - FRAME_LINE_MM, 255)
    # Yön işareti
    rect(MARKER_X_MM, MARKER_Y_MM, MARKER_X_MM + MARKER_SIZE_MM, MARKER_Y_MM + MARKER_SIZE_MM, 0)
    # Park yerleri
    for i, (x0, y0, x1, y1) in enumerate(spot_rects_mm()):
        rect(x0, y0, x1, y1, 0)
        rect(x0 + SPOT_LINE_MM, y0 + SPOT_LINE_MM, x1 - SPOT_LINE_MM, y1 - SPOT_LINE_MM, 255)
        label = f"P{i + 1}"
        scale = 0.13 * s
        thick = max(1, int(round(0.3 * s)))
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, scale, thick)
        cx = _px(ox + (x0 + x1) / 2, s) - tw // 2
        cy = _px(oy + y1 + 9, s) + th // 2
        cv2.putText(img, label, (cx, cy), cv2.FONT_HERSHEY_SIMPLEX, scale, 120, thick, cv2.LINE_AA)
    return img
