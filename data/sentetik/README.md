# Sentetik veri kümesi

**Bu klasördeki görüntüler telefonla çekilmiş fotoğraf değildir.** Tamamı
`tools/make_synthetic.py` ile bilgisayarda üretilmiştir: yazdırılabilir şablonun çizimi üzerine
bilgisayarda çizilmiş nesneler yerleştirilir, sonra perspektif, ışık, gölge ve gürültü eklenir.
Yönergeye göre bu tür veri gerçek çekimin yerine geçmez; burada ne olduğu açıkça belirtilerek kullanılmıştır.

## İçerik

- `gelistirme/`: 42 görüntü (düzen 1–14 × 3 koşul) ve 3 boş referans.
- `test/`: 18 görüntü (düzen 15–20 × 3 koşul) ve 3 boş referans.
- `labels.csv`: `data/labels.csv` ile aynı sütunlar; dosya adlarının başında `s` (sentetik) vardır.

Düzenler ve etiketler gerçek çekim planıyla aynıdır (`data/cekim_plani.md`).

## Koşulların taklidi

| Koşul | Üretimde yapılan |
|---|---|
| K1 | Eşit ışık, kamera üstten, düşük gürültü. |
| K2 | Parlaklık bir kenardan ötekine %32 düşer; her nesne yana doğru yaklaşık 20 mm uzunluğunda gölge atar. Referans görüntüde nesne olmadığı için bu gölgeler de yoktur. |
| K3 | Genel parlaklık %60, kamera eğik (üst kenar kısalır), gürültü yaklaşık iki katı. |

Nesne türleri: renkli kutu, renkli yuvarlak kapak, kâğıda yakın tonda düşük kontrastlı "silgi", düz koyu
dikdörtgen. Plandaki notlara göre bazı düzenlerde bir nesne komşu park yerinin çizgisine taşar, bazılarında
iki sıra arasına kalem benzeri yanıltıcı bir nesne konur.

## Geliştirme ve test ayrımı

İki "oturum" farklı rastgele tohum, farklı masa rengi, farklı kamera konumu ve ters yönde gölge kullanır.
Test düzenleri geliştirmede yoktur. Yine de iki küme aynı üretici koddan çıkar; nesne türleri ve gürültü
modeli ortaktır. Bu yüzden test sonucu, gerçek ve bağımsız bir çekim oturumundaki sonuçtan daha iyimserdir.

## Yeniden üretme

```bash
python tools/make_synthetic.py
```

Tohumlar sabit olduğu için aynı görüntüler yeniden oluşur.
