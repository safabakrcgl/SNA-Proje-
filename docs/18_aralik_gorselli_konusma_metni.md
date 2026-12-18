# CSE4081 · Grup 3 | 18 Aralık 2026 ara sunumu

**Yargıtay’ın kanun atıf ağına ne kadar güvenebiliriz?**

17 Aralık'ta eldeki dosyalarla hesaplanan ön sonuçlar. Toplam konuşma hedefi 9 dakika 40 saniye. Kalan 20 saniye konuşmacı geçişleri için. Süreler prova hedefidir. İtalik yönergeler sesli okunmayacak.

| Prova saati | Konuşmacı | Slayt | Süre |
|---|---|---|---|
| 0:00–1:45 | Safa | 1–3 | 1 dk 45 sn |
| 1:45–2:50 | Çağlar | 4 | 1 dk 5 sn |
| 2:50–4:35 | Kutluay | 5–6 | 1 dk 45 sn |
| 4:35–5:55 | Erol | 7 | 1 dk 20 sn |
| 5:55–8:20 | Kerem | 8–10 | 2 dk 25 sn |
| 8:20–9:40 | Safa | 11–14 | 1 dk 20 sn |

## Safa · Açılış

### 1. Araştırma sorusu · 15 sn

![Slayt 1 - Araştırma sorusu](18_aralik_slaytlar/slayt-01.png)

Merhaba hocam, merhaba arkadaşlar. Biz Grup 3’üz. Bugün şu soruya cevap arıyoruz. Yargıtay kararlarından otomatik olarak çıkarılan kanun atıflarına ne kadar güvenebiliriz? Önce tek bir örnekle başlayalım.

### 2. Bir hata ağı nasıl değiştirir? · 45 sn

![Slayt 2 - Bir hata ağı nasıl değiştirir?](18_aralik_slaytlar/slayt-02.png)

Ağın bir tarafında Yargıtay kararları, diğer tarafında kanun maddeleri var. Bir karar bir maddeye atıf yaptığında aralarında bir bağlantı oluşuyor. Veri setimizde yaklaşık 99 bin karar ve 203 bin bağlantı var.

*Önce üstteki, sonra alttaki kanun numarasını göster.*

Bu hukuk kararında sistem 364. maddeyi bulmuş ama onu 5311 sayılı kanuna bağlamış. İki değerlendirici de asıl atfın 2004 sayılı İcra ve İflas Kanunu’nun 364. maddesine yapıldığını belirlemiş. Madde numarası aynı kalsa bile bağlantı yanlış yere gidiyor. Bu da hangi maddelerin birlikte öne çıktığını değiştirebiliyor.

### 3. İncelemeler ne aşamada? · 45 sn

![Slayt 3 - İncelemeler ne aşamada?](18_aralik_slaytlar/slayt-03.png)

Böyle hataları ölçmek için 300 kararın her birine iki öğrenci atandı. Bizim grupta beşimiz de incelememizi tamamladık. 17 Aralık itibarıyla sınıftaki 23 öğrencinin 13’ünden dosya aldık.

*Ortadaki yüzde 76’yı göster.*

Bu oran, en az bir kişinin incelediği kararların payı. 108 kararı iki kişi inceledi. Her birinde bir değerlendirici bizim gruptan. 120 karara tek kişi baktı. 72 karar için henüz değerlendirme gelmedi. Böylece sistemin örneklemde bulduğu 884 atfın 647’sini kontrol edebildik.

Peki aynı atfa iki kişi baktığında ne kadar anlaştılar? Bunu Çağlar anlatacak.

## Çağlar · Değerlendiriciler arası uyum

### 4. İki kişi aynı atfı nasıl değerlendirdi? · 65 sn

![Slayt 4 - İki kişi aynı atfı nasıl değerlendirdi?](18_aralik_slaytlar/slayt-04.png)

İki kişinin incelediği 108 kararın 11’inde sistem atıf bulamamış. Kalan 97 karardaki 313 atfı dört etiketle değerlendirdik. Bunlar “doğru”, “yanlış kanun”, “yanlış madde” ve “kanun atfı değil”.

*Sağdaki yüzde 97 ve yüzde 87’yi göster.*

304 atıfta aynı etiketi verdik. Uyum yüzde 97. “Doğru” etiketi çok sık kullanıldığı için şans eseri bile yüzde 87 uyum bekliyoruz. Cohen’in kappa katsayısı bu şans payını hesaba katıyor. Sonuç 0,79. Ceza grubunda güven aralığı geniş, dolayısıyla iki dal arasındaki farkı temkinli yorumluyoruz.

