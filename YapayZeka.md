# Yapay zekâ kullanım kaydı

Bu dosyadaki oturum kayıtları yapay zekâ yardımıyla hazırlanır. Her kayıt, yalnızca belirtilen oturumun erişilebilir bağlamını kapsar. Öğrenciler kayıtları kontrol etmekten, kaynakları doğrulamaktan ve teslim edilen çalışmanın tamamını açıklayabilmekten sorumludur.

## Oturum 1 — 14 Aralık 2026

### Oturum bilgileri

- Katılan öğrenci veya öğrenciler: Muhammed Bera Öztürk 231450001
- Kullanılan araç ve biliniyorsa model: Claude Code, Claude Fable 5.2
- Çalışmanın amacı: Proje yönergesini okuyup konu seçmek ve konu 08 (masaüstü otopark doluluk tespiti) için repo iskeletini, şablonu, çekim planını ve ilk işlem zincirini kurmak.
- İlgili uygulama commit'i veya pull request: `5c6f375` – `ea565b3` arası 8 commit

### Yapay zekâ katkısı

Bu oturumda aşağıdaki dosyaların tamamını yapay zekâ yazdı; öğrenci kod yazmadı. Konu seçimi yapay zekânın önerisidir, öğrenci tarafından henüz onaylanmadı.

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| 20 konu arasından konu 08 önerisi ve gerekçesi | yöntem önerisi | — | öneri |
| Şablon geometrisi ve yazdırılabilir şablon | kod üretimi | `src/template.py`, `tools/make_template.py` | dosyaya uygulandı, çalıştırıldı (PDF üretildi, gözle kontrol edildi) |
| Çerçeve bulma ve perspektif düzeltme | kod üretimi | `src/align.py: find_sheet` | dosyaya uygulandı, yalnızca sentetik sahnelerde test edildi |
| İki doluluk yöntemi (kenar yoğunluğu, referans farkı) | kod üretimi | `src/occupancy.py` | dosyaya uygulandı, yalnızca sentetik sahnelerde test edildi |
| Tek görüntü çalıştırma ve ara çıktılar | kod üretimi | `src/run.py` | dosyaya uygulandı, sentetik bir sahnede çalıştırıldı |
| Ölçüm (kesinlik, duyarlılık, F1, boş yer hatası) ve eşik taraması | kod üretimi | `src/evaluate.py` | dosyaya uygulandı, sentetik dosyalarla çalıştırıldı; gerçek veride doğrulanmadı |
| 20 düzenlik çekim planı, etiket dosyası, geliştirme/test ayrımı | test hazırlama | `tools/make_plan.py`, `data/labels.csv`, `data/cekim_plani.md` | dosyaya uygulandı, çalıştırıldı |
| Fotoğraf aktarma ve adlandırma aracı | kod üretimi | `tools/import_photos.py` | kodu verildi, doğrulanmadı (fotoğraf yok) |
| Sentetik duman testi | test hazırlama | `tests/synthetic_check.py` | dosyaya uygulandı, çalıştırıldı |
| README ve veri açıklaması | dokümantasyon | `README.md`, `data/README.md` | dosyaya uygulandı |
| Literatür taraması: beş kaynağın bulunması, özet tablosu ve değerlendirme | literatür desteği | `Literatur.md` | dosyaya uygulandı |

### Yöntem ve ders kapsamına uygunluk

- Hizalama: Gauss bulanıklaştırma, uyarlamalı ve Otsu eşikleme, kontur, dışbükey zarf, çokgen yaklaşımı, homografi; aday seçimi için şablon bölgelerinin ortalama koyuluğu. Gerekçe: açı ve masa rengi değişse de park yerleri hep aynı piksellere düşsün.
- Doluluk: Canny kenar yoğunluğu ile boş referansa göre mutlak fark ve morfolojik açma. Gerekçe: yönergede önerilen iki yaklaşımın gölgeye karşı davranışını karşılaştırmak.
- Karar eşikleri elle seçilen sabitlerdir; eşik taraması yalnızca geliştirme kümesinde çalışır, kod test kümesinde taramayı reddeder.
- Ders sınırıyla çelişen bir öneri yapılmadı: derin öğrenme, hazır model, OCR ya da öğrenilen sınıflandırıcı yok.

### Literatür taramasına yapay zekâ katkısı

Aramaları, kaynak seçimini, özetleri ve `Literatur.md` dosyasının tamamını (tablo ve değerlendirme paragrafı) yapay zekâ yazdı. Öğrenci bu oturumda hiçbir kaynağı okumadı.

