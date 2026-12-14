"""Kodun uçtan uca çalıştığını SENTETİK görüntülerle sınar.

  python tests/synthetic_check.py [cikti_klasoru]

Şablon çizimine renkli dikdörtgenler yapıştırılır, gölge ve perspektif eklenir.
Bu yalnızca bir duman testidir: gerçek çekimin yerine geçmez, sonuçları
rapora ölçüm olarak YAZILMAZ.
"""
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src import template as T  # noqa: E402
from src.align import find_sheet  # noqa: E402
from src.occupancy import DEFAULT_PARAMS, decide, draw_result, edge_density, reference_diff  # noqa: E402

rng = np.random.default_rng(3)
S = 6.0  # sentetik sayfa ölçeği, px/mm


def render(pattern, table_gray, shadow, tilt, rot180=False):
    """Bir sahne üretir: masa + sayfa + nesneler, isteğe bağlı gölge ve perspektif."""
    page = cv2.cvtColor(T.draw_template(S), cv2.COLOR_GRAY2BGR)
    for (x0, y0, x1, y1), full in zip(T.spot_rects_mm(), pattern):
        if not full:
            continue
        w, h = rng.uniform(34, 50), rng.uniform(26, 42)
        cx = (x0 + x1) / 2 + rng.uniform(-6, 6) + T.PAGE_MARGIN_MM
        cy = (y0 + y1) / 2 + rng.uniform(-5, 5) + T.PAGE_MARGIN_MM
        color = [int(c) for c in rng.integers(40, 230, 3)]
        p0 = (int((cx - w / 2) * S), int((cy - h / 2) * S))
        p1 = (int((cx + w / 2) * S), int((cy + h / 2) * S))
        cv2.rectangle(page, p0, p1, color, -1)
        cv2.rectangle(page, p0, p1, [c // 2 for c in color], 3)
    if rot180:
        page = cv2.rotate(page, cv2.ROTATE_180)
    ph, pw = page.shape[:2]
    H_out, W_out = 1500, 2000
    scene = np.full((H_out, W_out, 3), table_gray, np.uint8)
    scene = cv2.add(scene, rng.integers(0, 18, scene.shape, dtype=np.uint8))
    m = 130
    dst = np.float32([[m + tilt, m], [W_out - m - tilt, m + 20], [W_out - m + 30, H_out - m], [m - 30, H_out - m - 10]])
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), dst)
    warped = cv2.warpPerspective(page, Hm, (W_out, H_out))
    mask = cv2.warpPerspective(np.full((ph, pw), 255, np.uint8), Hm, (W_out, H_out))
    scene[mask > 0] = warped[mask > 0]
    if shadow:
        g = np.ones((H_out, W_out), np.float32)
        g[:, : W_out // 2] = 0.62                      # sol yarıya gölge
        g = cv2.GaussianBlur(g, (0, 0), 60)
        scene = (scene.astype(np.float32) * g[..., None]).astype(np.uint8)
    scene = cv2.GaussianBlur(scene, (3, 3), 0)
    return scene


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if out:
        out.mkdir(parents=True, exist_ok=True)
    cases = [("acik masa", 205, False, 0), ("koyu masa", 60, False, 0),
             ("golge", 120, True, 0), ("egik", 120, False, 170), ("egik+golge", 60, True, 170)]
    total = {"kenar": [0, 0], "fark": [0, 0]}
    failed_align = 0
    for name, table, shadow, tilt in cases:
        # Referans, gölgesiz çekilmiş boş şablon: gölge fark yöntemini zorlasın
        ref = find_sheet(render((0,) * 6, table, False, tilt))
        for k in range(6):
            pattern = tuple(int(v) for v in rng.integers(0, 2, 6))
            scene = render(pattern, table, shadow, tilt, rot180=(k % 2 == 1))
            al = find_sheet(scene)
            if al is None or ref is None:
                failed_align += 1
                print(f"{name:12s} #{k}: HIZALANAMADI")
                continue
            # 180 derece dönük sayfada etiketler de döner; işaret sayesinde düzelmeli
            r_e, _ = edge_density(al.canon)
            r_d, _ = reference_diff(al.canon, ref.canon)
            d_e = decide(r_e, DEFAULT_PARAMS["kenar"]["esik"])
            d_d = decide(r_d, DEFAULT_PARAMS["fark"]["esik"])
            for key, d in (("kenar", d_e), ("fark", d_d)):
                total[key][0] += sum(int(a == b) for a, b in zip(d, pattern))
                total[key][1] += 6
            print(f"{name:12s} #{k}: puan {al.score:.2f}  etiket {pattern}  kenar {tuple(d_e)}  fark {tuple(d_d)}")
            if out and k == 0:
                tag = name.replace("+", "_").replace(" ", "_")
                cv2.imwrite(str(out / f"{tag}_sahne.jpg"), scene)
                cv2.imwrite(str(out / f"{tag}_sonuc_kenar.jpg"), draw_result(al.canon, r_e, d_e))
                cv2.imwrite(str(out / f"{tag}_sonuc_fark.jpg"), draw_result(al.canon, r_d, d_d))
    print(f"\nhizalanamayan: {failed_align}/30")
    for key, (ok, n) in total.items():
        print(f"{key}: {ok}/{n} park yeri doğru")


if __name__ == "__main__":
    main()
