# CSE4081 · Grup 3 | 18 Aralık 2026 ara sunumu

**Yargıtay’ın kanun atıf ağına ne kadar güvenebiliriz?**

18 Aralık'ta eldeki dosyalarla hesaplanan ön sonuçlar. Toplam konuşma hedefi 9 dakika 40 saniye. Kalan 20 saniye konuşmacı geçişleri için. Süreler prova hedefidir. İtalik yönergeler sesli okunmayacak.

| Prova saati | Konuşmacı | Slayt | Süre |
|---|---|---|---|
| 0:00–1:20 | Safa | 1–3 | 1 dk 20 sn |
| 1:20–3:10 | Çağlar | 4–5 | 1 dk 50 sn |
| 3:10–4:55 | Kutluay | 6–7 | 1 dk 45 sn |
| 4:55–6:15 | Erol | 8 | 1 dk 20 sn |
| 6:15–8:25 | Kerem | 9–11 | 2 dk 10 sn |
| 8:25–9:05 | Erol | 12–13 | 40 sn |
| 9:05–9:40 | Safa | 14–15 | 35 sn |


## Safa · Açılış

### 1. Araştırma sorumuz · 10 sn

![Slayt 1](18_aralik_slaytlar/slayt-01.png)

Merhaba, biz Grup 3’üz. Yargıtay kararlarıyla kanun maddeleri arasındaki bağlantılara ne kadar güvenebiliriz?

#### Olası sorular

**Ağa güvenebilir miyiz?**

Bağlantıların çoğu doğru ama sistem yaklaşık altı atıftan birini kaçırıyor. Kapsam daireler arasında değişiyor.

### 2. Grup 3’ün görevi · 25 sn

![Slayt 2](18_aralik_slaytlar/slayt-02.png)

Öğrencilerin incelemelerini karşılaştırarak hataları buluyoruz. Daire ve yıl bazında atıf kapsamını ölçüyoruz. Hataların ilk 50 madde ve kanun sıralamasını nasıl etkilediğini test ediyoruz. Veri sorunlarını hocamıza bildiriyoruz. Şimdi bir örneğe bakalım.

#### Olası sorular

**Grup 3’ün ortak görev dışında ne yaptığını anlatır mısınız?**

Sınıfın incelemelerini birleştirdik, hataları ölçtük, kapsamı karşılaştırdık ve hataların sıralamaya etkisini test ettik.

**Grup 3’ün kendi incelemeleri sonucu değiştirdi mi?**

Bizim incelemelerimiz eklenince precision %92,87’de kaldı. Recall %84,47’den %83,86’ya indi.

### 3. Bir hata ağı nasıl değiştirir? · 45 sn

![Slayt 3](18_aralik_slaytlar/slayt-03.png)

Ağın bir tarafında Yargıtay kararları, diğer tarafında kanun maddeleri var. Bir karar bir maddeye atıf yaptığında aralarında bir bağlantı oluşuyor. Veri setimizde yaklaşık 99 bin karar ve 203 bin bağlantı var.

*Önce üstteki, sonra alttaki kanun numarasını göster.*

Bu hukuk kararında sistem 364. maddeyi bulmuş ama onu 5311 sayılı kanuna bağlamış. İki değerlendirici de asıl atfın 2004 sayılı İcra ve İflas Kanunu’nun 364. maddesine yapıldığını belirlemiş. Madde numarası aynı kalsa bile bağlantı yanlış yere gidiyor. Bu da hangi maddelerin birlikte öne çıktığını değiştirebiliyor.

Bu bağlantıları nasıl kontrol ettiğimizi Çağlar anlatacak.

#### Olası sorular

**Kanun numarası neden önemli?**

Farklı kanunlarda aynı madde numarası olabilir. 5311 ve 2004 sayılı kanunların 364. maddeleri ağda farklı düğümlere karşılık gelir.

**Her kanun atfı madde bağlantısı oluşturur mu?**

