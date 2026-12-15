"""Etiketli veri üzerinde ölçüm ve eşik taraması.

  python -m src.evaluate --kume gelistirme --tara   # parametre karşılaştırma deneyi
  python -m src.evaluate --kume gelistirme          # config.json ile ölçüm
  python -m src.evaluate --kume test                # SON test (parametreler dondurulduktan sonra)

Pozitif sınıf "dolu"dur. Kesinlik = doğru dolu / dolu denenler,
duyarlılık = doğru dolu / gerçekte dolu olanlar, F1 = ikisinin harmonik ortalaması.
Şablonu bulunamayan fotoğraf ayrıca sayılır ve altı park yeri de "boş" tahmin edilmiş kabul edilir.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import cv2

from .align import find_sheet
from .occupancy import decide, draw_result, edge_density, reference_diff
from .run import ROOT, load_params
from .template import N_SPOTS

DATA = ROOT / "data"        # --veri ile değişir (ör. data/sentetik)
OUT = ROOT / "results"      # --veri verilirse results/<klasör adı>

# --tara ile denenen parametre seçenekleri
SWEEP = {
    "kenar": {
        "variants": [{"canny_dusuk": 40, "canny_yuksek": 120}, {"canny_dusuk": 80, "canny_yuksek": 200}],
        "thresholds": [0.001, 0.002, 0.003, 0.006, 0.010, 0.015, 0.020, 0.030],
    },
    "fark": {
        "variants": [{"fark_esigi": 20}, {"fark_esigi": 30}, {"fark_esigi": 45}],
        "thresholds": [0.01, 0.02, 0.03, 0.05, 0.10, 0.15, 0.20, 0.30],
    },
}


def load_rows(split: str) -> list[dict]:
    """data/labels.csv içinden istenen kümenin, dosyası mevcut olan satırlarını okur."""
    rows, missing = [], 0
    with open(DATA / "labels.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["kume"] != split:
                continue
            if not (DATA / split / row["dosya"]).exists():
                missing += 1
                continue
            row["etiket"] = [int(row[f"p{i + 1}"]) for i in range(N_SPOTS)]
            rows.append(row)
    if missing:
        print(f"uyarı: {missing} fotoğraf henüz klasörde yok, atlandı")
    return rows


def prf(tp: int, fp: int, fn: int) -> tuple[float, float, float]:
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f


def counts(pairs) -> tuple[int, int, int]:
    """(tahmin, etiket) çiftlerinden TP, FP, FN sayar."""
    tp = sum(1 for p, y in pairs if p == 1 and y == 1)
    fp = sum(1 for p, y in pairs if p == 1 and y == 0)
    fn = sum(1 for p, y in pairs if p == 0 and y == 1)
    return tp, fp, fn


class Canons:
    """Düzeltilmiş görüntüleri bir kez hesaplayıp saklar."""

    def __init__(self, split: str):
        self.dir = DATA / split
        self.cache: dict[str, object] = {}

    def get(self, name: str):
        if name not in self.cache:
            img = cv2.imread(str(self.dir / name))
            al = find_sheet(img) if img is not None else None
            self.cache[name] = al.canon if al is not None else None
        return self.cache[name]


def ratios_for(method: str, variant: dict, row: dict, canons: Canons):
    canon = canons.get(row["dosya"])
    if canon is None:
        return None
    if method == "kenar":
        return edge_density(canon, variant)[0]
    ref = canons.get(row["referans"])
    if ref is None:
        return None
    return reference_diff(canon, ref, variant)[0]


def predict(ratios, threshold: float) -> list[int]:
    return [0] * N_SPOTS if ratios is None else decide(ratios, threshold)


def sweep(split: str) -> None:
    rows, canons = load_rows(split), Canons(split)
    lines = [f"# Parametre karşılaştırma deneyi ({split} kümesi, {len(rows)} fotoğraf)", "",
             "| Yöntem | Parametre | Eşik | Kesinlik | Duyarlılık | F1 |", "|---|---|---|---|---|---|"]
    for method, cfg in SWEEP.items():
        for variant in cfg["variants"]:
            all_ratios = [ratios_for(method, variant, r, canons) for r in rows]
            for thr in cfg["thresholds"]:
                pairs = [(p, y) for ra, r in zip(all_ratios, rows) for p, y in zip(predict(ra, thr), r["etiket"])]
                p, rc, f = prf(*counts(pairs))
                desc = ", ".join(f"{k}={v}" for k, v in variant.items())
                lines.append(f"| {method} | {desc} | {thr:.3f} | {p:.3f} | {rc:.3f} | {f:.3f} |")
    out = OUT / f"{split}_esik_taramasi.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nkaydedildi: {out}")


def evaluate(split: str) -> None:
    rows, canons, params = load_rows(split), Canons(split), load_params()
    fail_dir = OUT / split / "hatali"
    fail_dir.mkdir(parents=True, exist_ok=True)
    lines = [f"# Ölçüm sonuçları ({split} kümesi, {len(rows)} fotoğraf)", ""]
    unaligned = [r["dosya"] for r in rows if canons.get(r["dosya"]) is None]
    lines += [f"Şablonu bulunamayan fotoğraf: {len(unaligned)}" + (f" ({', '.join(unaligned)})" if unaligned else ""), ""]

    for method in ("kenar", "fark"):
        p = params[method]
        variant = {k: v for k, v in p.items() if k != "esik"}
        preds, per_image = [], []
        for r in rows:
            ratios = ratios_for(method, variant, r, canons)
            pred = predict(ratios, p["esik"])
            preds.append(pred)
            per_image.append(ratios)
            canon = canons.get(r["dosya"])
            if pred != r["etiket"] and canon is not None and ratios is not None:
                cv2.imwrite(str(fail_dir / f"{Path(r['dosya']).stem}_{method}.jpg"), draw_result(canon, ratios, pred))

        lines += [f"## Yöntem: {method} ({', '.join(f'{k}={v}' for k, v in p.items())})", "",
                  "| Grup | Kesinlik | Duyarlılık | F1 |", "|---|---|---|---|"]
        for i in range(N_SPOTS):
            pr, rc, f = prf(*counts([(pd[i], r["etiket"][i]) for pd, r in zip(preds, rows)]))
            lines.append(f"| P{i + 1} | {pr:.3f} | {rc:.3f} | {f:.3f} |")
        for cond in sorted({r["kosul"] for r in rows}):
            pairs = [(a, b) for pd, r in zip(preds, rows) if r["kosul"] == cond for a, b in zip(pd, r["etiket"])]
            pr, rc, f = prf(*counts(pairs))
            lines.append(f"| Koşul {cond} | {pr:.3f} | {rc:.3f} | {f:.3f} |")
        pr, rc, f = prf(*counts([(a, b) for pd, r in zip(preds, rows) for a, b in zip(pd, r["etiket"])]))
        lines.append(f"| Tümü | {pr:.3f} | {rc:.3f} | {f:.3f} |")
        mae = sum(abs(pd.count(0) - r["etiket"].count(0)) for pd, r in zip(preds, rows)) / max(1, len(rows))
        wrong = sum(1 for pd, r in zip(preds, rows) if pd != r["etiket"])
        lines += ["", f"Boş yer sayısı ortalama mutlak hatası: {mae:.2f} park yeri",
                  f"En az bir park yeri yanlış olan fotoğraf: {wrong}/{len(rows)}", ""]

    out = OUT / f"{split}_olcum.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"kaydedildi: {out}  |  hatalı örnekler: {fail_dir}/")


def main() -> None:
    ap = argparse.ArgumentParser(description="Otopark doluluk tespiti ölçümü")
    ap.add_argument("--kume", choices=["gelistirme", "test"], default="gelistirme")
    ap.add_argument("--tara", action="store_true", help="parametre/eşik karşılaştırma tablosu üret")
    ap.add_argument("--veri", default="data", help="labels.csv ve küme klasörlerini içeren klasör (ör. data/sentetik)")
    args = ap.parse_args()
    global DATA, OUT
    DATA = ROOT / args.veri
    if DATA != ROOT / "data":
        OUT = ROOT / "results" / DATA.name
    if args.tara and args.kume == "test":
        raise SystemExit("Eşik taraması test kümesinde yapılmaz; parametreler yalnızca geliştirme verisinde seçilir.")
    OUT.mkdir(parents=True, exist_ok=True)
    sweep(args.kume) if args.tara else evaluate(args.kume)


if __name__ == "__main__":
    main()
