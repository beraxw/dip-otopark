"""Yazdırılacak otopark şablonunu üretir (A4 yatay, 300 dpi).

  python tools/make_template.py
Çıktı: data/sablon/otopark_sablon.pdf ve .png
Yazdırırken ölçek fark etmez (sayfaya sığdır da olur); hizalama çerçeveye göre yapılır.
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.template import draw_template  # noqa: E402

out = ROOT / "data" / "sablon"
out.mkdir(parents=True, exist_ok=True)
img = Image.fromarray(draw_template())
img.save(out / "otopark_sablon.png", dpi=(300, 300))
img.convert("RGB").save(out / "otopark_sablon.pdf", resolution=300)
print(f"kaydedildi: {out}/otopark_sablon.pdf")
