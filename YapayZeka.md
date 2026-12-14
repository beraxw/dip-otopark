# Yapay zekâ kullanım kaydı

Bu dosyadaki oturum kayıtları yapay zekâ yardımıyla hazırlanır. Her kayıt, yalnızca belirtilen oturumun erişilebilir bağlamını kapsar. Öğrenciler kayıtları kontrol etmekten, kaynakları doğrulamaktan ve teslim edilen çalışmanın tamamını açıklayabilmekten sorumludur.

## Oturum 1 — 14 Aralık 2026

### Oturum bilgileri

- Katılan öğrenci veya öğrenciler: Bera (diğer ekip üyeleri: öğrenci tarafından doldurulacak)
- Kullanılan araç ve biliniyorsa model: Claude Code, Claude Fable 5.2
- Çalışmanın amacı: Proje yönergesini okuyup konu seçmek ve konu 08 (masaüstü otopark doluluk tespiti) için repo iskeletini, şablonu, çekim planını ve ilk işlem zincirini kurmak.
- İlgili uygulama commit'i veya pull request: [öğrenci sonradan ekleyecek]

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

- Hangi kodu ve sonucu kendimiz kontrol ettik?

- Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?

- Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?

- Bu oturumda ne öğrendik?

- Kaydı kontrol eden öğrenciler:
