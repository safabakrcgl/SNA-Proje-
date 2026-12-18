# Slayt 3: İki anotatör ne kadar uyuşuyor? (Çağlar, 1,5 dk)

> Bu dosyayı `notebooks/02_kappa.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/02_fig_kappa.png`. Kaynak tablolar: `01_gold_merged.csv`, `02_kappa.csv`, `02_missed_agreement.csv`.

## Slayt metni

**Kappa kapsamı 97/270 atıflı karar** (313/884 atıf; 13/23 öğrenci teslim etti). Dal: ceza + hukuk, dönem: 2006-2025. Ön sonuç.

| Kapsam | Karar | Atıf | Ham uyum | Şansla beklenen | κ, 4 etiket [%95 GA] | κ, doğru/diğer | Landis–Koch (4 etiket) |
|---|---|---|---|---|---|---|---|
| Genel (2006–2025) | 97 | 313 | %97 | %87 | 0,79 [0,59; 0,92] | 0,80 | önemli |
| Ceza (criminal, 2006–2025) | 45 | 189 | %97 | %94 | 0,57 [0,16; 0,90] | 0,66 | orta |
| Hukuk (civil, 2006–2025) | 52 | 124 | %97 | %77 | 0,86 [0,65; 1,00] | 0,86 | neredeyse tam |
| Dönem: 2006–2010 | 34 | 93 | %94 | %79 | 0,69 [0,22; 0,95] | 0,73 | önemli |
| Dönem: 2011–2016 | 35 | 113 | %98 | %95 | 0,66 [0,00; 1,00] | 0,66 | önemli |
| Dönem: 2017–2025 | 28 | 107 | %99 | %85 | 0,94 [0,74; 1,00] | 0,94 | neredeyse tam |

- **Çakışma:** 313 atıfın 9 tanesinde (%3) etiketler farklı (ceza 5, hukuk 4).
- **Çözüm:** üçüncü kişi metne bakıp karar verir. Çözülen 0, bekleyen 9.
- **Kaçırılan atıflar:** iki tarafın da teslim ettiği 108 karardan 26 tanesinde en az bir ekleme var; bunlarda ortalama Jaccard 0,49 (rastgele eşleme: 0,00). Tek kişinin bulduğu atıf: 22.

## Konuşma notu

1. "Her karara iki kişi atandı. İki geçerli etiketin bulunduğu atıflarda uyumu ölçtük."
2. "Ham uyum %97; ama şansla bile %87 uyum beklenirdi. Şans payını çıkarınca kappa 0,79."
3. "9 atıfta anlaşamadık; bunları üçüncü bir kişi metne bakarak çözüyor, 9 tanesi bekliyor."

## Dürüstçe söylenecek sınırlar

- 300 kararın 30 tanesinde sistem hiç atıf çıkarmadı. Bu kararlar kappaya giremez, yalnızca kaçırılan atıf kontrolünde kullanılır. Kappa için üst sınır 270 karardır.
- Etiketlerin çoğu `correct` olduğunda şansla beklenen uyum yükselir ve kappa, ham uyum yüksekken bile düşük çıkabilir. Bu yüzden ikisi birlikte verilir.
- Kappa yalnızca etiketi karşılaştırır. İki kişi `wrong_law` deyip farklı doğru kanun yazdıysa bu uyum sayılır.
- Alt gruplarda karar sayısı azsa güven aralığı geniştir; gruplar arası fark yorumlanmamalı.