Eksik atıf bildirilen 26 çift incelemeli kararda, iki kişinin listeleri arasındaki ortalama Jaccard benzerliği 0,49 çıktı. Rastgele eşleştirmede bu değer 0,004. Anlaşmazlıkları üçüncü bir kişi inceleyecek.

Şimdi Kutluay sistemin ne kadar başarılı olduğunu anlatacak.

## Kutluay · Sistemin doğruluğu ve hatalar

### 5. Precision ve recall · 65 sn

![Slayt 5 - Precision ve recall](18_aralik_slaytlar/slayt-05.png)

İki ayrı soru sorduk. Sistem bir atıf bulduğunda ne sıklıkla haklı? Buna precision diyoruz. Metindeki gerçek atıfların ne kadarını yakalıyor? Buna da recall diyoruz.

*Önce tablonun en alt satırını, sonra ceza ve hukuk satırlarını göster.*

Katı puanlamada 647 atfın 604’ünü doğru kabul ettik. Böylece precision yüzde 93 çıktı. Kaçırılanları da hesaba katınca recall tahminimiz yüzde 85 oldu. Ceza kararlarında precision yüzde 96, hukukta ise yüzde 89.

Katı yöntemde iki kişi anlaşamadığında sistemin aleyhindeki etiketi kullandık. Yanlış kanuna veya maddeye giden bağlantının doğru karşılığını da kaçırılmış saydık. Esnek yöntemde sistem lehine karar verip yalnız ayrıca bildirilen eksikleri sayınca oranlar yüzde 95 ve yüzde 88 oldu.

Parantezler yüzde 95 güven aralıklarını gösteriyor. 334 atfı şimdilik tek kişi incelediği için bu sonuçlar değişebilir.

### 6. Sistemin yaptığı hatalar · 40 sn

![Slayt 6 - Sistemin yaptığı hatalar](18_aralik_slaytlar/slayt-06.png)

*Önce soldaki üç çubuğu, sonra sağdaki 80’i göster.*

Sistemin bulduğu atıflarda 43 hata tespit ettik. 20’sinde yanlış kanun, 5’inde yanlış madde seçilmiş. 18 ifade ise aslında kanun atfı değil.

Sağdaki 80 ayrı bir sayı. Bunlar değerlendiricilerin sistemin kaçırdığını düşündüğü atıflar. 24’ünü iki kişi de buldu. 22’sini iki kişiden yalnız biri bildirdi. Kalan 34’ü için ikinci değerlendirmeyi bekliyoruz. Şimdilik 80’ini de hesaba kattık.

Şimdi Erol, örneklemin dışına çıkıp tüm dairelerde atıf oranının nasıl değiştiğini gösterecek.

## Erol · Daireler ve veri kalitesi

### 7. Daire ve yıllara göre kapsam · 80 sn

![Slayt 7 - Daire ve yıllara göre kapsam](18_aralik_slaytlar/slayt-07.png)

Burada 2006 ile 2025 arasında, genel kurullar hariç 46 daireyi inceliyoruz. Solda ceza, sağda hukuk daireleri var. Her satır bir daireyi, her sütun bir yılı gösteriyor. Renk koyulaştıkça en az bir kanun atfı bulunan kararların oranı artıyor. Gri hücrelerde o daire ve yıl için veri yok.

*İki haritanın üstündeki oranları göster.*

Ceza kararlarının yüzde 67,8’inde, hukuk kararlarının yüzde 43,8’inde en az bir kanun atfı bulduk. Düşük bir oran tek başına sistemin hata yaptığını göstermiyor. Kararların içeriği de farklı olabilir.

Her dalda atıf oranının bütün dairelerde aynı olduğu varsayımını ki-kare testiyle sınadık. İki dalda da p değeri 0,001’in altında. Daireler arasındaki fark hukukta daha belirgin.

*Sol haritanın en sağındaki 2025 sütununu göster.*

En dikkat çekici bulgu burada. Ceza kararlarında atıf oranı 2024’te yüzde 62 iken 2025’te yüzde 1,8’e iniyor. Elle incelediğimiz örneklemde 2025 kararı yok. Bu yüzden düşüşün sebebini henüz doğrulayamıyoruz.

