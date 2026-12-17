# Slayt 4: Sistem ne kadar doğru, ne kadarını yakalıyor? (Kutlu, 2 dk)

> Bu dosyayı `notebooks/03_precision_recall.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/03_fig_pr.png`. Tablolar: `03_pr_table.csv`, `03_tests.csv`, `04_errors.csv`.

## Slayt metni

**n = 72/300 karar, 217 atıf anotasyonlu** (217 atıfa henüz tek kişi baktı). Dal: ceza + hukuk, dönem: 2006-2025. Ön sonuç.

| | Precision lenient | Precision strict | Recall lenient | Recall strict |
|---|---|---|---|---|
| Genel (217 atıf) | 0.94 [0.89–0.97] | 0.94 [0.89–0.97] | 0.93 [0.89–0.97] | 0.89 [0.85–0.94] |
| Ceza (134 atıf) | 0.98 [0.95–1.00] | 0.98 [0.95–1.00] | 0.92 [0.87–0.97] | 0.90 [0.86–0.95] |
| Hukuk (83 atıf) | 0.87 [0.77–0.95] | 0.87 [0.78–0.95] | 0.96 [0.92–1.00] | 0.88 [0.80–0.96] |

Köşeli parantez: %95 GA, kararlar üzerinden küme bootstrap (1000 tekrar, seed 2026).

- Ceza vs hukuk precision farkı: Fisher p = 0.003.
- Naif baseline (precision = 1): Wilson üst sınırı 0.961.

## Dürüstçe söylenecek sınırlar

- Anotasyonların çoğu henüz tek kişiden geliyor; uyuşmazlıklar çözülmedi. Gerçek değer strict ile lenient arasında.
- Kaçırılan atıflar (FN) anotatörün dikkatine bağlı; recall muhtemelen olduğundan yüksek görünüyor.
- Hücre başına atıf sayısı az; dönem farklarını yorumlamak için tüm anotasyonlar gerekli.
