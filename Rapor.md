# Rapor — Masaüstü otopark doluluk tespiti (konu 08)

> **Veri hakkında:** Bu rapordaki bütün sayılar bilgisayarda üretilmiş **sentetik** görüntülerden
> elde edilmiştir (`data/sentetik/`). Telefonla çekilmiş gerçek fotoğraf yoktur. Yönerge sentetik veriyi
> gerçek çekimin yerine saymıyor; sonuçlar bu sınırla okunmalıdır ve gerçek bir masaüstü düzeneğindeki
> başarıyı göstermez.

## 1. Problem

Kâğıda çizilmiş altı park yerinin üstten görüntüsünden her park yerinin boş mu dolu mu olduğunu ve boş yer
sayısını bulmak. İleri hedef: gölgede ve park çizgisini taşan nesnelerde kararlı sonuç.

## 2. Yöntem ve gerekçe

**Hizalama.** Kamera açısı değişse de park yerleri hep aynı piksellere düşsün diye önce şablon bulunup üstten
görünüşe çevrilir: gri seviye, Gauss bulanıklaştırma, uyarlamalı ve Otsu ikilileştirme, koyu bileşenlerin dış
konturu, dışbükey zarf, dört köşeli çokgen yaklaşımı ve homografi. Birden çok aday çıkabildiği için her aday
düzeltilir ve çerçeve ile köşedeki yön işaretinin koyuluğuna göre puanlanır; en yüksek puanlı aday ve dönüş
seçilir. Puan eşiğin altındaysa görüntü "şablon bulunamadı" olarak reddedilir.

**Doluluk.** Her park yerinin çizgiden 6 mm içeride kalan bölgesinde iki ayrı ölçü hesaplanır:

- *Kenar yoğunluğu:* Canny kenar piksellerinin oranı. Referans görüntü gerektirmez.
- *Referans farkı:* aynı koşuldaki boş şablonla mutlak fark; genel parlaklık orta şeritteki medyanla
  eşitlenir, eşiği aşan piksellerin oranına bakılır, küçük lekeler morfolojik açmayla temizlenir.

Oran karar eşiğini aşarsa park yeri dolu sayılır. Öğrenilen sınıflandırıcı yoktur; bütün eşikler sabittir.

İki yöntemin seçilme nedeni literatürdeki bir iddiayı sınamaktır: bir patent (Literatur.md, kaynak 5) kenar
yaklaşımının gölgeye arka plan farkından daha dayanıklı olduğunu öne sürüyor ama ölçüm vermiyor.

## 3. Veri

60 sentetik görüntü: 20 düzen × 3 koşul. Düzen 1–14 geliştirme (42 görüntü), düzen 15–20 test (18 görüntü).
Koşullar: K1 eşit ışık; K2 yandan ışık ve nesne gölgeleri; K3 loş ışık, eğik kamera, yüksek gürültü.
Zorlaştırıcılar: gölge, bakış açısı, komşu çizgiye taşan nesne (altı düzen), park yerleri dışında yanıltıcı
nesne (dört düzen), kâğıda yakın tonda düşük kontrastlı nesne, tamamen boş düzen. Ayrıntı:
`data/sentetik/README.md`.

Etiketler düzenler üretilmeden önce `tools/make_plan.py` ile belirlenmiştir. Taşan nesnede kural: nesnenin
büyük kısmının bulunduğu park yeri dolu, komşusu boş.

## 4. Karşılaştırmalı deney (yalnızca geliştirme kümesi)

Her yöntem için ön parametre ve karar eşiği tarandı. Tam tablo: `results/sentetik/gelistirme_esik_taramasi.md`.

| Yöntem | Parametre | Karar eşiği | Kesinlik | Duyarlılık | F1 |
|---|---|---|---|---|---|
| kenar | Canny 40/120 | 0,002 | 0,936 | 0,954 | 0,945 |
| kenar | Canny 40/120 | **0,003** | 0,954 | 0,954 | **0,954** |
| kenar | Canny 40/120 | 0,006 | 0,980 | 0,907 | 0,942 |
| kenar | Canny 40/120 | 0,010 | 0,989 | 0,824 | 0,899 |
| kenar | Canny 80/200 | 0,003 | 0,967 | 0,824 | 0,890 |
| fark | fark eşiği 20 | 0,03 | 0,973 | 1,000 | 0,986 |
| fark | fark eşiği 20 | **0,05** | 0,982 | 1,000 | **0,991** |
| fark | fark eşiği 20 | 0,10 | 0,981 | 0,935 | 0,957 |
| fark | fark eşiği 30 | 0,03 | 0,981 | 0,954 | 0,967 |
| fark | fark eşiği 45 | 0,05 | 0,979 | 0,861 | 0,916 |

Gözlemler:

- Canny eşikleri yükseltilince (80/200) duyarlılık 0,954'ten 0,824'e düşüyor: düşük kontrastlı nesnelerin
  kenarları kayboluyor.
- Fark eşiği büyüdükçe duyarlılık düşüyor (20 → 45: 1,000 → 0,861); açık renkli nesneler kâğıttan az
  farklı olduğu için eleniyor.