Bu düşüşü, şüpheli kanun numaralarını ve tarih çelişkilerini veri raporunda önceliklendirdik. Şimdi Kerem, analiz tercihlerinin sıralamaları nasıl değiştirdiğini gösterecek.

## Kerem · Sıralamalar ve duyarlılık

### 8. Önemli maddeler ve kanunlar · 50 sn

![Slayt 8 - Önemli maddeler ve kanunlar](18_aralik_slaytlar/slayt-08.png)

*Önce soldaki madde grafiğini göster.*

Maddeleri üç ölçüyle sıraladık. Derece, bir maddenin kaç farklı maddeyle birlikte anıldığını gösteriyor. Güç, bu birlikteliklerin toplam sayısını ölçüyor. PageRank ise bağlantılı maddelerin ağdaki önemini de dikkate alıyor.

Güç ve PageRank ile oluşturduğumuz ilk 50 listesinde cezada 45, hukukta 29 madde ortak. Rastgele iki liste seçseydik yaklaşık 5 ve 7 ortak madde beklerdik.

*Sağdaki kanun grafiğine geç.*

Bir de madde puanlarını kanun bazında topladık ve kanunları doğrudan ağda sıraladık. PageRank’e göre iki yöntemin ilk 10 listesinde cezada 9, hukukta 7 kanun ortak çıktı.

### 9. Kalıp atıfların etkisi · 40 sn

![Slayt 9 - Kalıp atıfların etkisi](18_aralik_slaytlar/slayt-09.png)

Ana analizde bir maddeyi ağa almak için en az 10 kararda geçmesini şart koştuk. Bu eşiği 5 ve 20 olarak ayrı ayrı denediğimizde ilk 50 listesinde cezada 47, hukukta 39 madde ortak kaldı.

*Sağdaki 11 değerini göster.*

Asıl fark, standart ifadelerde sık sık tekrarlanan 55 maddeyi dahil ettiğimizde ortaya çıktı. Cezada ilk 50’de yalnızca 11 madde aynı kaldı. Hukukta bu sayı 36. Yani özellikle cezada kalıp atıfları nasıl ele aldığımız, hangi maddelerin öne çıktığını ciddi biçimde etkiliyor.

### 10. Hata simülasyonu · 55 sn

![Slayt 10 - Hata simülasyonu](18_aralik_slaytlar/slayt-10.png)

Bu kez atıfların bir kısmını rastgele başka maddelere yönlendirdik ve ilk 50 listesini yeniden hesapladık. Her hata oranı için 100 deneme yaptık.

İki listenin benzerliğini Jaccard ile ölçtük. Ortak maddelerin sayısını iki listedeki toplam benzersiz madde sayısına bölüyoruz. Sonuç 1 ise listelerde aynı maddeler var.

*İki grafikteki yüzde 10 noktasını göster.*

Yüzde 10 burada bir deneme senaryosu. Bu senaryoda benzerlik cezada 0,94, hukukta 0,79 çıktı. Hukuk sıralaması rastgele hatalara daha duyarlıydı.

Kesikli çizgiler, kararların ve maddelerin bağlantı sayılarını koruyup bağlantıları karıştırdığımız modelin ortalaması. İki sonuç da bu çizgilerin üzerinde. Gerçek hatalar belirli kanunlarda yoğunlaşırsa etki değişebilir. Sözü Safa’ya bırakıyorum.

## Safa · Yöntem ve kapanış

### 11. Sonuçları yeniden üretme · 35 sn

![Slayt 11 - Sonuçları yeniden üretme](18_aralik_slaytlar/slayt-11.png)

Aynı analizi tekrar çalıştırabilmek için sekiz Python notebook’u hazırladık. İlk dördü incelemeleri birleştirip uyumu ve hataları ölçüyor. Beşinci ve altıncı dosyalar kapsamı ve veri sorunlarını inceliyor. Son ikisi ceza ve hukuk ağlarını ayrı ayrı kurup sıralamaları karşılaştırıyor.

Güven aralıkları için kararları 1.000 kez yeniden örnekledik. Rastgele işlemlerin başlangıç değerini 2026 olarak sabitledik. Böylece yeni incelemeler geldiğinde aynı yöntemle sonuçları güncelleyebiliyoruz.

### 12. Ağa ne kadar güvenebiliriz? · 25 sn

![Slayt 12 - Ağa ne kadar güvenebiliriz?](18_aralik_slaytlar/slayt-12.png)

