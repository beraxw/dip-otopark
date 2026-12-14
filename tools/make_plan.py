"""Çekim planını ve etiket dosyasını üretir.

  python tools/make_plan.py
Çıktı: data/labels.csv (etiketler) ve data/cekim_plani.md (çekerken takip edilecek liste)

20 farklı doluluk düzeni sabit tohumla seçilir. Düzen 1-14 geliştirme,
15-20 test kümesidir; test düzenleri geliştirmede hiç görülmez ve ayrı bir
oturumda çekilir. Etiketler nesneler yerleştirilmeden ÖNCE bellidir.
"""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONDITIONS = {
    "K1": "Eşit ışık (tavan lambası ya da gündüz), kamera tam üstten",
    "K2": "Yandan sert ışık (masa lambası ya da telefon feneri), şablona gölge düşsün; kamera üstten",
    "K3": "Loş ışık, kamera eğik (yaklaşık 25-30 derece)",
}
N_DEV = 14

rng = random.Random(8)
patterns = [(0,) * 6, (1,) * 6]                      # tamamen boş ve tamamen dolu mutlaka olsun
pool = [tuple((n >> i) & 1 for i in range(6)) for n in range(1, 63)]
rng.shuffle(pool)
patterns += pool[:18]
rng.shuffle(patterns)

# Sağ/sol komşusu boş olan dolu bir park yeri: taşan nesne için aday
NEIGHBOURS = {0: [1], 1: [0, 2], 2: [1], 3: [4], 4: [3, 5], 5: [4]}


def overflow_note(pattern):
    for i, v in enumerate(pattern):
        for j in NEIGHBOURS[i]:
            if v == 1 and pattern[j] == 0:
                return f"P{i + 1} nesnesi P{j + 1} çizgisinin üstüne taşsın (P{j + 1} boş sayılır)"
    return ""


notes = {}
# Taşan nesne: uygun komşusu olan düzenlerden geliştirmede 4, testte 2 tane
dev_ok = [n for n in range(1, N_DEV + 1) if overflow_note(patterns[n - 1])]
test_ok = [n for n in range(N_DEV + 1, 21) if overflow_note(patterns[n - 1])]
overflow_ids = dev_ok[::max(1, len(dev_ok) // 4)][:4] + test_ok[:2]
distractor_ids = [3, 7, 12, 17]
for n in overflow_ids:
    notes[n] = overflow_note(patterns[n - 1])
for n in distractor_ids:
    extra = "İki sıra arasındaki boş şeride kalem ya da kâğıt parçası koy (yanıltıcı nesne)"
    notes[n] = (notes.get(n, "") + " " + extra).strip()

rows = []
for split, prefix, ids in (("gelistirme", "g", range(1, N_DEV + 1)), ("test", "t", range(N_DEV + 1, 21))):
    for cond in CONDITIONS:
        for n in ids:
            p = patterns[n - 1]
            rows.append({"dosya": f"{prefix}_{cond}_d{n:02d}.jpg", "kume": split, "kosul": cond, "duzen": n,
                         **{f"p{i + 1}": p[i] for i in range(6)},
                         "referans": f"{prefix}_{cond}_ref.jpg", "not": notes.get(n, "")})

with open(ROOT / "data" / "labels.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

md = ["# Çekim planı", "",
      "Her koşulda önce BOŞ şablonu çek (referans), sonra düzenleri sırayla çek. Sırayı bozma;",
      "`tools/import_photos.py` fotoğrafları çekim sırasına göre adlandırır.", "",
      "Park yerleri: P1 P2 P3 üst sıra (soldan sağa), P4 P5 P6 alt sıra. Siyah kare sol üstte.", ""]
for split, title, ids in (("gelistirme", "Oturum 1 — geliştirme (45 fotoğraf)", range(1, N_DEV + 1)),
                          ("test", "Oturum 2 — test (21 fotoğraf, başka gün ya da başka masa)", range(N_DEV + 1, 21))):
    md += [f"## {title}", ""]
    for cond, desc in CONDITIONS.items():
        md += [f"### {cond}: {desc}", "", "| Sıra | Düzen | Dolu park yerleri | Not |", "|---|---|---|---|",
               "| 1 | referans | hiçbiri (boş şablon) | |"]
        for k, n in enumerate(ids, start=2):
            p = patterns[n - 1]
            full = ", ".join(f"P{i + 1}" for i in range(6) if p[i]) or "hiçbiri"
            md.append(f"| {k} | {n} | {full} | {notes.get(n, '')} |")
        md.append("")
(ROOT / "data" / "cekim_plani.md").write_text("\n".join(md), encoding="utf-8")
print(f"{len(rows)} etiket satırı -> data/labels.csv, plan -> data/cekim_plani.md")
