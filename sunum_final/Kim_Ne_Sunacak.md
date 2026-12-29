# Kim ne sunacak?

Final sunumu, 29 Aralık 2026. Sayılar son hali: bütün hakem kararları işlendi.

> Bu dosyayı `sunum_final/build_final.py` üretir, elle düzenlemeyin.

| Kişi | Slaytlar | Süre |
|---|---|---|
| Safa Bakırcıoğlu | 1–2, 14–15 | 1:35 |
| Umut Çağlar Çelik | 3–4 | 1:45 |
| Kutluay Talay | 5–7 | 2:05 |
| Erol Kahyaoğlu | 8–9 | 1:45 |
| Kerem Adalı | 10–13 | 2:30 |
| **Toplam** | 1–15 | **9:40** |

## Gelişim sunumundan bu yana ne değişti?

Katı (strict) puanlama, 300 karar, 2006–2025.

| | Gelişim sunumu | Şimdi |
|---|---|---|
| Precision, genel | %92,9 | %94,0 |
| Precision, ceza | %95,3 | %96,1 |
| Precision, hukuk | %88,6 | %90,5 |
| Recall, genel | %83,9 | %84,9 |
| Recall, ceza | %85,1 | %86,2 |
| Recall, hukuk | %81,6 | %82,6 |
| Yanlış atıf | 63 | 53 |
| Eksik atıf | 119 | 110 |
| Kappa | 0,76 | 0,76 |

- Tartışmalı 24 etiketin 10 tanesi doğru çıktı, 14 tanesi hata olarak kaldı. 34 olası eksik atıfın 25 tanesi onaylandı, 9 tanesi reddedildi.
- Kappa ilk iki etiketten hesaplandığı için değişmez.
- Gelişim sunumunda hata simülasyonu varsayılan oranlarla yapılmıştı. Şimdi ölçtüğümüz oranları kullanıyoruz: ilk 50’de cezada 48, hukukta 42 madde kalıyor.
- Sunumun sonundaki yedek slaytta bu karşılaştırma var. Hoca sorarsa oraya geç.

## Safa Bakırcıoğlu: slayt 1–2, 14–15

### Slayt 1: Açılış (15 sn)

Araştırma sorumuzu söylüyor: Yargıtay kararları ile kanun maddeleri arasındaki bağlantılara güvenebilir miyiz?

**Ne söyleyeceksin?**
- Selam ver, grubu tanıt.
- Soruyu tek cümleyle söyle: bağlantılar ne kadar doğru ve hatalar sıralamayı değiştiriyor mu?

### Slayt 2: Tek bir yanlış kanun numarası (35 sn)

Gerçek bir hata örneği. Sistem madde numarasını (364) doğru bulmuş ama kanunu yanlış yazmış: 5311 yerine 2004 olmalı. Ağda olmayan bir bağlantı oluşuyor.

**Ne söyleyeceksin?**
- Ağı açıkla: karar bir maddeye atıf yapıyorsa aralarında bağlantı var.
- Önce 5311’i, sonra 2004’ü göster.
- “Bunun ne sıklıkta olduğunu ölçtük” diyerek sözü Çağlar’a ver.

**Sorulursa**
- *Kanun numarası neden önemli?* Aynı madde numarası birçok kanunda var. 5311:364 ile 2004:364 ağda iki ayrı düğüm.

### Slayt 14: Cevabımız (40 sn)

Araştırma sorusunun cevabı: var olan bağlantılar çoğunlukla doğru (%94), ama gerçek atıfların yaklaşık %15 kadarı eksik veya yanlış yere bağlı. 58 anlaşmazlığın hepsi çözüldü.

**Ne söyleyeceksin?**
- %94 precision, %85 recall.
- Ceza sıralaması güvenle kullanılabilir, kalıp maddeler çıkarılmışsa.
- Hukuk sıralamasında, özellikle alt sıralarda dikkat.
- 2025 verisi kontrol edilmeden zaman analizi yapılmamalı.

**Sorulursa**
- *Diğer gruplara öneriniz ne?* Kalıp maddeleri çıkarın, 2025’i ayrı tutun, hukuk ağının alt sıralarını kesin sonuç gibi yorumlamayın.

### Slayt 15: Kapanış (5 sn)

Teşekkür ve sorular.

**Ne söyleyeceksin?**
- Teşekkür et, soruları al. Soru kimin bölümündeyse o cevaplasın.

## Umut Çağlar Çelik: slayt 3–4

### Slayt 3: 300 kararı üç adımda kontrol ettik (45 sn)

Yöntemi anlatıyor. İki dal × üç dönem × 50 karar = 300 karar. Her karara iki kişi baktı, anlaşamadıkları yerde üçüncü kişi karar verdi. 58 anlaşmazlığın hepsi çözüldü.