| Kaynak veya arama konusu | Yapay zekânın yaptığı işlem | Erişim ve doğrulama durumu | Literatur.md dosyasına katkı |
|---|---|---|---|
| Web araması: kenar/eşikleme tabanlı park doluluk tespiti; Bong ve ark. COINS makalesi | kaynak bulma | iki arama yapıldı; sonuçlardan patent ve makale bağlantıları alındı | — |
| Yusnita ve ark. (2012), IJIMT | kaynak bulma, özetleme | tam metin okundu (PDF indirildi). Künye PDF'teki başlıktan alındı; DOI bulunamadı | dosyaya eklendi |
| Al-Kharusi ve Al-Bahadly (2014), WJET | kaynak bulma, özetleme | tam metin, yapay zekânın görevlendirdiği yardımcı ajan tarafından okundu ve özetlendi; ana oturum metni kendisi görmedi. Künye Crossref ile doğrulandı | dosyaya eklendi |
| Almeida ve ark. (2015), PKLot | kaynak bulma, özetleme | tam metin indirildi; özet, giriş ve deney bölümünün bir kısmı okundu, tamamı okunmadı. Künye Crossref ile doğrulandı. Veri seti sayfası (lisans CC BY 4.0, 4,6 GB) yardımcı ajan tarafından okundu | dosyaya eklendi |
| True (2007), UCSD ders raporu | kaynak bulma, özetleme | tam metin okundu (PDF indirildi). Hakemli yayın değil | dosyaya eklendi |
| Zhang ve ark. (2014), US 8,923,565 B1 patenti | kaynak bulma, özetleme | Google Patents sayfasında özet ve açıklamanın ilgili bölümleri okundu; istemlerin tamamı okunmadı | dosyaya eklendi |
| Banerjee ve ark. (2011); Canny (1986); Huang ve Wang (2010) | kaynak bulma | yalnızca önerildi. Künyeler Crossref ile doğrulandı, metin ya da özet okunamadı | "okunamayan kaynaklar" listesine eklendi |
| Bong ve ark. (2008), COINS | kaynak bulma | yalnızca önerildi. PDF açılamadı; künye yalnızca arama sonucundan, doğrulanmadı | "okunamayan kaynaklar" listesine eklendi |
| Yöntem karşılaştırması ve değerlendirme paragrafı | yöntem karşılaştırma | yalnızca yukarıda okunan içeriğe dayanıyor | dosyaya eklendi |

Öğrencilerin kaynakları okuyup doğruladığı iddia edilmiyor; bu, öğrenci bölümünde ayrıca belirtilmeli.

### Doğrulama ve açık sorunlar

- Çalıştırılan: `tests/synthetic_check.py` (30 sentetik sahne: açık ve koyu masa, gölge, eğik açı, 180 derece dönük sayfa). Hizalama 30 sahnenin 30'unda başarılı. Kenar yöntemi başlangıç eşiği 0,020 iken 159/180, eşik 0,006'ya indirildikten sonra 180/180 park yerini doğru verdi. Fark yöntemi 152/180; hataların tamamı referans gölgesiz, sahne gölgeli olan durumlardaydı.
- Bu sayılar sentetik sahnelere aittir, proje sonucu değildir. Kenar eşiği sentetik sahneye bakılarak değiştirildi; gerçek geliştirme verisiyle yeniden seçilmesi gerekir.
- Çalıştırılmayan: gerçek fotoğrafla hiçbir deney, `tools/import_photos.py`, yazıcıdan çıkmış şablonla hizalama.
- Belirsizlikler: düz renkli ya da kâğıt tonundaki nesnelerde kenar yönteminin davranışı; sert gölge kenarlarının kenar yöntemini yanıltıp yanıltmayacağı; telefon fotoğrafındaki parlama.
- Eksik: `Rapor.md` henüz yok. `Literatur.md` yapay zekânın ifadeleriyle yazıldı; yönerge metnin öğrencinin kendi ifadeleriyle hazırlanmasını ve her kaynağın açılıp okunarak doğrulanmasını istiyor, bu yapılmadı.
- Doğrulanmayı bekleyen kaynak bilgileri: Yusnita ve ark. için DOI; Bong ve ark. künyesi; Al-Kharusi makalesinin yardımcı ajan özetine dayanan ayrıntıları (eşik değerleri, karar kuralı).

### Öğrencinin dolduracağı bölüm

- Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?

  Konu 08 önerisini kabul ettim; yukarıdaki "henüz onaylanmadı" ifadesi oturum anındaki durumdur. Bu oturumda üretilen kodda bir değişiklik yapmadım. Önerilen gerçek çekim planını uygulamadım (bkz. oturum 2).