Başta sorduğumuz soruya dönersek, sistemin bulduğu her 100 atfın yaklaşık 93’ü doğru. Metindeki her 100 atfın da yaklaşık 85’ini yakalıyor. Ancak kalıp atıflar cezada ilk 50 maddenin 39’unu değiştirdi. 29 Aralık’a kadar 10 eksik teslimi toplayıp 31 uyuşmazlığı çözmeyi hedefliyoruz. Peki bu oranlar her dönemde aynı mı?

### 13. Dönem karşılaştırması · 15 sn

![Slayt 13 - Dönem karşılaştırması](18_aralik_slaytlar/slayt-13.png)

*Sağdaki recall grafiğini göster.*

Ceza kararlarında üç dönemde de recall yüzde 85 ile 88 arasında. Hukukta son dönem tahmini yüzde 77. Güven aralıkları geniş olduğu için kesin bir düşüşten söz edemiyoruz.

### 14. Teşekkür · 5 sn

![Slayt 14 - Teşekkür](18_aralik_slaytlar/slayt-14.png)

Dinlediğiniz için teşekkür ederiz. Sorularınızı alabiliriz.

---

## Soru gelirse · Ana anlatıma dahil değil

Bunlar hocanın yönergesinden ve ekip notlarından çıkardığımız olası sorular. Hoca ayrıca bir soru listesi vermedi. Önce yıldızlı soruları prova edin. Sayılar 17 Aralık teslimlerine dayanıyor. Dönem ayrıca belirtilmediyse 2006–2025 aralığını kullanıyoruz.

### Safa · Slayt 1–3 ve 11–14

**★ RQ1’e kısa cevabınız ne?**

Sistemin örneklemde bulduğu atıfların yaklaşık %93’ü doğru. Gerçek atıfların tahminen %85’ini yakalıyor. Dairelerin kapsamı ve kalıp atıfların etkisi değiştiği için bu oranları her daireye genelleyemiyoruz.

**%76 tamamlandı diyorsunuz. Kaç kararın iki incelemesi de bitti?**

228 kararı en az bir kişi kontrol etti. Bunların 108’inde iki görüş, 120’sinde tek görüş var. Çift incelemesi tamamlananların oranı 108/300 = %36. Kalan 72 karar için henüz dosya gelmedi.

**Eksik teslimler sonucu nasıl etkiler?**

Henüz yönünü bilmiyoruz. Örneğin zor kararlar geç teslim edilirse bugünkü oranlar fazla yüksek çıkabilir. 647 atfın 334’ünde tek görüş var. Dosyalar tamamlanınca hesapları tekrarlayıp ön sonuçlarla karşılaştıracağız.

**Bir başkası sonuçları nasıl yeniden üretebilir?**

Aynı veri ve anotasyonlarla 01’den 08’e kadar notebook’ları sırayla çalıştırabilir. Ana ağ kaynağı `bipartite_article_level.csv`, zaman değişkeni `karar_year_clean`. Rastgele işlemlerde başlangıç değeri 2026. Grafiklerin kaynak tablolarını da saklıyoruz.

**Hukukta son dönemde sistemin başarısı düştü mü?**

Örneklemdeki 2006–2010, 2011–2016 ve 2017–2025 dönemlerini karşılaştırdık. Son dönemde hukuk için 37 karar var. Recall yaklaşık %77, %95 güven aralığı %69–85. Bu sonuç tek başına kalıcı bir düşüş veya reform etkisi göstermiyor.

**29 Aralık’a kadar ne kaldı?**

10 eksik teslimi takip edeceğiz. Açık 31 uyuşmazlığı ve yeni gelecekleri üçüncü değerlendirmeyle ele alacağız. Sonuçları güncellemek, veri sorunlarını hocaya iletmek ve final raporunu tamamlamak da planımızda.

### Çağlar · Slayt 4

**★ Uyum %97 iken kappa neden 0,79?**

“Doğru” etiketi çok sık kullanılıyor. Etiket dağılımlarına göre şansla beklenen uyum yaklaşık %87. Kappa bu şans payını hesaba katıyor. Hesap (0,9712 − 0,8663) / (1 − 0,8663) ≈ 0,79. %95 güven aralığı 0,59–0,92.

**Grup 3 olmasaydı kappa hesaplanabilir miydi?**

Mevcut diğer sekiz teslim arasında ortak karar yok. Kappa bu yüzden yalnızca Grup 3 ile diğer gruplar arasındaki eşleşmeleri temsil ediyor. Tüm sınıf için kesin bir sonuç çıkaramayız.

