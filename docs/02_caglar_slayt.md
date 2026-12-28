# Slayt 3: İki anotatör ne kadar uyuşuyor? (Çağlar, 1,5 dk)

> Bu dosyayı `notebooks/02_kappa.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/02_fig_kappa.png`. Kaynak tablolar: `01_gold_merged.csv`, `02_kappa.csv`, `02_missed_agreement.csv`.

## Slayt metni

**Kappa kapsamı 270/270 atıflı karar** (884/884 atıf; 23/23 öğrenci teslim etti). Dal: ceza + hukuk, dönem: 2006-2025.

| Kapsam | Karar | Atıf | Ham uyum | Şansla beklenen | κ, 4 etiket [%95 GA] | κ, doğru/diğer | Landis–Koch (4 etiket) |
|---|---|---|---|---|---|---|---|
| Genel (2006–2025) | 270 | 884 | %97 | %89 | 0,76 [0,63; 0,87] | 0,78 | önemli |
| Ceza (criminal, 2006–2025) | 135 | 559 | %98 | %93 | 0,63 [0,36; 0,86] | 0,65 | önemli |
| Hukuk (civil, 2006–2025) | 135 | 325 | %97 | %81 | 0,83 [0,68; 0,94] | 0,85 | neredeyse tam |
| Dönem: 2006–2010 | 90 | 253 | %96 | %90 | 0,56 [0,13; 0,84] | 0,60 | orta |
| Dönem: 2011–2016 | 90 | 284 | %99 | %89 | 0,87 [0,72; 0,97] | 0,90 | neredeyse tam |
| Dönem: 2017–2025 | 90 | 347 | %97 | %88 | 0,79 [0,57; 0,97] | 0,79 | önemli |

- **Çakışma:** 884 atıfın 24 tanesinde (%3) etiketler farklı (ceza 14, hukuk 10).
- **Çözüm:** üçüncü kişi metne bakıp karar verir. Çözülen 0, bekleyen 24.
- **Kaçırılan atıflar:** iki tarafın da teslim ettiği 300 karardan 69 tanesinde en az bir ekleme var; bunlarda ortalama Jaccard 0,67 (rastgele eşleme: 0,00). Tek kişinin bulduğu atıf: 34.

## Konuşma notu

1. "Her karara iki kişi atandı. İki geçerli etiketin bulunduğu atıflarda uyumu ölçtük."
2. "Ham uyum %97; ama şansla bile %89 uyum beklenirdi. Şans payını çıkarınca kappa 0,76."
3. "24 atıfta anlaşamadık; bunları üçüncü bir kişi metne bakarak çözüyor, 24 tanesi bekliyor."

## Dürüstçe söylenecek sınırlar

- 300 kararın 30 tanesinde sistem hiç atıf çıkarmadı. Bu kararlar kappaya giremez, yalnızca kaçırılan atıf kontrolünde kullanılır. Kappa için üst sınır 270 karardır.
- Etiketlerin çoğu `correct` olduğunda şansla beklenen uyum yükselir ve kappa, ham uyum yüksekken bile düşük çıkabilir. Bu yüzden ikisi birlikte verilir.
- Kappa yalnızca etiketi karşılaştırır. İki kişi `wrong_law` deyip farklı doğru kanun yazdıysa bu uyum sayılır.
- Alt gruplarda karar sayısı azsa güven aralığı geniştir; gruplar arası fark yorumlanmamalı.
