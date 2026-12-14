# Masaüstü otopark doluluk tespiti

Digital Image Processing dönem projesi, konu 08. Kâğıda basılmış altı park yerinin üzerine konan
küçük nesnelerin (silgi, kutu) fotoğrafından her park yerinin boş mu dolu mu olduğunu ve boş yer
sayısını çıkarır. Yalnızca klasik görüntü işleme kullanır; öğrenilen model, OCR ya da hazır nesne
tanıma yoktur.

## Ekip

| Ad | GitHub kullanıcı adı | Sorumluluk |
|---|---|---|
| (doldurulacak) | (doldurulacak) | (doldurulacak) |

## Yöntem özeti

1. **Hizalama** (`src/align.py`): gri + Gauss bulanıklaştırma, uyarlamalı ve Otsu ikilileştirme,
   koyu bileşenlerin dış konturu, dışbükey zarf ve çokgen yaklaşımıyla dört köşeli adaylar. Her aday
   homografiyle üstten görünüşe çevrilir; çerçeve ve köşedeki yön işaretinin koyuluğuna bakılarak
   en iyi aday ve doğru dönüş seçilir.
2. **Doluluk ölçümü** (`src/occupancy.py`), karşılaştırılan iki yöntem:
   - `kenar`: park yerinin iç bölgesindeki Canny kenar piksellerinin oranı. Referans gerektirmez.
   - `fark`: aynı koşulda çekilmiş boş şablonla mutlak fark; parlaklık orta şeritteki medyanla eşitlenir,
     değişen piksellerin oranına bakılır.
3. **Karar**: oran eşiği aşarsa park yeri dolu. Eşikler yalnızca geliştirme verisinde seçilir ve
   `config.json` içinde dondurulur.

## Kurulum

Python 3.11 veya üzeri.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Çalıştırma

```bash
# Tek fotoğraf, bütün ara çıktılarla
python -m src.run --goruntu data/gelistirme/g_K1_d03.jpg \
    --referans data/gelistirme/g_K1_ref.jpg --cikti results/ornek

# Geliştirme verisinde parametre karşılaştırma deneyi
python -m src.evaluate --kume gelistirme --tara

# config.json ile ölçüm (geliştirme / son test)
python -m src.evaluate --kume gelistirme
python -m src.evaluate --kume test

# Kodun çalıştığını sentetik sahnelerle sınama (ölçüm değildir)
python tests/synthetic_check.py
```

`src.run` şu dosyaları üretir: orijinal, ikili görüntü, bulunan çerçeve, düzeltilmiş görüntü,
kenar ya da fark maskesi ve park yerleri işaretlenmiş sonuç.

## Veri

Veriyi ekip üretir; ayrıntı ve etiket biçimi `data/README.md` içindedir. Şablon
`python tools/make_template.py`, çekim planı ve etiketler `python tools/make_plan.py` ile üretilir.

## Durum ve bilinen sınırlamalar

- Gerçek fotoğraflar henüz çekilmedi; `results/` klasöründe ölçüm yok. Koddaki eşikler başlangıç
  değeridir, geliştirme verisiyle ayarlanacaktır.
- Kod yalnızca `tests/synthetic_check.py` ile üretilen sentetik sahnelerde denendi. Bu sahneler
  gerçek çekimin yerine geçmez ve rapora sonuç olarak yazılmaz.
- `fark` yöntemi, referans çekildikten sonra değişen yerel gölgeyi doluluk sanar (sentetik denemede
  gözlendi; gerçek veride ölçülecek).
- `kenar` yöntemi düz renkli, kâğıtla aynı tonda nesnelerde az kenar bulur.
- Şablonun çerçevesi nesneyle ya da elle kapanırsa hizalama başarısız olur; bu durumda fotoğraf
  "şablon bulunamadı" olarak raporlanır.