**108 çift incelemenin neden yalnızca 97’si kappaya girdi?**

11 kararda sistem hiç atıf çıkarmadı. Bu kararlarda karşılaştırılacak sistem etiketi yoktu. Kalan 97 kararda 313 atfı karşılaştırdık. Diğer 11 karardaki olası eksikleri recall hesabına dahil ettik.

**İki kişi “yanlış kanun” deyip farklı numaralar önerirse ne olur?**

Dört sınıflı kappa bunu etiket uyumu sayar. Önerilen numaraların aynı olduğunu garanti etmez. Doğru kanun ve maddeyi kesinleştirmek için düzeltmeleri ayrıca metinden kontrol etmek gerekir.

**31 uyuşmazlık nereden geliyor, nasıl çözeceksiniz?**

9 sistem atfında farklı etiketler var. 22 olası eksiği iki kişiden yalnız biri bildirdi. Üçüncü kişi metni inceleyip son kararı kaydedecek. Kappayı ilk iki bağımsız etiketle ölçüyoruz. İkinci görüşü henüz gelmemiş 34 olası eksik bu 31’e dahil değil.

**Eksik atıflarda neden Jaccard kullandınız?**

İki kişinin listelerindeki ortak eklemeleri tüm benzersiz eklemelere böldük. Ek bildirim olan 26 çift incelemeli kararda ortalama benzerlik 0,49, rastgele eşleştirmede 0,004. İki listenin de boş olduğu kararları dahil edersek ortalama 0,88’e çıkıyor.

### Kutluay · Slayt 5–6

**★ 80 eksik atıf varsa recall neden 604 / (604 + 80) değil?**

Katı yöntemde yanlış kanuna veya maddeye giden atıfların doğru karşılığı da kaçırılmış sayılıyor. Böylece 80 + 20 + 5 = 105 eksik var. Recall 604 / 709 ≈ %85. Precision ise 604 / 647 ≈ %93. Kanun atfı olmayan 18 ifade yalnızca yanlış pozitif sayılıyor.

**Grup 3 eklenince doğruluk değişti mi?**

Grup 3 hariç 216 kararda katı precision %93,02 ve recall %85,65. Grup 3 dahil 228 kararda %93,35 ve %85,19. Örneklem ve inceleme sayısı değişti. Bu küçük farkları sistemin başarısında bir değişim olarak yorumlamıyoruz.

**80 eksik atfın hepsi doğrulandı mı?**

İki kişi 24’ünü birlikte buldu. 22’sinde uyuşmazlık var, 34’ünde ikinci görüş bekleniyor. Ön hesapta hepsini dahil ettik. Bazıları reddedilirse recall yükselebilir. İki kişinin de gözden kaçırdığı atıflar varsa gerçek recall daha düşük olabilir.

**Katı ve esnek kuralları neden karşılaştırdınız?**

Puanlama tercihinin etkisini görmek istedik. Esnek yöntemde uyuşmazlıklarda sistem lehine karar verip yalnızca ayrıca bildirilen eksikleri sayıyoruz. Precision %93’ten %95’e, recall %85’ten %88’e çıkıyor. Güven aralıklarını bu iki senaryo için ayrı hesapladık.

**Güven aralıklarını neden karar bazında hesapladınız?**

Aynı karardaki atıflar ortak bir hatadan etkilenebilir. Kararları tüm atıflarıyla birlikte 1.000 kez yeniden örnekledik. Katı yöntemde genel %95 güven aralıkları precision için %91–96, recall için %81–89. Bu yöntem eksik teslimlerden doğabilecek yanlılığı gidermez.

### Erol · Slayt 7

**★ Hukukta kapsam %43,8 ise sistem atıfların yarısından fazlasını mı kaçırıyor?**

Kapsam en az bir kanun atfı bulunan kararların payı. Bazı kararlar gerçekten atıf içermeyebilir. Recall ise gerçek atıfların ne kadarını yakaladığımızı ölçüyor. Hukukta kapsam %43,8 iken incelenen örneklemde katı recall tahmini %82.

**Her kanun atfı ağda bağlantı oluşturuyor mu?**

Madde numarası bulunmayan bir kanun atfı da kapsama giriyor. En az bir kanun atfı olan karar oranı cezada %67,8 ve hukukta %43,8. Maddeye bağlanabilen kararların payı ise sırasıyla %64,2 ve %41,0.

**Daire farklarını neyle karşılaştırdınız?**