Hayır. Kararda yalnızca kanun adı geçebilir. Madde bağlantısı için hem kanun hem madde numarası gerekir.

## Çağlar · İncelemeler ve uyum

### 4. İncelemeler ne aşamada? · 45 sn

![Slayt 4](18_aralik_slaytlar/slayt-04.png)

23 öğrencinin tamamı incelemelerini gönderdi. Dosyaları karar dağılımıyla karşılaştırdık.

*Daireyi ve 300 sayısını göster.*

300 kararın her birini iki kişi inceledi. Böylece toplam 600 incelememiz oldu. Sistemin bulduğu her atıf için iki etiketimiz var.

Artık 884 atfın tamamında iki etiketi karşılaştırabiliyoruz. Peki iki kişi ne sıklıkla aynı kararı verdi?

#### Olası sorular

**Herkes teslim etti mi?**

Evet. 23 öğrenci teslim etti. 300 karara ait 600 incelemeyi eşleştirdik ve 884 atfın iki etiketini kontrol ettik.

**Neden kappa hesabına 270 karar girdi?**

30 kararda sistem atıf çıkarmadığı için karşılaştırılacak etiket yoktu. Bu kararları eksik atıf açısından inceledik.

### 5. İki kişi aynı atfı nasıl değerlendirdi? · 65 sn

![Slayt 5](18_aralik_slaytlar/slayt-05.png)

Sistem 30 kararda hiç atıf bulamadı. Kalan 270 karardaki 884 atfı dört etiketle değerlendirdik. Bunlar “doğru”, “yanlış kanun”, “yanlış madde” ve “kanun atfı değil”.

*Sağdaki yüzde 97 ile yüzde 89’u ve soldaki ilk satırı göster.*

860 atıfta aynı etiketi verdik. Uyum yüzde 97. “Doğru” etiketi sık kullanıldığı için şans eseri bile yüzde 89 uyum bekliyoruz. Cohen’in kappa katsayısı bu payı hesaba katıyor. Sonuç 0,76.

Eksik bildirilen 69 kararda ortalama Jaccard benzerliği 0,67 çıktı. Rastgele eşleştirmede bu değer 0,003. Şimdi Kutluay sistemin başarısını anlatacak.

#### Olası sorular

**Uyum %97 iken kappa neden 0,76?**

İki kişi de sıkça “doğru” dediği için şansla beklenen uyum %89. Kappa bu payı hesaba katıyor. %95 güven aralığı 0,63–0,87.

**Kappa neden 0,79’dan düştü?**

Son 149 çiftte 6 yeni görüş ayrılığı çıktı. Ham uyum biraz düştü, beklenen uyum yükseldi. Grup 3 hariç 540 çiftte kappa 0,74’tü.

## Kutluay · Sistemin doğruluğu ve hatalar

### 6. Precision ve recall · 65 sn

![Slayt 6](18_aralik_slaytlar/slayt-06.png)

İki ayrı soru sorduk. Sistem bir atıf bulduğunda ne sıklıkla haklı? Buna precision diyoruz. Metindeki gerçek atıfların ne kadarını yakalıyor? Buna da recall diyoruz.

*Önce tablonun en alt satırını, sonra ceza ve hukuk satırlarını göster.*

Katı puanlamada 884 atfın 821’ini doğru kabul ettik. Böylece precision yüzde 93 çıktı. Kaçırılanları da hesaba katınca recall tahminimiz yüzde 84 oldu. Ceza kararlarında precision yüzde 95, hukukta ise yüzde 89.

Katı yöntemde iki kişi anlaşamadığında sistemin aleyhindeki etiketi kullandık. Yanlış kanuna veya maddeye giden bağlantının doğru karşılığını da kaçırılmış saydık. Esnek yöntemde sistem lehine karar verip yalnız ayrıca bildirilen eksikleri sayınca oranlar yüzde 95 ve yüzde 88 oldu.