- Hangi kodu ve sonucu kendimiz kontrol ettik?

  Oturumdan sonra `src/align.py`, `src/occupancy.py`, `src/evaluate.py` ve `src/run.py` dosyalarını açıp okudum. `tests/synthetic_check.py` testini ve `src.run` ile tek görüntü çalıştırmayı kendi bilgisayarımda çalıştırıp çıktılarına baktım. Kayıtta yazanlarla çelişen bir şey fark etmedim.

- Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?

  Yusnita ve ark. (2012), Al-Kharusi ve Al-Bahadly (2014), Almeida ve ark. (2015, PKLot) ve True (2007) kaynaklarını kendim açıp okudum. Zhang ve ark. (2014) patentini ve "okunamayan kaynaklar" listesindeki çalışmaları okumadım.

- Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?

  Düzeltme yapmadım. Okuduğum dört kaynakta `Literatur.md` içindeki bilgilerle çelişen bir şey fark etmedim.

- Bu oturumda ne öğrendik?

  Kâğıt nasıl düzeltiliyor (`src/align.py`):

  - Görüntü griye çevrilip hafif bulanıklaştırılıyor, sonra koyu yerler beyaz olacak şekilde siyah-beyaza indiriliyor.
  - Koyu bölgelerin dış sınırı çıkarılıyor; dört köşeye indirgenebilenler "çerçeve adayı" oluyor.
  - Dört köşe, düz bir dikdörtgenin dört köşesine eşleniyor. Bu dönüşümün adı homografi; eğik çekilmiş kâğıdı üstten bakılmış gibi yapıyor.
  - Hangi aday doğru? Düzeltilmiş görüntüde çerçevenin olması gereken yer koyu mu, hemen içi açık mı, sol üstteki kare koyu mu diye bakılıp puan veriliyor. O kare sayesinde ters duran kâğıt da doğru yöne çevriliyor.

  Dolu/boş kararı nasıl veriliyor (`src/occupancy.py`):

  - Her park yerinin çizgiden 6 mm içeride kalan bölgesine bakılıyor; çizginin kendisi ölçüme karışmasın diye.
  - Kenar yöntemi: o bölgedeki kenar piksellerinin oranı 0,003'ü geçerse dolu.
  - Fark yöntemi: boş şablonla karşılaştırılıyor; 20 gri seviyeden fazla değişen piksellerin oranı 0,05'i geçerse dolu. Önce iki görüntünün parlaklığı ortadaki boş şeride göre eşitleniyor.

  Makalelerden aklımda kalanlar:

  - Yusnita ve Al-Kharusi: zemine işaret çizip eşikleme ve morfolojiyle karar veriyorlar; ikisi de sayısal doğruluk vermiyor.
  - PKLot: aynı otoparkta %99'un üstü, hiç görülmemiş otoparkta yaklaşık %89. Yani test koşulu ayrı olmazsa sonuç iyimser çıkar.
  - True: gölge ve park yeri kenarındaki yabancı nesne tipik hata kaynağı.
  - Patent (kendisini okumadım, `Literatur.md` içindeki özetten): "kenar yöntemi gölgeye dayanıklıdır" diyor ama ölçüm vermiyor.

- Kaydı kontrol eden öğrenciler: Muhammed Bera Öztürk (231450001)

## Oturum 2 — 14 Aralık 2026

### Oturum bilgileri

- Katılan öğrenci veya öğrenciler: Muhammed Bera Öztürk 231450001
- Kullanılan araç ve biliniyorsa model: Claude Code, Claude Fable 5.2
- Çalışmanın amacı: Gerçek çekim yapılamadığı için öğrencinin isteğiyle sentetik bir veri kümesi üretmek, parametre karşılaştırma deneyini ve test ölçümünü bu kümede çalıştırmak, raporu yazmak.
- İlgili uygulama commit'i veya pull request: `c233b07`

### Yapay zekâ katkısı