Her dal içinde dairelerin aynı atıf oranına sahip olduğu varsayımını ki-kare testiyle sınadık. Her iki dalda p < 0,001. Cramér V cezada 0,37, hukukta 0,63. Daire ile atıf bulunması arasındaki ilişki hukukta daha güçlü. Test bunun nedenini açıklamıyor.

**2025’teki düşüşün nedeni ne? Hocaya ne raporlayacaksınız?**

Ceza kararlarında oran 2024’te %62, 2025’te %1,8. Kontrol örnekleminde 2025 kararı olmadığı için nedeni doğrulayamadık. Önce o yılın metin biçimini ve sistemin nasıl okuduğunu kontrol etmek gerekir. Rapordaki 19 bulgu arasında bu düşüş, şüpheli kanun numaraları ve çelişkili tarihler yüksek öncelikli.

### Kerem · Slayt 8–10

**★ Null modelde neyi korudunuz, neyi değiştirdiniz?**

Her kararın bağlandığı madde sayısını ve her maddenin geçtiği karar sayısını koruduk. Bağlantı çiftlerinin madde uçlarını değiştirip ağı 100 kez yeniden kurduk. İlk 50 PageRank listesinin asıl listeyle ortalama Jaccard benzerliği cezada 0,59, hukukta 0,53. Bu sayede atıf sıklığı aynı kaldığında birlikte anılma örüntüsünün etkisini inceleyebildik.

**Yönergede ilk 50 isteniyor. Sağ grafikte neden 10 kanun var?**

`07_top50.csv` içinde maddeler ve kanunlar için ilk 50 sıralamalarını saklıyoruz. Solda ilk 50 maddenin farklı ölçülere göre örtüşmesi var. Sağda madde puanlarını kanun bazında toplamakla doğrudan kanun ağında sıralama yapmayı karşılaştırıyoruz. Bu grafikte PageRank için cezada 9, hukukta 7 ortak kanun var. Bu sonuç yalnızca ilk 10’a ait.

**Neden üç ayrı ölçü kullandınız?**

Derece farklı komşuları, güç birlikte anılma sayılarının toplamını, PageRank ise bağlantılı maddelerin önemini de hesaba katıyor. Güç ve PageRank listelerinde cezada 45, hukukta 29 ortak madde var. Rastgele iki ilk 50 listesinde yaklaşık 5 ve 7 ortak madde bekliyoruz.

**Ana eşik 10 ise neden 5 ve 20 karar da gösteriliyor?**

Ana ağda en az 10 kararda geçen maddeleri kullandık ve 55 kalıp maddeyi projeksiyondan önce çıkardık. 5 ve 20 eşiklerini yalnızca duyarlılık kontrolünde karşılaştırdık. Ceza listelerinde 47 madde ortak kaldı. Eşiği 10’da tutup kalıp maddeleri dahil ettiğimizde yalnızca 11 madde ortak kaldı.

**%10 hata oranını nereden buldunuz?**

Bu bir simülasyon senaryosu. Atıfların %10’unu rastgele başka maddelere yönlendirdik. Ortalama Jaccard cezada 0,94, hukukta 0,79. Gerçek hatalar belirli kanunlarda yoğunlaşırsa etkileri farklı olabilir. Bu oranı precision’dan türetmedik.

**0,79 kappa ile 0,79 Jaccard aynı anlama mı geliyor?**

Kappa iki kişinin etiket uyumunu şans payını hesaba katarak ölçüyor. Buradaki Jaccard hukukta %10 kaydırma sonrasında ilk 50 listelerinin ne kadar örtüştüğünü ölçüyor. Aynı maddeler kendi aralarında sıralama değiştirirse Jaccard değişmez.

### Prova öncesi kaynak kontrolü

- Safa ve Çağlar — `02_caglar_slayt.md`, `01_validation_report.csv`, `02_kappa.csv`, `02_missed_agreement.csv`.
- Kutluay — `03_kutlu_slayt.md`, `03_pr_table.csv`, `04_errors.csv`.
- Erol — `05_erol_slayt.md`, `05_coverage_summary.csv`, `06_data_issues.md`.
- Kerem — `07_kerem_slayt.md`, `07_top50.csv`, `07_overlap.csv`, `08_robustness.csv`.

Yeni teslim gelirse 1–6 ve 12–13. slaytlardaki örneklem sayıları ile ön sonuçları güncel çıktılarla karşılaştırın.