**Ne söyleyeceksin?**
- 300 karar, 884 atıf, karar başına iki kişi.
- Anlaşmazlık: 24 etiket ve 34 olası eksik atıf.
- Üçüncü kişi o kararı daha önce etiketlememiş biri.
- Yapay zeka önerisi kullanıldığını açıkça söyle.

**Sorulursa**
- *Yapay zeka kullandınız mı?* Evet, bazı etiketlerde ve üçüncü incelemelerde yapay zeka önerisi kullandık. Bu yüzden kappayı tamamen bağımsız iki insanın uyumu diye sunmuyoruz.
- *Neden 300 karar?* Örneklemi hocamız verdi: her dal ve dönemden 50 karar.

### Slayt 4: Değerlendiriciler ne kadar anlaştı? (60 sn)

884 atıfın 860 tanesinde aynı etiket verilmiş (%97). Çoğu etiket “doğru” olduğu için şansla da %89 uyum beklenir. Kappa bu şans payını çıkarır: 0,76.

**Ne söyleyeceksin?**
- Önce %97 ve %89 sayılarını göster.
- Genel kappa 0,76, ceza 0,63, hukuk 0,83.
- Kappayı üçüncü incelemeden önce hesapladığımızı söyle.
- Sözü Kutluay’a ver.

**Sorulursa**
- *Uyum %97 iken ceza kappası neden 0,63?* Cezada hata az, neredeyse her etiket “doğru”. Şansla beklenen uyum yükselince kappa düşer. Güven aralığı da geniş.
- *Neden 270 karar?* Diğer 30 kararda sistem hiç atıf bulmadı. Karşılaştıracak etiket yok, ama eksik atıf kontrolünde kullandık.

## Kutluay Talay: slayt 5–7

### Slayt 5: Precision ve recall (55 sn)

Precision: sistemin bulduklarının kaçı doğru? %94. Recall: gerçek atıfların kaçını buldu? %85. Parantezler %95 güven aralığı.

**Ne söyleyeceksin?**
- İki kavramı birer cümleyle açıkla.
- Alt satırı göster: %94 ve %85.
- Ceza %96, hukuk %90 precision. Fark anlamlı (p = 0,001).
- Lenient puanlamada recall %88.

**Sorulursa**
- *Recall’u nasıl hesapladınız?* Doğru bulunan 831, kaçırılan veya yanlış bağlanan 148. 831 / 979 = %85.
- *Strict ve lenient farkı ne?* Strict, yanlış bağlanan atıfı hem yanlış hem de eksik sayar. Lenient yalnızca yanlış sayar.

### Slayt 6: Zamanla değişti mi? (25 sn)

Aynı sonuçlar dal ve dönem kırılımında. Çizgiler güven aralığı. Aralıklar üst üste biniyor, yani zamanla belirgin bir değişim iddia edemeyiz.

**Ne söyleyeceksin?**
- Ceza recall %85–%87, hukuk %78–%86 arasında.
- Hukukta son dönemi göster, “fark var gibi ama kanıt yetmiyor” de.

**Sorulursa**
- *Hukukta sistem kötüleşti mi?* Bunu söyleyemeyiz. O grupta yalnızca 50 karar var, aralıklar örtüşüyor.
- *Cezada precision %99 iken %94 olmuş, bu düşüş değil mi?* Bir düşüş eğilimi var ama sınırda kalıyor (Fisher p = 0,051, eşik 0,05). Bu yüzden kesin bir değişim demiyoruz.

### Slayt 7: Hata türleri (45 sn)

53 yanlış atıf var: 31 yanlış kanun, 15 kanun atfı değil, 7 yanlış madde. Kaçırılan atıf ise 110. Asıl sorun kaçırılanlar.

**Ne söyleyeceksin?**
- Çubukları, sonra sağdaki büyük sayıyı göster.
- Önemli bulgu: kanun numarası maddenin yanında yazmıyorsa sistem bağlamdan tahmin ediyor ve 38 atıfın 25 tanesi yanlış çıkıyor. Diğerlerinde 846 atıfın 28 tanesi.
- Sözü Erol’a ver.

**Sorulursa**
- *Bütün eksik atıflar kesin mi?* 85 tanesini iki kişi de buldu. Yalnız bir kişinin bulduğu 34 tanesine üçüncü kişi baktı.
- *Bu sorun nasıl düzelir?* Kanun numarası metinde açık değilse atıf işaretlenmeli veya ağdan çıkarılıp sonuç yeniden bakılmalı.

## Erol Kahyaoğlu: slayt 8–9

### Slayt 8: Kapsam daireye göre değişiyor (60 sn)

Artık örneklem değil, bütün kararlar. Her satır bir daire, her sütun bir yıl. Koyu renk, kararların çoğunda kanun atfı var demek. Ceza %67,8, hukuk %43,8.

