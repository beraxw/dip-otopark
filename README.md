# Masaüstü otopark doluluk tespiti

Digital Image Processing dönem projesi, konu 08. Kâğıda basılmış altı park yerinin üzerine konan
küçük nesnelerin (silgi, kutu) fotoğrafından her park yerinin boş mu dolu mu olduğunu ve boş yer
sayısını çıkarır. Yalnızca klasik görüntü işleme kullanır; öğrenilen model, OCR ya da hazır nesne
tanıma yoktur.

## Ekip

| Ad | GitHub kullanıcı adı | Sorumluluk |
|---|---|---|
| Muhammed Bera Öztürk (231450001) | beraxw | Projenin tamamı. Yapay zekâ katkısı `YapayZeka.md` içinde kayıtlıdır. |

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

Repodaki sentetik veriyle, olduğu gibi çalışır:

```bash
# Tek görüntü, bütün ara çıktılarla
python -m src.run --goruntu data/sentetik/gelistirme/sg_K2_d05.jpg \
    --referans data/sentetik/gelistirme/sg_K2_ref.jpg --cikti results/sentetik/ornek

# Geliştirme kümesinde parametre karşılaştırma deneyi
python -m src.evaluate --veri data/sentetik --kume gelistirme --tara

# config.json ile ölçüm (geliştirme / son test); rapordaki sayıları yeniden üretir
python -m src.evaluate --veri data/sentetik --kume gelistirme
python -m src.evaluate --veri data/sentetik --kume test

# Kodun çalıştığını sentetik sahnelerle sınama (ölçüm değildir)
python tests/synthetic_check.py
```

Gerçek çekim yapılırsa (bu fotoğraflar repoda yoktur, komutlar şu an çalışmaz):

```bash
python -m src.run --goruntu data/gelistirme/g_K1_d03.jpg \
    --referans data/gelistirme/g_K1_ref.jpg --cikti results/ornek
python -m src.evaluate --kume gelistirme --tara
python -m src.evaluate --kume gelistirme
python -m src.evaluate --kume test
```

`src.run` şu dosyaları üretir: orijinal, ikili görüntü, bulunan çerçeve, düzeltilmiş görüntü,
kenar ya da fark maskesi ve park yerleri işaretlenmiş sonuç.

## Veri

Kullanılan veri sentetiktir: `data/sentetik/README.md`. Gerçek çekim için plan ve etiket biçimi
`data/README.md` içindedir; o çekim yapılmamıştır. Şablon
`python tools/make_template.py`, çekim planı ve etiketler `python tools/make_plan.py` ile üretilir.

## Durum ve bilinen sınırlamalar

- **Gerçek fotoğraf yok.** Bütün ölçümler bilgisayarda üretilmiş sentetik görüntülerdendir
  (`data/sentetik/`, üretici: `tools/make_synthetic.py`). Yönerge sentetik veriyi gerçek çekimin yerine
  saymıyor; sonuçlar gerçek bir düzenekteki başarıyı göstermez. `config.json` içindeki eşikler sentetik
  geliştirme kümesinde seçildi.
- Sentetik test kümesinde (18 görüntü) F1: kenar 0,942, fark 0,980. Ayrıntı ve hata analizi `Rapor.md` içinde.
- Komşu park yerinin çizgisine taşan nesnelerde iki yöntem de yanılıyor; en büyük hata kaynağı bu.
- `fark` yöntemi, referans alındıktan sonra değişen ışığı ya da komşuya düşen gölgeyi doluluk sanar.
- `kenar` yöntemi düşük kontrastlı, kâğıtla aynı tonda nesneleri kaçırabilir.
- Şablonun çerçevesi nesneyle ya da elle kapanırsa hizalama başarısız olur; bu durumda fotoğraf
  "şablon bulunamadı" olarak raporlanır.