- İlk taramada en iyi değerler ızgaranın alt ucundaydı; ızgara aşağı doğru genişletildi ve en iyi değerlerin
  iç noktada kaldığı görüldü. Bu genişletme de yalnızca geliştirme kümesinde yapıldı.

Seçilen ve `config.json` içinde dondurulan değerler: kenar için Canny 40/120 ve eşik 0,003; fark için fark
eşiği 20 ve eşik 0,05.

## 5. Sonuçlar

Parametreler dondurulduktan sonra test kümesi bir kez çalıştırıldı; sonuçlara bakılarak değişiklik yapılmadı.
Şablon 60 görüntünün tamamında bulundu.

| Küme | Yöntem | Kesinlik | Duyarlılık | F1 | Boş yer sayısı ort. mutlak hata | Hatalı görüntü |
|---|---|---|---|---|---|---|
| Geliştirme (42) | kenar | 0,954 | 0,954 | 0,954 | 0,24 park yeri | 9/42 |
| Geliştirme (42) | fark | 0,982 | 1,000 | 0,991 | 0,05 park yeri | 2/42 |
| **Test (18)** | kenar | 0,925 | 0,961 | 0,942 | 0,22 park yeri | 5/18 |
| **Test (18)** | fark | 0,980 | 0,980 | 0,980 | 0,11 park yeri | 2/18 |

Test kümesinde koşula göre F1:

| Yöntem | K1 eşit ışık | K2 yandan ışık, gölge | K3 loş, eğik |
|---|---|---|---|
| kenar | 0,944 | 0,971 | 0,909 |
| fark | 1,000 | 0,971 | 0,970 |

Park yeri başına F1 ve hatalı görüntülerin işaretli çıktıları: `results/sentetik/test_olcum.md`,
`results/sentetik/test/hatali/`. Bir örneğin bütün ara çıktıları: `results/sentetik/ornek/`.

## 6. Hata analizi

- **Taşan nesne en büyük hata kaynağı.** Test kümesinde kenar yönteminin 5 hatalı görüntüsünden 4'ü, fark
  yönteminin 2 hatalı görüntüsünün 2'si taşan nesne içeren düzenlere (15 ve 16) ait. Geliştirmede kenar için
  9 hatalı görüntünün 6'sı, fark için 2'sinin 2'si böyle. İncelenen örneklerde nesne kendi ölçüm bölgesinin
  ucunda kaldığı için asıl park yeri boş, komşu park yeri dolu çıkıyor
  (`results/sentetik/test/hatali/st_K3_d16_kenar.jpg`). İleri hedefin bu kısmı karşılanamadı.
- **Gölge komşuya taşınca iki yöntem de yanılıyor.** `st_K2_d15_fark.jpg` örneğinde P3'teki nesnenin gölgesi
  P2'nin ölçüm bölgesine düşüyor; fark yöntemi bu koyulaşmayı dolu sayıyor; kenar yöntemi de aynı görüntüde hata veriyor.
  K2'de iki yöntemin F1'i aynı (0,971): patentteki "kenar yaklaşımı gölgeye duyarsızdır" iddiası bu veride
  doğrulanmadı.
- **Kenar yöntemi düşük kontrastta nesne kaçırıyor.** Loş ve gürültülü K3'te duyarlılık en düşük değerine
  iniyor (test 0,882); kâğıda yakın tondaki "silgi" nesnesi hiç kenar üretmeyebiliyor.
- **Fark yönteminin üstünlüğü koşullu.** Referans her koşulda aynı kamera ve aynı ışıkla üretildiği için fark
  yöntemi burada avantajlı. Referans alındıktan sonra ışık değişirse (ilk duman testinde gölgesiz referansla
  denendi) fark yöntemi boş park yerlerini dolu sayıyor.

## 7. Sınırlamalar

- Veri sentetiktir; gerçek kâğıt dokusu, parlama, mercek bozulması, odak hatası ve gerçek nesne gölgeleri yoktur.
- Geliştirme ve test aynı üretici koddan çıkar; test sonucu gerçek bağımsız oturuma göre iyimserdir.
- Test kümesi 18 görüntüdür (108 park yeri kararı); tek bir hatalı görüntü F1'i yaklaşık 0,01–0,02 oynatır.
- Zamansal filtre denenmedi (veri tek karelerden oluşuyor).

## 8. Sonraki adımlar

Gerçek çekim (`data/cekim_plani.md`) yapılıp eşiklerin gerçek geliştirme verisinde yeniden seçilmesi; taşan
nesne için ölçüm bölgesi yerine park yerinin tamamında bağlı bileşen ağırlık merkezine bakılması; gölge için
parlaklıktan bağımsız renk ölçüsü (Literatur.md, kaynak 4).

## 9. Katkılar

| Üye | Katkı |
|---|---|
| Muhammed Bera Öztürk (231450001) | Konu seçiminin onayı ve sentetik veriye geçme kararı; kodun okunması, testlerin ve ölçümün çalıştırılıp çıktıların kontrolü; dört kaynağın okunması. Kodun, deneylerin ve belgelerin yazımı yapay zekâ ile yapıldı. |

Yapay zekâ katkısı `YapayZeka.md` içinde oturum oturum kayıtlıdır.
