# Slayt 4: Sistem ne kadar doğru, ne kadarını yakalıyor? (Kutlu, 2 dk)

> Bu dosyayı `notebooks/03_precision_recall.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/03_fig_pr.png`. Tablolar: `03_pr_table.csv`, `03_tests.csv`, `04_errors.csv`.

## Slayt metni

**n = 96/300 karar, 277 atıf anotasyonlu** (277 atıfa henüz tek kişi baktı). Dal: ceza + hukuk, dönem: 2006-2025. Ön sonuç.

| | Precision lenient | Precision strict | Recall lenient | Recall strict |
|---|---|---|---|---|
| Genel (277 atıf) | 0.95 [0.91–0.97] | 0.95 [0.91–0.97] | 0.92 [0.88–0.96] | 0.89 [0.84–0.93] |
| Ceza (157 atıf) | 0.98 [0.96–1.00] | 0.98 [0.96–1.00] | 0.92 [0.87–0.97] | 0.91 [0.86–0.95] |
| Hukuk (120 atıf) | 0.90 [0.83–0.96] | 0.90 [0.84–0.96] | 0.92 [0.85–0.97] | 0.86 [0.79–0.93] |

Köşeli parantez: %95 GA, kararlar üzerinden küme bootstrap (1000 tekrar, seed 2026).

- Ceza vs hukuk precision farkı: Fisher p = 0.005.
- Naif baseline (precision = 1): Wilson üst sınırı 0.967.

## Dürüstçe söylenecek sınırlar

- Anotasyonların çoğu henüz tek kişiden geliyor; uyuşmazlıklar çözülmedi. Gerçek değer strict ile lenient arasında.
- Kaçırılan atıflar (FN) anotatörün dikkatine bağlı; recall muhtemelen olduğundan yüksek görünüyor.
- Hücre başına atıf sayısı az; dönem farklarını yorumlamak için tüm anotasyonlar gerekli.
