"""SENTETİK veri kümesi üretir: şablon çizimi + bilgisayarda çizilmiş nesneler.

  python tools/make_synthetic.py
Çıktı: data/sentetik/gelistirme, data/sentetik/test ve data/sentetik/labels.csv

Bu görüntüler telefonla çekilmiş fotoğraf DEĞİLDİR. Çekim planındaki 20 düzen ve
3 koşul bilgisayarda taklit edilir:
  K1: eşit ışık, kamera üstten.
  K2: yandan ışık; parlaklık bir yana doğru düşer ve her nesne komşusuna doğru gölge atar.
  K3: loş ışık, eğik kamera, daha fazla gürültü.
Geliştirme ve test "oturumları" farklı tohum, farklı masa rengi, farklı kamera
konumu ve farklı gölge yönü kullanır. Her koşulun boş referansı aynı kamera ve
ışıkla üretilir (sabit kamera varsayımı).
"""
import csv
import re
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src import template as T  # noqa: E402

S = 5.0                 # sayfa çizim ölçeği, px/mm
W_OUT, H_OUT = 1600, 1200
OUT = ROOT / "data" / "sentetik"

# Oturum ayarları: masa rengi (BGR), gölge yönü (mm), kamera köşe kaydırmaları
SESSIONS = {
    "gelistirme": {"seed": 11, "table": (95, 120, 150), "shadow": (22.0, 6.0), "light_from_left": True},
    "test": {"seed": 29, "table": (70, 70, 75), "shadow": (-20.0, 9.0), "light_from_left": False},
}


def mm(v: float) -> int:
    return int(round(v * S))


def object_polygon(cx, cy, w, h, angle_deg):
    """Merkezi, boyutu ve açısı verilen dikdörtgenin köşeleri (mm)."""
    box = cv2.boxPoints(((cx, cy), (w, h), angle_deg))
    return box.astype(np.float32)


def draw_object(page, kind, poly_mm, color, rng):
    """Sayfaya tek bir nesne çizer. kind: kutu, silgi, kapak, koyu."""
    pts = np.round(poly_mm * S).astype(np.int32)
    if kind == "kapak":
        (cx, cy), r = poly_mm.mean(axis=0), 0.5 * min(np.linalg.norm(poly_mm[0] - poly_mm[1]),
                                                       np.linalg.norm(poly_mm[1] - poly_mm[2]))
        cv2.circle(page, (mm(cx), mm(cy)), mm(r), color, -1, cv2.LINE_AA)
        cv2.circle(page, (mm(cx), mm(cy)), mm(r * 0.72), [int(c * 0.8) for c in color], 2, cv2.LINE_AA)
        cv2.circle(page, (mm(cx), mm(cy)), mm(r), [int(c * 0.55) for c in color], 2, cv2.LINE_AA)
        return
    if kind == "silgi":                      # kâğıda yakın tonda, düşük kontrastlı nesne
        cv2.fillPoly(page, [pts], (222, 224, 226), cv2.LINE_AA)
        cv2.polylines(page, [pts], True, (188, 190, 194), 2, cv2.LINE_AA)
        return
    if kind == "koyu":
        cv2.fillPoly(page, [pts], (45, 42, 40), cv2.LINE_AA)
        return
    cv2.fillPoly(page, [pts], color, cv2.LINE_AA)   # kutu
    cv2.polylines(page, [pts], True, [int(c * 0.55) for c in color], 3, cv2.LINE_AA)
    a, b = (pts[0] + pts[1]) // 2, (pts[2] + pts[3]) // 2
    cv2.line(page, tuple(int(v) for v in a), tuple(int(v) for v in b), [min(255, int(c * 1.25)) for c in color], 2, cv2.LINE_AA)


def render_page(pattern, note, cond, sess, rng):
    """Şablonu ve nesneleri (gerekirse gölgeleriyle) sayfa koordinatında çizer."""
    page = cv2.cvtColor(T.draw_template(S), cv2.COLOR_GRAY2BGR)
    shadow_layer = np.ones(page.shape[:2], np.float32)
    off = T.PAGE_MARGIN_MM
    rects = T.spot_rects_mm()
    overflow = re.search(r"P(\d) nesnesi P(\d)", note or "")
    objects = []
    for i, full in enumerate(pattern):
        if not full:
            continue
        x0, y0, x1, y1 = rects[i]
        w, h = rng.uniform(30, 46), rng.uniform(22, 38)
        cx = (x0 + x1) / 2 + rng.uniform(-5, 5)
        cy = (y0 + y1) / 2 + rng.uniform(-5, 5)
        angle = rng.uniform(-18, 18)
        if overflow and int(overflow.group(1)) == i + 1:
            j = int(overflow.group(2)) - 1
            reach = rng.uniform(3, 9)          # komşunun dış kenarını bu kadar mm geçer
            angle = rng.uniform(-5, 5)
            if rects[j][0] > x0:               # komşu sağda
                cx = rects[j][0] + reach - w / 2
            else:                              # komşu solda
                cx = rects[j][2] - reach + w / 2
        kind = rng.choice(["kutu", "kutu", "kapak", "silgi", "koyu"])
        color = [int(c) for c in rng.integers(40, 225, 3)]
        objects.append((kind, object_polygon(cx + off, cy + off, w, h, angle), color))
    if "şeride" in (note or ""):               # yanıltıcı nesne: iki sıra arasında kalem
        ly = (T.ROW_Y_MM[0] + T.SPOT_H_MM + T.ROW_Y_MM[1]) / 2 + off
        lx = rng.uniform(70, 200) + off
        objects.append(("koyu", object_polygon(lx, ly, rng.uniform(55, 75), 5.0, rng.uniform(-6, 6)), (0, 0, 0)))

    if cond == "K2":                           # nesne gölgeleri: nesne + ötelenmiş kopyasının dışbükey zarfı
        dx, dy = sess["shadow"]
        for _, poly, _ in objects:
            hull = cv2.convexHull(np.vstack([poly, poly + np.float32([dx, dy])]))
            cv2.fillPoly(shadow_layer, [np.round(hull * S).astype(np.int32)], 0.58, cv2.LINE_AA)
        shadow_layer = cv2.GaussianBlur(shadow_layer, (0, 0), 2.2)
        page = (page.astype(np.float32) * shadow_layer[..., None]).astype(np.uint8)
    for kind, poly, color in objects:
        draw_object(page, kind, poly, color, rng)
    return page


def camera_quad(cond, split, rng_pose):
    """Sayfanın sahnedeki dört köşesi (sabit kamera: koşul başına bir kez seçilir)."""
    m = 95
    q = np.float32([[m, m], [W_OUT - m, m], [W_OUT - m, H_OUT - m], [m, H_OUT - m]])
    q += rng_pose.uniform(-14, 14, q.shape).astype(np.float32)      # küçük hizasızlık
    if cond == "K3":                                                 # eğik kamera
        t = 150 if split == "gelistirme" else 185
        q[0, 0] += t
        q[1, 0] -= t
        q[0, 1] += 70
        q[1, 1] += 55
    return q


def compose(page, quad, cond, sess, rng):
    """Sayfayı masaya yerleştirir; ışık, gürültü ve bulanıklık ekler."""
    ph, pw = page.shape[:2]
    table = np.empty((H_OUT, W_OUT, 3), np.float32)
    table[:] = sess["table"]
    low = cv2.resize(rng.normal(0, 10, (12, 16)).astype(np.float32), (W_OUT, H_OUT), interpolation=cv2.INTER_CUBIC)
    table += low[..., None]
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), quad)
    warped = cv2.warpPerspective(page, Hm, (W_OUT, H_OUT), flags=cv2.INTER_AREA)
    mask = cv2.warpPerspective(np.full((ph, pw), 255, np.uint8), Hm, (W_OUT, H_OUT))
    scene = table
    scene[mask > 0] = warped[mask > 0]

    xs = np.linspace(0, 1, W_OUT, dtype=np.float32)[None, :]
    if cond == "K1":
        light = np.full((H_OUT, W_OUT), 1.0, np.float32)
    elif cond == "K2":                         # yandan ışık: bir kenardan ötekine parlaklık düşer
        ramp = 1.0 - 0.32 * xs if sess["light_from_left"] else 0.68 + 0.32 * xs
        light = np.repeat(ramp, H_OUT, axis=0)
    else:                                      # K3: loş
        light = np.full((H_OUT, W_OUT), 0.60, np.float32)
    scene = scene * light[..., None]
    sigma = 7.0 if cond == "K3" else 3.0
    scene += rng.normal(0, sigma, scene.shape).astype(np.float32)
    scene = np.clip(scene, 0, 255).astype(np.uint8)
    return cv2.GaussianBlur(scene, (3, 3), 0)


def main():
    with open(ROOT / "data" / "labels.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out_rows = []
    for split, sess in SESSIONS.items():
        rng = np.random.default_rng(sess["seed"])
        rng_pose = np.random.default_rng(sess["seed"] + 1000)
        (OUT / split).mkdir(parents=True, exist_ok=True)
        for cond in ("K1", "K2", "K3"):
            quad = camera_quad(cond, split, rng_pose)
            ref_name = f"s{split[0]}_{cond}_ref.jpg"
            ref = compose(render_page((0,) * 6, "", cond, sess, rng), quad, cond, sess, rng)
            cv2.imwrite(str(OUT / split / ref_name), ref, [cv2.IMWRITE_JPEG_QUALITY, 88])
            for r in (x for x in rows if x["kume"] == split and x["kosul"] == cond):
                pattern = tuple(int(r[f"p{i + 1}"]) for i in range(6))
                img = compose(render_page(pattern, r["not"], cond, sess, rng), quad, cond, sess, rng)
                name = f"s{r['dosya']}"
                cv2.imwrite(str(OUT / split / name), img, [cv2.IMWRITE_JPEG_QUALITY, 88])
                out_rows.append({**r, "dosya": name, "referans": ref_name})
    with open(OUT / "labels.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    print(f"{len(out_rows)} sentetik görüntü + 6 referans -> {OUT}")


if __name__ == "__main__":
    main()