Aşağıdaki işlerin tamamını yapay zekâ yaptı; öğrenci kod yazmadı ve deney çalıştırmadı. Sentetik veriye geçme kararı öğrencinindir; yapay zekâ bunun yönergedeki "gerçek çekim yerine geçmez" kuralıyla çeliştiğini ve puan kaybettirebileceğini belirtti.

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Sentetik sahne üretici (nesne türleri, nesne gölgesi, eğik kamera, gürültü) | kod üretimi | `tools/make_synthetic.py` | dosyaya uygulandı, çalıştırıldı; iki görüntü gözle kontrol edildi |
| Ölçüm koduna veri klasörü seçeneği | kod üretimi | `src/evaluate.py` (`--veri`) | dosyaya uygulandı, test edildi |
| Eşik ızgarasının alt uca genişletilmesi | sonuç yorumlama | `src/evaluate.py: SWEEP` | dosyaya uygulandı; yalnızca geliştirme kümesinde çalıştırıldı |
| Eşik seçimi ve dondurma | sonuç yorumlama | `config.json` | dosyaya uygulandı |
| Geliştirme ve test ölçümü, hatalı örneklerin kaydı | test hazırlama | `results/sentetik/` | çalıştırıldı |
| Rapor ve sentetik veri açıklaması | dokümantasyon | `Rapor.md`, `data/sentetik/README.md`, `README.md`, `data/README.md` | dosyaya uygulandı |

### Yöntem ve ders kapsamına uygunluk

- Görüntü işleme yöntemleri oturum 1 ile aynıdır; yeni yöntem eklenmedi.
- Ders sınırıyla çelişen nokta yöntemde değil veridedir: yönerge verinin ekipçe çekilmesini istiyor ve dijital üretimin gerçek çekim yerine geçmeyeceğini söylüyor. Bu çelişki giderilmedi; `Rapor.md`, `README.md` ve `data/sentetik/README.md` içinde açıkça yazıldı.
- Eşikler yalnızca geliştirme kümesindeki taramayla seçildi; test kümesi parametreler dondurulduktan sonra bir kez çalıştırıldı ve sonrasında parametre değiştirilmedi.

### Literatür taramasına yapay zekâ katkısı

Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar

- Çalıştırılan: `python -m src.evaluate --veri data/sentetik` ile geliştirme taraması, geliştirme ölçümü ve test ölçümü. Test (18 görüntü): kenar F1 0,942, fark F1 0,980; şablon 60 görüntünün tamamında bulundu.
- Hata analizindeki "taşan nesne" sayıları hatalı görüntülerin düzen numaralarından çıkarıldı; hatalı görüntülerden yalnızca ikisi (`st_K3_d16_kenar.jpg`, `st_K2_d15_fark.jpg`) gözle incelendi, diğerlerinde hangi park yerinin neden yanlış olduğu tek tek doğrulanmadı.
- Geliştirme ve test kümeleri aynı üretici koddan çıktığı için test sonucu iyimserdir; gerçek fotoğrafla hiçbir deney yapılmadı.
- Çalıştırılmayan: repo yeni bir klasöre indirilip README komutlarıyla baştan çalıştırılmadı.

### Öğrencinin dolduracağı bölüm

- Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?

  Yapay zekânın hazırladığı gerçek çekim planını (20 düzen, 3 koşul, 60 fotoğraf) uygulamadım; çekim yapamadığım için sentetik veriye geçme kararını ben verdim. Yapay zekâ bunun yönergedeki kuralla çeliştiğini ve puan kaybettirebileceğini söyledi; kararı bunu bilerek verdim.

- Hangi kodu ve sonucu kendimiz kontrol ettik?

  `tools/make_synthetic.py` ile üretilen görüntülere baktım. `python -m src.evaluate --veri data/sentetik` ölçümünü kendi bilgisayarımda çalıştırıp çıktısına baktım. Kayıtta yazan sonuçlarla çelişen bir şey fark etmedim.

- Bu oturumda ne öğrendik?

  - Genel: testte fark yöntemi 0,980, kenar yöntemi 0,942 F1 aldı.
  - Eşit ışık (K1): fark hatasız. Kenar yöntemi boş yere "dolu" dedi; sebep komşudan taşan nesne.
  - Gölge (K2): ikisi de 0,971. Patentin iddiası bizde tutmadı; gölge komşu park yerine düşünce iki yöntem de yanıldı.
  - Loş ve eğik (K3): kenar yöntemi nesne kaçırdı (duyarlılık 0,882); kâğıda yakın tondaki nesne neredeyse hiç kenar üretmiyor.
  - En büyük hata kaynağı: çizgiye taşan nesne. Testteki 7 hatalı görüntünün 6'sı o düzenlerden.
  - Dikkat edilecek nokta: fark yöntemi iyi çıktı çünkü boş şablon aynı ışıkta üretildi; ışık sonradan değişirse bozuluyor. Ayrıca veri sentetik olduğu için sonuçlar gerçeğe göre iyimser.

- Kaydı kontrol eden öğrenciler: Muhammed Bera Öztürk (231450001)