Parantezler yüzde 95 güven aralıklarını gösteriyor. Görüş ayrılıkları çözülünce sonuçlar değişebilir.

#### Olası sorular

**Recall nasıl hesaplandı?**

119 olası eksiğe yanlış kanun veya madde nedeniyle kaybolan 39 doğru bağlantıyı ekledik. Recall 821 / 979, yaklaşık %84.

**İki puanlama kuralını neden karşılaştırdınız?**

Katı kural uyuşmazlıklarda sistem aleyhine karar veriyor. Esnek kural sistem lehine karar verip sadece bildirilen eksikleri sayıyor. Oranlar %95 ve %88 oluyor.

### 7. Sistemin yaptığı hatalar · 40 sn

![Slayt 7](18_aralik_slaytlar/slayt-07.png)

*Önce çubukları, sonra 119’u göster.*

Katı puanlamada 63 hata saydık. Sistem 31 kez yanlış kanunu, 8 kez yanlış maddeyi seçti. 24 ifade ise kanun atfı değildi.

Ayrıca 119 olası eksik atıf bildirildi. İki kişi 85’ini birlikte tespit etti. Kalan 34’ünü yalnızca bir kişi bildirdi.

Şimdi Erol dairelerdeki kapsamı anlatacak.

#### Olası sorular

**119 eksiğin tamamı kesin mi?**

85’ini iki kişi de bildirdi. Kalan 34’ünü yalnızca bir kişi bildirdi. İki kişi de aynı atfı gözden kaçırmış olabilir.

**Eksik atıf listelerini nasıl karşılaştırdınız?**

Jaccard, ortak öğe sayısını tüm farklı öğelerin sayısına böler. Eksik bildirilen 69 kararda ortalama 0,67, rastgele eşleştirmede 0,003 çıktı.

## Erol · Daireler ve veri kalitesi

### 8. Daire ve yıllara göre kapsam · 80 sn

![Slayt 8](18_aralik_slaytlar/slayt-08.png)

Burada 2006 ile 2025 arasında, genel kurullar hariç 46 daireyi inceliyoruz. Solda ceza, sağda hukuk daireleri var. Her satır bir daireyi, her sütun bir yılı gösteriyor. Renk koyulaştıkça en az bir kanun atfı bulunan kararların oranı artıyor. Gri hücrelerde o daire ve yıl için veri yok.

*İki haritanın üstündeki oranları göster.*

Ceza kararlarının yüzde 67,8’inde, hukuk kararlarının yüzde 43,8’inde en az bir kanun atfı bulduk. Düşük bir oran tek başına sistemin hata yaptığını göstermiyor. Kararların içeriği de farklı olabilir.

Her dalda atıf oranının bütün dairelerde aynı olduğu varsayımını ki-kare testiyle sınadık. İki dalda da p değeri 0,001’in altında. Daireler arasındaki fark hukukta daha belirgin.

*Sol haritanın en sağındaki 2025 sütununu göster.*

En dikkat çekici bulgu burada. Ceza kararlarında atıf oranı 2024’te yüzde 62 iken 2025’te yüzde 1,8’e iniyor. Elle incelediğimiz örneklemde 2025 kararı yok. Bu yüzden düşüşün sebebini henüz doğrulayamıyoruz.

Bu düşüşü, şüpheli kanun numaralarını ve tarih çelişkilerini veri raporunda önceliklendirdik. Şimdi Kerem, analiz tercihlerinin sıralamaları nasıl değiştirdiğini gösterecek.

#### Olası sorular

**%43,8 kapsam düşük recall anlamına mı gelir?**

Kapsam en az bir atıf bulunan kararların oranıdır. Recall gerçek atıfların ne kadarının bulunduğunu ölçer. Hukukta recall yaklaşık %82.

**Daireleri nasıl karşılaştırdınız?**

Her dalda ki-kare testi yaptık. İki p değeri de 0,001’in altında. Cramér’s V cezada 0,37, hukukta 0,63.

## Kerem · Sıralamalar ve duyarlılık

