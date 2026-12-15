# CSE4081 Dönem Projesi: Grup 3 (RQ1, veri kalitesi ve duyarlılık)

Yargıtay kararları × kanun maddeleri atıf ağının ne kadar güvenilir olduğunu inceliyoruz.

Görev dosyaları: [`gorevler/`](gorevler/). Herkes kendi dosyasını (`caglar.md`, `kutlu.md`, `erol.md`, `kerem.md`, `safa.md`) yapay zeka asistanına okutarak başlar.

> ⚠️ **Veri kuralı:** Ders verisi ve karar metinleri bu repoya **girmez**. `.gitignore` csv dosyalarını zaten engelliyor. Karar metni alıntısı içeren tablolar `outputs/private/` klasörüne kaydedilir; o klasör de repoya girmez.

## 1. Kurulum (herkes bir kez)

Repo, **veri klasörünün içine** `grup3` adıyla klonlanmalı:

```
cse4081_student_data_v1/      ← hocanın verdiği veri (zip'ten çıkan klasör)
  T1_decisions.csv
  bipartite_article_level.csv
  T7_gold_sample/
  ...
  grup3/                      ← BU REPO
    gorevler/  notebooks/  outputs/  src/  annotations/
```

```bash
cd cse4081_student_data_v1
git clone https://github.com/safabakrcgl/SNA-Proje-.git grup3
cd grup3
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
nbstripout --install               # notebook çıktıları commit'te otomatik temizlenir
```

Kontrol:
```bash
python -c "import sys; sys.path.insert(0,'src'); import g3utils as g3; print(len(g3.load_edges()))"
```
`202740` yazmalı. "Veri bulunamadı" hatası alırsan repo yanlış klasöre klonlanmıştır.

## 2. Klasörler

| Klasör | İçerik | Repoya girer mi? |
|---|---|---|
| `gorevler/` | Kişi başı görev dosyaları | Evet |
| `src/g3utils.py` | Ortak kod: yükleme, filtreler, dönemler, kaydetme | Evet (**sadece Safa düzenler**) |
| `notebooks/` | Her figür/tablo için bir notebook | Evet (çıktısız) |
| `outputs/` | Notebook'ların ürettiği png ve sonuç csv'leri | Evet |
| `outputs/private/` | Karar metni alıntısı içeren tablolar | **Hayır** |
| `annotations/` | `annot_Ad_Soyad.csv`, `missed_Ad_Soyad.csv`, `anotasyon_dagilimi.csv` | Evet |
| `docs/` | Analiz planı, sunum notları, 2 sayfalık metin | Evet |

## 3. Notebook ve dosya sahipliği (çakışma olmaması için)

| No | Notebook | Sahibi | Çıktılar |
|---|---|---|---|
| 01 | `01_merge_annotations.ipynb` | Çağlar | `01_gold_merged.csv`, `01_missed_merged.csv`, `private/01_conflicts_to_review.csv` |
| 02 | `02_kappa.ipynb` | Çağlar | `02_kappa.csv` |
| 03 | `03_precision_recall.ipynb` | Kutlu | `03_pr_table.csv`, `03_fig_pr.png` |
| 04 | `04_error_classes.ipynb` | Kutlu | `04_errors.csv`, `private/04_error_examples.csv` |
| 05 | `05_coverage.ipynb` | Erol | `05_fig_coverage.png`, `05_coverage_summary.csv` |
| 06 | `06_data_issues.ipynb` | Erol | `06_data_issues.csv`, `docs/06_data_issues.md` |
| 07 | `07_top50_article_vs_law.ipynb` | Kerem | `07_top50.csv`, `07_overlap.csv`, `07_fig_top50.png` |
| 08 | `08_top50_robustness.ipynb` | Kerem | `08_robustness.csv`, `08_fig_robustness.png` |
| — | `src/`, `README.md`, `requirements.txt`, `docs/` iskeleti | Safa | |

**Kurallar:**
1. **Sadece kendi dosyalarını düzenle.** Başkasının notebook'unda bir şey değişmeli ise ona yaz.
2. **Çalışmaya başlamadan `git pull`, bitince `git push`.** Değişikliği günlerce bekletme.
3. Herkes doğrudan `main` dalına push eder. Kişisel branch yok: herkes farklı dosyada çalıştığı için git değişiklikleri kendisi birleştirir. İstisna: başkalarını bozabilecek büyük bir değişiklik (ör. `g3utils.py`'yi baştan yazmak) geçici bir branch'te denenir, çalışınca `main`'e birleştirilir.
4. Commit öncesi notebook "Restart & Run All" ile hatasız çalışmalı.
5. `g3utils.py`'de değişiklik gerekiyorsa Safa'ya söyle.

Günlük akış:
```bash
git pull
# ... çalış ...
git add notebooks/03_precision_recall.ipynb outputs/03_*
git commit -m "Kutlu: precision/recall ilk sürüm"
git push
```

Çakışma olursa notebook'u elle birleştirmeye çalışma: kendi dosyanı yedekle, `git checkout --theirs <dosya>` ile karşı tarafın sürümünü al, kendi değişikliğini tekrar ekle. Ya da Safa'ya yaz.

## 4. Notebook başlangıç şablonu

```python
import sys; sys.path.insert(0, "../src")
import g3utils as g3
import pandas as pd, numpy as np, matplotlib.pyplot as plt

rng = g3.rng()                                   # SEED = 2026
edges = g3.load_edges()                          # sadece Yargıtay
crim = g3.filter_edges(edges, branch="criminal") # boilerplate çıkar + >=10 karar
civ  = g3.filter_edges(edges, branch="civil")

# ... analiz ...
g3.save_table(sonuc_df, "03_pr_table.csv")       # karar metni varsa private=True ister
g3.save_fig(fig, "03_fig_pr.png")
```

## 5. Proje kuralları (hocadan)

- Sadece ≥10 kararda geçen maddeler. Projeksiyondan önce 55 `candidate_boilerplate` madde çıkarılır.
- Ceza (criminal) ve hukuk (civil) ayrı analiz edilir; her sayının dalı ve dönemi yazılır.
- Her sonuç bir null model veya baseline ile karşılaştırılır.
- Bir notebook bir figür; seed'ler sabit; veri elle düzenlenmez.
- Zaman analizinde `karar_year_clean` kullanılır.

## 6. Takvim

| Tarih | Ne |
|---|---|
| 16 Ara Çar | Herkesin 24 anotasyonu bitti |
| 17 Ara Per | Figürler hazır, prova |
| **18 Ara Cuma** | **Ara sunum (10 dk)** |
| **29 Ara Salı** | **Final sunum + tüm teslimler** |