**Ne söyleyeceksin?**
- Satır, sütun ve rengi açıkla.
- Üstteki iki yüzdeyi göster.
- Daire farkı büyük: Cramér V cezada 0,37, hukukta 0,63.
- Düşük oran her zaman hata değildir, bazı kararlar kısa usul kararı.

**Sorulursa**
- *Düşük kapsam düşük recall mı demek?* Hayır. Kapsam, atıf içeren kararların oranı. Recall, gerçek atıfların kaçının bulunduğu.
- *Karşılaştırma neye göre?* Baseline: bütün dairelerde oran aynı olsaydı. Ki-kare testi bunu iki dalda da reddediyor (p < 0,001).

### Slayt 9: 19 veri sorunu (45 sn)

Hocaya bildirilecek sorunların en önemli üçü: 2025’te atıf oranının çökmesi, imkânsız kanun numaraları, çelişkili yıllar.

**Ne söyleyeceksin?**
- %62’den %1,8’e düşüşü göster, nedenini bilmediğimizi söyle.
- 675 atıfta kanun numarası bir veya iki haneli. Bunlar kanun değil, örneğin fıkra numarası veya para tutarı.
- 167 kararda yıl, karar numarasıyla çelişiyor.
- Sözü Kerem’e ver.

**Sorulursa**
- *2025 neden düştü?* Bilmiyoruz. Örneklemde 2025 kararı yok. Metin biçimi değişmiş olabilir, kontrol edilmeli.

## Kerem Adalı: slayt 10–13

### Slayt 10: Sıralamalar (35 sn)

Solda: farklı ölçülerle yapılan ilk 50 madde listelerinin kaçı ortak. Sağda: kanunları iki yolla sıralayınca ilk 10’un kaçı ortak. PageRank’te ceza 9/10, hukuk 7/10.

**Ne söyleyeceksin?**
- Degree: kaç farklı maddeyle birlikte geçiyor. Strength: ne sıklıkta birlikte geçiyor. PageRank: komşuların önemi de hesaba katılıyor.
- Strength ile PageRank cezada 45, hukukta 29 ortak madde veriyor.
- Sonuç: ölçü seçimi hukukta daha çok fark yaratıyor.

**Sorulursa**
- *Rastgele olsaydı kaç ortak olurdu?* Yaklaşık 5 ceza veya 7 hukuk maddesi.

### Slayt 11: Kalıp maddelerin etkisi (35 sn)

Neredeyse her kararda geçen 55 kalıp maddeyi çıkarıyoruz. Çıkarmasaydık cezada ilk 50’nin yalnızca 11, hukukta 36 tanesi aynı kalırdı.

**Ne söyleyeceksin?**
- “Boilerplate” kelimesini açıkla: her kararda tekrar eden standart ifade.
- Cezadaki 11 çubuğunu göster.
- Bu seçim, en az karar eşiğinden çok daha etkili.

**Sorulursa**
- *Neden 55 madde?* Veri setinde aday kalıp madde olarak işaretli gelen maddeler. Bütün gruplar aynı kuralı kullanıyor.

### Slayt 12: Hatalar sıralamayı değiştiriyor mu? (60 sn)

Örneklemde ölçtüğümüz hata oranlarını ağa uyguladık: kaçırma oranı kadar bağlantı sildik, yanlış oranı kadarını rastgele taşıdık, 100 kez tekrarladık. İlk 50’de cezada 48, hukukta 42 madde kalıyor.

**Ne söyleyeceksin?**
- 18 Aralık’ta %10 varsaymıştık, şimdi ölçülen oranları kullandığımızı söyle.
- “Both” satırlarını göster.
- Null model cezada 37, hukukta 34. Bizim sonuçlar bunun üstünde.
- Sonuç: ceza sıralaması sağlam, hukuk daha kırılgan.

**Sorulursa**
- *Null model neyi koruyor?* Her kararın ve her maddenin bağlantı sayısını koruyor, kimin kime bağlı olduğunu karıştırıyor.
- *En önemli sınır ne?* Hataları rastgele dağıttık. Gerçekte hep aynı kanunlar karışıyorsa etki daha büyük olabilir.

### Slayt 13: Sonuçlar tekrar üretilebilir (20 sn)

Bütün sayılar sekiz notebook’tan geliyor. Sabit seed (2026) ile sırayla çalıştırınca aynı sonuç çıkıyor.

**Ne söyleyeceksin?**
- Üç grubu birer cümleyle geç.
- Veriyi elle değiştirmediğimizi söyle.
- Sözü Safa’ya ver.

**Sorulursa**
- *Güven aralıkları nasıl hesaplandı?* 1.000 bootstrap örneği, karar bazında. Aynı karardaki atıflar birlikte kalıyor.