### 9. Önemli maddeler ve kanunlar · 45 sn

![Slayt 9](18_aralik_slaytlar/slayt-09.png)

*Önce soldaki madde grafiğini göster.*

Maddeleri üç ölçüyle sıraladık. Derece, bir maddenin kaç farklı maddeyle birlikte anıldığını gösteriyor. Güç, bu birlikteliklerin toplam sayısını ölçüyor. PageRank ise bağlantılı maddelerin ağdaki önemini de dikkate alıyor.

Güç ve PageRank ile oluşturduğumuz ilk 50 listesinde cezada 45, hukukta 29 madde ortak. Rastgele iki liste seçseydik yaklaşık 5 ve 7 ortak madde beklerdik.

*Sağdaki kanun grafiğine geç.*

Bir de madde puanlarını kanun bazında topladık ve kanunları doğrudan ağda sıraladık. PageRank’e göre iki yöntemin ilk 10 listesinde cezada 9, hukukta 7 kanun ortak çıktı.

#### Olası sorular

**Neden 50 yerine 10 kanun gösterdiniz?**

İlk 50 listelerini 07_top50.csv dosyasına kaydettik. Karşılaştırma kolay okunsun diye grafikte ilk 10 kanunu gösterdik.

**Neden üç ölçü kullandınız?**

Degree komşuları, strength bağlantıların tekrarını sayar. PageRank komşuların önemini de dikkate alır.

### 10. Kalıp atıfların etkisi · 35 sn

![Slayt 10](18_aralik_slaytlar/slayt-10.png)

Ana analizde bir maddeyi ağa almak için en az 10 kararda geçmesini şart koştuk. Bu eşiği 5 ve 20 olarak ayrı ayrı denediğimizde ilk 50 listesinde cezada 47, hukukta 39 madde ortak kaldı.

*Sağdaki 11 değerini göster.*

Asıl fark, standart ifadelerde sık sık tekrarlanan 55 maddeyi dahil ettiğimizde ortaya çıktı. Cezada ilk 50’de yalnızca 11 madde aynı kaldı. Hukukta bu sayı 36. Yani özellikle cezada kalıp atıfları nasıl ele aldığımız, hangi maddelerin öne çıktığını ciddi biçimde etkiliyor.

#### Olası sorular

**Neden 5 ve 20 karar eşiklerini denediniz?**

Ana eşik 10 karardı. Sıralamanın eşiğe duyarlılığını görmek için 5 ve 20’yi denedik. Ceza listelerinde 47 madde ortaktı.

**55 maddeyi neden çıkardınız?**

Kalıp ifadelerde sık geçiyorlar. Onları tutunca ceza PageRank listesindeki 50 maddenin 39’u değişti.

### 11. Hata simülasyonu · 50 sn

![Slayt 11](18_aralik_slaytlar/slayt-11.png)

Bu kez atıfların bir kısmını rastgele başka maddelere yönlendirdik ve ilk 50 listesini yeniden hesapladık. Her hata oranı için 100 deneme yaptık.

İki listenin benzerliğini Jaccard ile ölçtük. Ortak maddelerin sayısını iki listedeki toplam benzersiz madde sayısına bölüyoruz. Sonuç 1 ise listelerde aynı maddeler var.

*İki grafikteki yüzde 10 noktasını göster.*

Yüzde 10 burada bir deneme senaryosu. Bu senaryoda benzerlik cezada 0,94, hukukta 0,79 çıktı. Hukuk sıralaması rastgele hatalara daha duyarlıydı.

Kesikli çizgiler, kararların ve maddelerin bağlantı sayılarını koruyup bağlantıları karıştırdığımız modelin ortalaması. İki sonuç da bu çizgilerin üzerinde. Gerçek hatalar belirli kanunlarda yoğunlaşırsa etki değişebilir. Şimdi Erol bu testleri nasıl tekrarlayabileceğimizi anlatacak.

#### Olası sorular

