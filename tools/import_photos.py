"""Telefondan aktarılan fotoğrafları plan sırasına göre adlandırıp data/ altına koyar.

  python tools/import_photos.py --kaynak ~/Desktop/oturum1 --kume gelistirme
  python tools/import_photos.py --kaynak ~/Desktop/oturum2 --kume test

Kaynak klasördeki fotoğraflar dosya adına göre sıralanır (iPhone adları çekim
sırasını korur) ve çekim planındaki sıraya eşlenir: her koşul için önce
referans, sonra düzenler. HEIC dosyaları macOS `sips` ile JPEG'e çevrilir.
Sayı tutmazsa hiçbir şey kopyalanmaz. --kosul ile tek koşul aktarılabilir.
"""
import argparse
import csv
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT = {".jpg", ".jpeg", ".png", ".heic"}

ap = argparse.ArgumentParser()
ap.add_argument("--kaynak", required=True, help="fotoğrafların bulunduğu klasör")
ap.add_argument("--kume", required=True, choices=["gelistirme", "test"])
ap.add_argument("--kosul", choices=["K1", "K2", "K3"], help="yalnızca bu koşulu aktar")
args = ap.parse_args()

with open(ROOT / "data" / "labels.csv", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if r["kume"] == args.kume and (not args.kosul or r["kosul"] == args.kosul)]

targets, seen = [], set()
for r in rows:                       # labels.csv zaten koşul, sonra düzen sırasında
    if r["referans"] not in seen:
        seen.add(r["referans"])
        targets.append(r["referans"])
    targets.append(r["dosya"])

src = sorted(p for p in Path(args.kaynak).expanduser().iterdir() if p.suffix.lower() in EXT)
if len(src) != len(targets):
    raise SystemExit(f"Sayı tutmuyor: klasörde {len(src)} fotoğraf var, plan {len(targets)} bekliyor. Hiçbir şey kopyalanmadı.")

dest = ROOT / "data" / args.kume
dest.mkdir(parents=True, exist_ok=True)
for s, name in zip(src, targets):
    out = dest / name
    if s.suffix.lower() in {".jpg", ".jpeg"}:
        shutil.copy2(s, out)
    else:
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "90", str(s), "--out", str(out)],
                       check=True, capture_output=True)
    print(f"{s.name} -> {out.relative_to(ROOT)}")
print(f"{len(targets)} fotoğraf aktarıldı. İlk birkaçını açıp düzenle eşleştiğini gözle kontrol et.")
