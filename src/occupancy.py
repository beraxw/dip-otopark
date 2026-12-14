"""Düzeltilmiş görüntüde park yeri doluluğunu ölçen iki yöntem.

Her yöntem park yeri başına 0..1 arası bir oran üretir; oran eşiği aşarsa
park yeri "dolu" sayılır. Eşikler yalnızca geliştirme verisinde ayarlanır.

  kenar : Canny kenar piksellerinin ölçüm bölgesindeki oranı (referans gerekmez).
  fark  : aynı koşulda çekilmiş boş şablonla mutlak fark; değişen piksellerin oranı.
"""
from __future__ import annotations

import cv2
import numpy as np

from . import template as T

DEFAULT_PARAMS = {
    "kenar": {"canny_dusuk": 40, "canny_yuksek": 120, "esik": 0.006},
    "fark": {"fark_esigi": 30, "esik": 0.20},
}

_ROIS = T.spot_rois_px()
_PAPER = T.paper_zone_mask()


def _gray(canon_bgr: np.ndarray) -> np.ndarray:
    return cv2.GaussianBlur(cv2.cvtColor(canon_bgr, cv2.COLOR_BGR2GRAY), (5, 5), 0)


def _roi_ratios(mask: np.ndarray) -> list[float]:
    """İkili maskede her ölçüm bölgesindeki beyaz piksel oranı."""
    return [float(np.count_nonzero(mask[y0:y1, x0:x1])) / ((y1 - y0) * (x1 - x0))
            for x0, y0, x1, y1 in _ROIS]


def edge_density(canon_bgr: np.ndarray, params: dict | None = None):
    """Kenar yoğunluğu yöntemi.

    canon_bgr : düzeltilmiş görüntü.
    params    : canny_dusuk, canny_yuksek (Canny histerezis eşikleri).
    Dönüş     : (park yeri başına kenar oranı listesi, kenar görüntüsü)
    """
    p = {**DEFAULT_PARAMS["kenar"], **(params or {})}
    edges = cv2.Canny(_gray(canon_bgr), p["canny_dusuk"], p["canny_yuksek"])
    return _roi_ratios(edges), edges


def reference_diff(canon_bgr: np.ndarray, ref_canon_bgr: np.ndarray, params: dict | None = None):
    """Referans farkı yöntemi.

    canon_bgr     : düzeltilmiş görüntü.
    ref_canon_bgr : aynı koşulda çekilmiş BOŞ şablonun düzeltilmiş görüntüsü.
    params        : fark_esigi (0..255 gri seviye farkı).
    Dönüş         : (park yeri başına değişen piksel oranı listesi, fark maskesi)

    İki görüntünün genel parlaklığı, hep boş kalan orta şeritteki medyan
    değerlerle eşitlenir; böylece pozlama farkı "değişim" sayılmaz. Yerel
    gölgeler bu düzeltmeyle giderilmez (bilinen sınırlama).
    """
    p = {**DEFAULT_PARAMS["fark"], **(params or {})}
    g, r = _gray(canon_bgr).astype(np.float32), _gray(ref_canon_bgr).astype(np.float32)
    gain = np.median(r[_PAPER > 0]) / max(1.0, float(np.median(g[_PAPER > 0])))
    diff = cv2.absdiff(np.clip(g * gain, 0, 255), r)
    mask = (diff > p["fark_esigi"]).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return _roi_ratios(mask), mask


def decide(ratios: list[float], threshold: float) -> list[int]:
    """Oranları 0 (boş) / 1 (dolu) kararına çevirir."""
    return [int(r > threshold) for r in ratios]


def draw_result(canon_bgr: np.ndarray, ratios: list[float], decisions: list[int]) -> np.ndarray:
    """Sonucu düzeltilmiş görüntü üzerine çizer (dolu: kırmızı, boş: yeşil)."""
    out = canon_bgr.copy()
    for i, ((x0, y0, x1, y1), r, d) in enumerate(zip(_ROIS, ratios, decisions)):
        color = (40, 40, 220) if d else (60, 170, 60)
        cv2.rectangle(out, (x0, y0), (x1, y1), color, 3)
        text = f"P{i + 1} {'dolu' if d else 'bos'} {r:.3f}"
        cv2.putText(out, text, (x0 + 4, y0 + 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2, cv2.LINE_AA)
    empty = decisions.count(0)
    cv2.putText(out, f"Bos yer: {empty}/{len(decisions)}", (T.CANON_W // 2 - 90, T.CANON_H - 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (30, 30, 30), 2, cv2.LINE_AA)
    return out