**Null modelde neyi korudunuz?**

Bağlantıları karıştırdık. Karar başına madde ve madde başına karar sayısını koruduk. Ortalama Jaccard cezada 0,59, hukukta 0,53 oldu.

**%10 nereden geldi?**

Simülasyon için seçtik. Gerçek hatalar bazı kanunlarda yoğunlaşabilir ve etkileri farklı olabilir.

## Erol · Yöntem ve dönem sonuçları

### 12. Sonuçları yeniden üretme · 20 sn

![Slayt 12](18_aralik_slaytlar/slayt-12.png)

Sekiz Python notebook’unu sırayla çalıştırdık. Önce incelemeleri kontrol ettik, ardından kapsamı karşılaştırdık ve sıralamaları test ettik. Testleri tekrarlayabilmek için rastgele sayı üretecinin başlangıç değerini sabit tuttuk.

#### Olası sorular

**Analizi nasıl tekrarlarız?**

Aynı incelemelerle bipartite_article_level.csv ve karar_year_clean kullanılır. 01–08 notebook’ları 2026 başlangıç değeriyle sırayla çalıştırılır.

**Güven aralıklarını nasıl hesapladınız?**

Kararları 1.000 kez yeniden örnekledik. Aynı karardaki hatalar ilişkili olabileceği için atıfları birlikte tuttuk.

### 13. Sonuçlar zamanla değişti mi? · 20 sn

![Slayt 13](18_aralik_slaytlar/slayt-13.png)

*Sağdaki son sütunu göster.*

Ceza kararlarında recall yüzde 84 ile 86 arasında kaldı. Hukuk kararlarında son dönemde yüzde 78’e düştü. Bunun kalıcı bir eğilim olduğunu söylemek için daha fazla veriye ihtiyacımız var. Sıradaki adımları Safa anlatacak.

#### Olası sorular

**Hukukta sistem kötüleşti mi?**

Son dönemde 50 hukuk kararı vardı. Recall %78, %95 güven aralığı %70–85. Bu tek başına bir eğilimi kanıtlamıyor.

**2025’te kapsam neden düştü?**

Henüz bilmiyoruz. İnceleme örnekleminde 2025 kararı yok. Metinler ve atıf çıkarma süreci kontrol edilmeli.

## Safa · Sonraki adımlar ve kapanış

### 14. 29 Aralık’a kadar ne yapacağız? · 30 sn

![Slayt 14](18_aralik_slaytlar/slayt-14.png)

Bağlantıların çoğu doğruydu ama sistem yaklaşık her altı atıftan birini kaçırdı.

Tüm incelemeler tamamlandı. 29 Aralık’a kadar üçüncü bir kişi 58 görüş ayrılığını inceleyecek. Ardından sonuçları güncelleyip veri sorunlarını hocamıza bildireceğiz.

#### Olası sorular

**58 görüş ayrılığı nereden geliyor?**

24 atıfta etiketler farklı. 34 olası eksiği tek kişi bildirdi. Üçüncü kişi metni inceleyecek. Kappa ilk iki etiketten hesaplanıyor.

**İkisi de yanlış kanun deyip farklı numaralar önerirse ne olur?**

Hata türünde anlaştıkları için kappa bunu uyum sayar. Doğru kanunu karar metninden ayrıca kontrol etmek gerekir.

### 15. Teşekkür · 5 sn

![Slayt 15](18_aralik_slaytlar/slayt-15.png)

Dinlediğiniz için teşekkür ederiz. Sorunuz var mı?

#### Olası sorular

**Hocaya ne bildireceksiniz?**

19 olası veri sorunu listeledik. Önceliklerimiz 2025 kapsamı, şüpheli kanun numaraları ve çelişen tarihler.

**Kappa ve Jaccard aynı şeyi mi ölçüyor?**

Kappa şans payını hesaba katarak etiket uyumunu ölçer. Jaccard iki kümenin ne kadar örtüştüğünü gösterir.
