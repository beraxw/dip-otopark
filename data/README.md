# Veri

Durum: gerçek çekim planı ve etiketleri hazır, ancak fotoğraflar çekilmedi; `data/gelistirme/` ve
`data/test/` boştur. Rapordaki ölçümler `data/sentetik/` altındaki bilgisayarda üretilmiş görüntülerden
gelir; o kümenin açıklaması `data/sentetik/README.md` içindedir. Aşağıdaki bölümler gerçek çekim planını anlatır.

## Nasıl üretilir

- **Malzeme:** `data/sablon/otopark_sablon.pdf` çıktısı (A4 yatay, altı park yeri), silgi ve küçük
  kutular, telefon.
- **Çekim:** `data/cekim_plani.md` içindeki sırayla. Her koşulda önce boş şablon (referans), sonra
  düzenler çekilir. Şablonun siyah çerçevesinin tamamı karede görünmelidir.
- **Koşullar:**
  - K1: eşit ışık, kamera tam üstten.
  - K2: yandan sert ışık, şablona gölge düşer; kamera üstten.
  - K3: loş ışık, kamera yaklaşık 25–30 derece eğik.
- **Adet:** 20 düzen × 3 koşul = 60 etiketli fotoğraf, ayrıca koşul başına bir boş referans (6 fotoğraf).
- **Çeken, tarih, cihaz:** (doldurulacak)

## Etiket biçimi

`data/labels.csv`, her satır bir fotoğraf:

| Sütun | Anlamı |
|---|---|
| dosya | fotoğrafın adı (`g_` geliştirme, `t_` test; koşul; düzen numarası) |
| kume | `gelistirme` ya da `test` |
| kosul | K1, K2, K3 |
| duzen | 1–20 arası düzen numarası |
| p1 … p6 | park yeri dolu ise 1, boş ise 0. P1 P2 P3 üst sıra soldan sağa, P4 P5 P6 alt sıra; siyah kare sol üstte |
| referans | aynı oturum ve koşulda çekilen boş şablon fotoğrafı |
| not | o düzene özel yerleştirme talimatı |

Etiketler `tools/make_plan.py` ile nesneler yerleştirilmeden önce üretilir; çekimde plan uygulanır.

**Taşan nesne kuralı (testten önce sabitlendi):** bir nesne komşu park yerinin çizgisinin üstüne
taşıyorsa, nesnenin büyük kısmının bulunduğu park yeri dolu, komşusu boş sayılır.

**Yanıltıcı örnekler:** tamamen boş düzen ve iki sıra arasındaki şeride konmuş, hiçbir park yerine
ait olmayan nesne içeren düzenler vardır (`not` sütunu).

## Geliştirme ve test ayrımı

- Düzen 1–14 geliştirme (42 fotoğraf, %70), düzen 15–20 test (18 fotoğraf, %30).
- Test düzenleri geliştirmede hiç kullanılmaz ve ayrı bir oturumda çekilir.
- Eşikler yalnızca geliştirme kümesinde seçilir. Test sonuçlarına bakıp parametre değiştirilirse
  yeni test verisi toplanır.

## Dosyalar

- `data/gelistirme/`, `data/test/`: fotoğraflar (`tools/import_photos.py` ile adlandırılır).
- `data/sablon/`: yazdırılacak şablon.
