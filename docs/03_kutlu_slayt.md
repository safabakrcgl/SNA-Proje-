# Slayt 5: Sistem ne kadar doğru, ne kadarını yakalıyor? (Kutlu, 2 dk)

> Bu dosyayı `notebooks/03_precision_recall.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/03_fig_pr.png`. Tablolar: `03_pr_table.csv`, `03_tests.csv`, `04_errors.csv`.

## Slayt metni

**n = 300/300 karar, 884 atıf anotasyonlu** (0 atıfa henüz tek kişi baktı). Dal: ceza + hukuk, dönem: 2006-2025. Ön sonuç.

| | Precision lenient | Precision strict | Recall lenient | Recall strict |
|---|---|---|---|---|
| Genel (884 atıf) | 0.95 [0.94–0.97] | 0.93 [0.91–0.95] | 0.88 [0.85–0.90] | 0.84 [0.81–0.87] |
| Ceza (559 atıf) | 0.98 [0.96–0.99] | 0.95 [0.93–0.97] | 0.88 [0.84–0.92] | 0.85 [0.81–0.89] |
| Hukuk (325 atıf) | 0.91 [0.88–0.94] | 0.89 [0.84–0.93] | 0.87 [0.83–0.91] | 0.82 [0.77–0.86] |

Köşeli parantez: %95 GA, kararlar üzerinden küme bootstrap (1000 tekrar, seed 2026).

- Ceza vs hukuk precision farkı: Fisher p = 0.000.
- Naif baseline (precision = 1): Wilson üst sınırı 0.966.

## Dürüstçe söylenecek sınırlar

- Anotasyonların çoğu henüz tek kişiden geliyor; uyuşmazlıklar çözülmedi. Strict ve lenient iki ayrı puanlama varsayımıdır.
- Kaçırılan atıflar (FN) anotatörün dikkatine bağlı; recall muhtemelen olduğundan yüksek görünüyor.
- Hücre başına atıf sayısı az; dönem farklarını yorumlamak için tüm anotasyonlar gerekli.
