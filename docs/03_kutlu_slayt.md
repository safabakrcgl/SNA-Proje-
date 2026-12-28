# Slayt 5: Sistem ne kadar doğru, ne kadarını yakalıyor? (Kutlu, 2 dk)

> Bu dosyayı `notebooks/03_precision_recall.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/03_fig_pr.png`. Tablolar: `03_pr_table.csv`, `03_tests.csv`, `04_errors.csv`.

## Slayt metni

**n = 300/300 karar, 884 atıf anotasyonlu** (0 atıfa tek kişi baktı, bekleyen hakem kararı: 11). Dal: ceza + hukuk, dönem: 2006-2025. Ön sonuç.

| | Precision lenient | Precision strict | Recall lenient | Recall strict |
|---|---|---|---|---|
| Genel (884 atıf) | 0.94 [0.92–0.96] | 0.94 [0.92–0.96] | 0.88 [0.85–0.91] | 0.85 [0.81–0.88] |
| Ceza (559 atıf) | 0.96 [0.94–0.98] | 0.96 [0.94–0.98] | 0.88 [0.84–0.92] | 0.86 [0.82–0.90] |
| Hukuk (325 atıf) | 0.91 [0.87–0.94] | 0.90 [0.86–0.94] | 0.87 [0.83–0.91] | 0.83 [0.78–0.87] |

Köşeli parantez: %95 GA, kararlar üzerinden küme bootstrap (1000 tekrar, seed 2026).

- Ceza vs hukuk precision farkı: Fisher p = 0.003 (lenient).
- Naif baseline (precision = 1): Wilson üst sınırı 0.956.

## Dürüstçe söylenecek sınırlar

- Her atıfa iki kişi baktı; bekleyen hakem kararı: 11. Strict, yanlış kanun/madde atıfının doğru halini de kaçırılmış sayar; lenient saymaz.
- Kaçırılan atıflar (FN) anotatörün dikkatine bağlı; recall muhtemelen olduğundan yüksek görünüyor.
- Hücre başına atıf sayısı az; dönem farkları temkinli yorumlanmalı.
