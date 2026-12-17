# Slayt 5: Kapsam ve veri hataları (Erol, 1,5 dk)

Figür: `outputs/05_fig_coverage.png`. Kaynak tablolar: `05_coverage_summary.csv`, `05_chamber_funnel.csv`, `06_data_issues.csv`. Hocaya giden rapor: `docs/06_data_issues.md`.
Tüm sayılar: Yargıtay, `karar_year_clean` 2006-2025; *atıflı karar* = en az bir kanun atfı olan karar (`share`). Aksi yazmadıkça Genel Kurullar hariç.

## Slayt metni

**Ağ ceza dairelerini iyi, hukuk dairelerini zayıf temsil ediyor; atıf oranı daireden daireye şansla açıklanamayacak kadar değişiyor**

| | Ceza | Hukuk |
|---|---|---|
| Karar sayısı | 60.579 | 38.502 |
| Atıflı karar oranı (%95 GA) | %67,8 (67,4–68,1) | %43,8 (43,3–44,3) |
| Ağda kenarı olan karar | %64,2 | %41,0 |
| En iyi temsil edilen daireler | 7CD %95, 16CD %94 | 12HD %99, 8HD %94 |
| En zayıf daireler | 5CD %29, 18CD %38 | 6HD %6, 22HD %6, 9HD %10 |
| *Baseline: oran daireden bağımsız (χ²)* | *χ² = 8.110, V = 0,37* | *χ² = 15.503, V = 0,63* |
| %99,8 funnel sınırı dışındaki daire | 17/23 | 18/23 |

**Veri hataları:** 19 sorun bulduk (3'ü yüksek önemde), hepsi koddan üretildi ve hocaya gönderilecek:
1. 2025'te ceza kararlarında atıf oranı %62'den %1,8'e düşüyor: büyük olasılıkla çıkarım hatası (764 karar).
2. 675 atıfta 1–2 haneli "kanun" numarası var: "TCK 53/1-2-3" ifadesinden kanun 53, harç tutarından kanun 17 üretilmiş.
3. 167 kararda `karar_year_clean` çelişkili tarihten alınmış: 2014 tarihli bir karar 1997'ye düşüyor.

## Konuşma notu

1. "Isı haritası daire × yıl. Ceza dairelerinin kararlarının üçte ikisinde en az bir kanun atfı var, hukukta bu oran yarının altında. Genel Kurullarda neredeyse hepsinde var (%97)."
2. "Bu fark şans değil. Her dairenin oranını dal ortalamasıyla karşılaştırdık (funnel plot). Şansla dairelerin %0,2'si dışarıda kalmalıydı, ama 23 dairenin 17-18'i dışarıda. Hukukta etki daha güçlü."
3. "Yani ağ bazı daireleri çok iyi temsil ediyor (12HD, 7CD), bazılarını neredeyse hiç (6HD, 22HD). Daire karşılaştırması yapan Grup 4 bunu bilmeli."
4. "Veride 19 sorun bulduk. En önemlisi: 2025 ceza kararlarında atıf neredeyse sıfır; zaman analizinde 2025 güvenilir değil."

## Null model (soru gelirse)

Sıfır hipotezi: bir dal içinde atıf oranı bütün dairelerde aynıdır. Daire × (atıflı, atıfsız) tablosunda chi-kare testi p < 0,001. Etki büyüklüğü Cramér's V ile ölçüldü: cezada 0,37, hukukta 0,63. Funnel plot'taki sınırlar dal ortalaması etrafında binom %95 ve %99,8 aralıkları. Karar sayısı büyüdükçe daralıyor, bu yüzden küçük dairelerin uç değerleri yanlış alarm vermiyor.

## Dürüstçe söylenecek sınırlar

- Düşük atıf oranı her zaman hata demek değil. Bazı dairelerin kararları kısa usul kararları; örneğin 17HD 2021 kararlarının medyanı 639 karakter. Bunun ne kadarının çıkarım hatası olduğunu ancak gold örneklemle ölçebiliriz.
- 2025 düşüşünü metinden doğrulayamadık, çünkü gold örneklemde 2025 kararı yok.
- 2006 öncesinde yalnızca 45 karar var, bunların 9'unun yılı da tarih çelişkisi yüzünden yanlış. 2006-2010 ceza dönemi de ince: 2.392 karar, hukukta 8.550.
- Kanun madde sayısı kontrolündeki üst sınırlar (ör. TCK 345, CMK 334, HMK 452 madde) resmi metinden alındı. Elle teyit edilmeli.
