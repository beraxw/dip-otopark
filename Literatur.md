# Literatür taraması

Konu: kamera görüntüsünden park yeri doluluğunun klasik görüntü işleme ile belirlenmesi.
Beş kaynak incelendi; üçü hakemli dergi makalesi, biri üniversite dersi proje raporu, biri patenttir.

## İncelenen kaynaklar

| # | Kaynak | Problem ve yöntemler | Veri, sonuçlar, sınırlılıklar | Projemizde nasıl yararlanırız |
|---|---|---|---|---|
| 1 | R. Yusnita, F. Norbaya, N. Basharuddin (2012). *Intelligent Parking Space Detection System Based on Image Processing.* International Journal of Innovation, Management and Technology, 3(3), 232–235. http://www.ijimt.org/papers/228-G0038.pdf | Boş park yeri sayısını bulmak. Her park yerine önceden kahverengi bir daire çizilir; daire görünüyorsa yer boştur. Gri seviyeye çevirme, sabit eşikle ikilileştirme (T = 0,9), morfolojik açma-kapama ile gürültü giderme, genişletme-aşındırma ile sınır izleme, 4π·alan/çevre² yuvarlaklık ölçüsü (eşik 0,9). MATLAB. | Sabit kamerayla çekilmiş sekiz park yerli tek sahne; boştan doluya bir dizi görüntü. Sayısal doğruluk verilmemiş, yalnızca örnek çıktılar var. Kamera sabit varsayılıyor ve kurulumda çizgilerin açık görünmesi isteniyor. Farklı ışık ya da gölge denemesi yok; tek sabit eşik kullanılmış. | Bizim şablondaki yön işareti ve çerçeve de "zemine çizilmiş bilinen işaret" fikrine dayanıyor. Yuvarlaklık gibi basit şekil ölçülerinin karar için yeterli olabildiğini gösteriyor. Tek sabit eşiğin sınanmamış olması, bizim eşikleri birkaç değerle ve üç ışık koşulunda karşılaştırmamızın gerekçesi. |
| 2 | H. Al-Kharusi, I. Al-Bahadly (2014). *Intelligent Parking Management System Based on Image Processing.* World Journal of Engineering and Technology, 2(2), 55–67. DOI: 10.4236/wjet.2014.22006 | Sürücüyü boş yere yönlendirmek. Boş otoparktan şablon görüntü alınır, her yer yeşil daireyle işaretlenir. HSV dönüşümü, gri seviye, 0,4 eşikle ikilileştirme, disk yapı elemanıyla aşındırma, Hough dönüşümüyle daire konumu, üç maskenin (yeşil nokta, açık nesne, koyu nesne) birleşimi, morfolojik açma. Karar: daire merkezindeki piksel değeri; ikinci yöntem olarak bağlı bileşenin boyutunun sınırlarla karşılaştırılması. MATLAB. | Bir Google Earth görüntüsü ve bir gerçek otopark fotoğrafı; test görüntüsü sayısı belirtilmemiş. Doğruluk oranı verilmemiş; yağmurlu, bulutlu ve güneşli örnek çıktılar gösterilmiş. Yazarların belirttiği sınırlılık hava koşulları. | Açık ve koyu nesneler için ayrı maske kullanılması, kâğıtla aynı tonda nesnelerde tek eşiğin yetmeyeceğini gösteriyor; bizim kenar yönteminin zayıf kaldığı durum bu. Bileşen boyutuna sınır koyma fikri, şeride konan küçük yanıltıcı nesneleri elemek için kullanılabilir. |
| 3 | P. R. L. de Almeida, L. S. Oliveira, A. S. Britto Jr., E. J. Silva Jr., A. L. Koerich (2015). *PKLot – A robust dataset for parking lot classification.* Expert Systems with Applications, 42(11), 4937–4949. DOI: 10.1016/j.eswa.2015.02.009 | Açık otoparklarda doluluk sınıflandırması için ortak veri seti eksikliği. İki doku tanımlayıcısı (LBP ve LPQ) destek vektör makinesiyle değerlendirilmiş. Girişte, sabit kamerada en çok kullanılan yaklaşımın arka plan çıkarma olduğu, ancak dış ortamda arka plan durağan kalmadığı için hızla sınırına ulaştığı belirtiliyor. | İki otopark, üç kamera görünümü, 695.899 park yeri görüntüsü; güneşli, kapalı ve yağmurlu günler. Aynı görünümde eğitim ve testte %99'un üzerinde doğruluk; eğitimde görülmeyen otoparkta en iyi sonuç yaklaşık %89. Gece görüntüsü yok. Yöntem öğrenilen sınıflandırıcıya dayanıyor. | SVM ders kapsamı dışında olduğu için yöntemi kullanmıyoruz. Aldığımız dersler: (a) geliştirme ve test koşulları aynıyken sonuç iyimser çıkar, bu yüzden testi ayrı oturumda ve yeni düzenlerle yapıyoruz; (b) arka plan farkının ışık değişiminde bozulması beklenen bir sonuçtur ve bunu kendi verimizde ölçüyoruz. |
| 4 | N. True (2007). *Vacant Parking Space Detection in Static Images.* University of California San Diego, CSE 190 dersi proje raporu. https://cseweb.ucsd.edu/classes/wi07/cse190-a/reports/ntrue.pdf | Üstten çekilmiş durağan görüntüde boş yer tespiti. Park yeri bölgeleri elle işaretlenir. Birinci yol: L\*a\*b\* uzayına geçip parlaklık kanalını atarak a\*b\* renk histogramı, ardından k-NN ya da SVM. İkinci yol: Harris köşe tespiti ve araç özellik sözlüğü. | Eğitim: 29 görüntü, 758 elle etiketli park yeri bölgesi; test tabloları 127 dolu ve 63 boş bölge üzerinde. Histogram + SVM (RBF) %94,0; k-NN (ki-kare) %89,0; özellik tespiti tüm görüntülerde %49,0. Bildirilen hatalar: koyu aracın asfaltla karışması, gölgeli bölge, park yeri kenarındaki bardağın araç sayılması, komşu aracın örtmesi. Hakemli yayın değil. | Sınıflandırıcıları kullanmıyoruz. Parlaklık kanalını atıp renk bilgisine bakma fikri, gölgeye dayanıklı üçüncü bir ölçü olarak denenebilir. Kenardaki nesnelerin yanılttığı gözlemi, ölçüm bölgesini çizgiden içeri almamızı ve veri setine yanıltıcı nesne eklememizi destekliyor. |
| 5 | G. Zhang, Y. Feng, B. B. Wang (2014). *Parked vehicle detection based on edge detection.* ABD patenti US 8,923,565 B1. https://patents.google.com/patent/US8923565B1/en | Kamerayla park tespiti. Her park yerinin ilgi bölgesinde kenar tespiti yapılır; park yerinin açıkta kalan kenarına paralel kenarların sayısı ya da toplam uzunluğu önceden belirlenen alt sınırı aşarsa yer dolu sayılır. Arka plan çıkarmaya alternatif olarak sunuluyor. | Deney verisi ya da ölçüm yok. Metin, arka plan çıkarmanın bakış açısına, gölgeye, ışık değişimine ve zemin durumuna duyarlı olduğunu; kenar yaklaşımının bunlara duyarsız olduğunu öne sürüyor. Bu bir patent iddiasıdır, bağımsız olarak sınanmamıştır. | "Kenar miktarı eşiği aşarsa dolu" kuralı bizim kenar yoğunluğu yöntemimizin doğrudan karşılığı. Patentin kanıtsız bıraktığı iddiayı (kenar yöntemi gölgeye fark yönteminden daha dayanıklıdır) K2 gölge koşulunda iki yöntemi aynı fotoğraflarda karşılaştırarak sınıyoruz. |

