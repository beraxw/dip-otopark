"""Tek bir fotoğrafı işler ve bütün ara çıktıları kaydeder.

Örnek:
  python -m src.run --goruntu data/gelistirme/g_K1_d03.jpg \
      --referans data/gelistirme/g_K1_ref.jpg --cikti results/ornek
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2

from .align import find_sheet
from .occupancy import DEFAULT_PARAMS, decide, draw_result, edge_density, reference_diff

ROOT = Path(__file__).resolve().parent.parent


def load_params(path: Path | None = None) -> dict:
    """config.json varsa oradaki parametreleri, yoksa varsayılanları döndürür."""
    path = path or ROOT / "config.json"
    params = {k: dict(v) for k, v in DEFAULT_PARAMS.items()}
    if path.exists():
        for k, v in json.loads(path.read_text(encoding="utf-8")).items():
            params.setdefault(k, {}).update(v)
    return params


def main() -> None:
    ap = argparse.ArgumentParser(description="Tek fotoğrafta otopark doluluk tespiti")
    ap.add_argument("--goruntu", required=True, help="işlenecek fotoğraf")
    ap.add_argument("--referans", help="aynı koşulda çekilmiş boş şablon (fark yöntemi için)")
    ap.add_argument("--cikti", default="results/ornek", help="çıktı klasörü")
    args = ap.parse_args()

    params = load_params()
    out = Path(args.cikti)
    out.mkdir(parents=True, exist_ok=True)
    stem = Path(args.goruntu).stem

    image = cv2.imread(args.goruntu)
    if image is None:
        raise SystemExit(f"Görüntü okunamadı: {args.goruntu}")
    al = find_sheet(image)
    if al is None:
        raise SystemExit("Şablon bulunamadı (çerçeve görünmüyor ya da hizalama puanı düşük).")

    marked = image.copy()
    cv2.polylines(marked, [al.quad.astype("int32")], True, (0, 140, 255), max(3, image.shape[1] // 400))
    cv2.imwrite(str(out / f"{stem}_1_orijinal.jpg"), image)
    cv2.imwrite(str(out / f"{stem}_2_ikili.png"), al.binary)
    cv2.imwrite(str(out / f"{stem}_3_cerceve.jpg"), marked)
    cv2.imwrite(str(out / f"{stem}_4_duzeltilmis.jpg"), al.canon)

    ratios, edges = edge_density(al.canon, params["kenar"])
    dec = decide(ratios, params["kenar"]["esik"])
    cv2.imwrite(str(out / f"{stem}_5_kenar.png"), edges)
    cv2.imwrite(str(out / f"{stem}_6_sonuc_kenar.jpg"), draw_result(al.canon, ratios, dec))
    print(f"hizalama puanı: {al.score:.2f}")
    print("kenar :", dec, [round(r, 3) for r in ratios])

    if args.referans:
        ref_img = cv2.imread(args.referans)
        ref = find_sheet(ref_img) if ref_img is not None else None
        if ref is None:
            raise SystemExit("Referans görüntüde şablon bulunamadı.")
        ratios, mask = reference_diff(al.canon, ref.canon, params["fark"])
        dec = decide(ratios, params["fark"]["esik"])
        cv2.imwrite(str(out / f"{stem}_5_fark.png"), mask)
        cv2.imwrite(str(out / f"{stem}_6_sonuc_fark.jpg"), draw_result(al.canon, ratios, dec))
        print("fark  :", dec, [round(r, 3) for r in ratios])
    print(f"çıktılar: {out}/")


if __name__ == "__main__":
    main()
