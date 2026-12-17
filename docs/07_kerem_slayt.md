# Slayt 6: Top-50 madde, madde düzeyi vs kanun düzeyi (Kerem, 1,5 dk)

Figürler: `outputs/07_fig_top50.png` (ana), `outputs/08_fig_robustness.png`. Kaynak tablolar: `07_overlap.csv`, `08_robustness.csv`.
Tüm sayılar: PageRank, Yargıtay, 2006-2025, madde ≥10 karar; aksi yazmadıkça boilerplate çıkarılmış. 1–2 haneli hatalı kanun numaraları (Erol, 06/I03) çıkarıldı.

## Slayt metni

**Zirve sağlam, liste ise analiz seçimlerine duyarlı**

| Ne değişirse? | Listede ortak kalan: ceza | Listede ortak kalan: hukuk |
|---|---|---|
| Madde düzeyi → kanun düzeyi (ilk 10 kanun) | 9/10 (τ = 0,70) | 7/10 (τ = 0,66) |
| Atıfların %10'u yanlış maddeye kayarsa (ilk 50 madde) | ~48/50 | ~44/50 |
| Eşik 5 yerine 20 karar (ilk 50) | 47/50 | 39/50 |
| Boilerplate çıkarılmazsa (ilk 50) | **11/50** | 36/50 |
| *Baseline: rastgele iki liste (ilk 50)* | *~5/50* | *~7/50* |

## Konuşma notu

1. "Ağı madde yerine kanun düzeyinde kurunca zirve değişmiyor: cezada TCK ve CMK, hukukta TMK, HMK ve Kadastro Kanunu. Alt sıralar ise oynuyor."
2. "Bunun bir nedeni, ortak-atıf ağırlığının yaklaşık %40'ının aynı kanunun maddeleri arasında olması. Kanun düzeyine geçince bu bilgi kayboluyor."
3. "Rastgele %10 hata eklediğimizde top-50 cezada neredeyse aynı, hukukta biraz daha kırılgan. Hukuk ağı daha küçük."
4. "En büyük etki hatadan değil, boilerplate kararından geliyor: cezada 50 maddenin yalnızca 11'i ortak kalıyor."

## Null model (soru gelirse)

Karar ve madde derecelerini koruyup ağı 100 kez karıştırdık. Gerçek PageRank top-50'nin cezada ~37'si, hukukta ~35'i karışık ağda da top-50'de. Yani PageRank büyük ölçüde maddenin ne kadar sık geçtiğini yansıtıyor, ama tamamını değil.

## Dürüstçe söylenecek sınırlar

- %10 hata oranı **varsayım**; Kutlu'nun ölçtüğü oran gelince `08` notebook'unda `ASSUMED_ERROR` güncellenecek.
- Eklenen hatalar rastgele. Gerçek hatalar sistematikse (hep aynı kanunlar karışıyorsa) etki daha büyük olabilir.
- Maddesiz atıfları içeren kanun (b) varyantında boilerplate çıkarılamıyor, çünkü bu atıflarda madde numarası yok.
- Veride madde/fıkra numarasından üretilmiş sahte kanunlar vardı ("kanun 1", "kanun 13"); çıkardık. Hoca v1.1'de düzeltirse notebook'lar yeniden çalıştırılmalı.
- Ceza 2006-2010 dönemi filtrelerden sonra yalnızca 32 madde ve 7 kanun içeriyor; bu dönem için sıralama yorumlanmamalı.