## Künyesi doğrulanan, metni okunamayan kaynaklar

Aşağıdaki çalışmalar konuyla doğrudan ilgili görünüyor; künyeleri Crossref kaydıyla doğrulandı ancak
metinlerine erişilemedi. Okunmadan yukarıdaki tabloya alınmayacaklar.

- S. Banerjee, P. Choudekar, M. K. Muju (2011). *Real time car parking system using image processing.* 3rd International Conference on Electronics Computer Technology, 99–103. DOI: 10.1109/ICECTECH.2011.5941663
- J. Canny (1986). *A Computational Approach to Edge Detection.* IEEE Transactions on Pattern Analysis and Machine Intelligence, 8(6), 679–698. DOI: 10.1109/TPAMI.1986.4767851
- C.-C. Huang, S.-J. Wang (2010). *A Hierarchical Bayesian Generation Framework for Vacant Parking Space Detection.* IEEE Transactions on Circuits and Systems for Video Technology, 20(12), 1770–1785. DOI: 10.1109/TCSVT.2010.2087510
- D. B. L. Bong, K. C. Ting, K. C. Lai (2008). *Integrated Approach in the Design of Car Park Occupancy Information System (COINS).* IAENG International Journal of Computer Science, 35(1). Künye yalnızca arama sonucundan alındı, doğrulanmadı.

## Değerlendirme

İncelenen çalışmalar iki gruba ayrılıyor. Kaynak 1 ve 2 tamamen klasik yöntemlerle çalışıyor: zemine
çizilen bir işaretin görünüp görünmediğine eşikleme, morfoloji ve basit şekil ölçüleriyle karar veriyorlar.
İkisi de sayısal doğruluk vermiyor ve ışık değişimini sistemli biçimde sınamıyor; bu, klasik yaklaşımların
literatürde çoğu zaman tek sahnede gösterilip bırakıldığını düşündürüyor. Kaynak 3 ve 4 ise öğrenilen
sınıflandırıcılara dayanıyor ve sayısal sonuç veriyor; yöntemleri ders kapsamı dışında, ancak iki önemli
gözlem sunuyorlar: aynı koşulda geliştirip test etmek sonucu olduğundan iyi gösteriyor (kaynak 3'te %99'dan
%89'a düşüş) ve gölge ile park yeri kenarındaki yabancı nesneler tipik hata kaynakları (kaynak 4).
Kaynak 5, arka plan farkı yerine ilgi bölgesindeki kenar miktarına bakmayı öneriyor ve bunun gölgeye
dayanıklı olduğunu öne sürüyor, ama ölçüm vermiyor.

Bu yüzden projede iki yöntemi yan yana deniyoruz: boş şablonla fark (kaynak 3'ün sınırlı bulduğu, kaynak
5'in eleştirdiği yaklaşım) ve kenar yoğunluğu (kaynak 5'in önerdiği yaklaşım). İkisini aynı fotoğraflarda,
özellikle yandan ışıklı gölge koşulunda karşılaştırarak patentteki iddianın bizim masaüstü düzeneğimizde
geçerli olup olmadığını ölçeceğiz. Kaynak 1 ve 2'deki eksikliği tekrarlamamak için eşikleri birkaç değerle
tarıyor, sonucu park yeri başına F1 ile raporluyor ve testi geliştirmede kullanılmayan düzenlerle ayrı bir
oturumda yapıyoruz. Zaman kalırsa kaynak 4'teki parlaklıktan bağımsız renk fikrini üçüncü bir ölçü olarak
ekleyeceğiz.
