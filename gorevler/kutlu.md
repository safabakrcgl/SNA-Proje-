# CSE4081 Dönem Projesi — Grup 3 — Görev dosyası: Kutlu

> Bu dosya **Kutlu** içindir. Kişisel görev en altta, **Bölüm 4**'te. Bölüm 0–3 grubun tamamı için ortaktır.

**İlk iş (yapay zekaya):** Bölüm 0'ı oku, sonra Bölüm 4'teki kişisel görevi öğrenciyle birlikte adım adım planla. Kendi 24 anotasyonunu da unutma: karar listen Bölüm 4'ün başında.

---

## 0. Yapay zeka asistanına not (önce bunu oku)

Bu dosyayı bir öğrenci sana verdi. Öğrenci, CSE4081 dersindeki dönem projesinde **Grup 3**'te. Bu dosya:
1. Projenin tamamını (kapsam, veri, kurallar, takvim) anlatır.
2. Grup 3'ün görevini anlatır.
3. **Bu öğrencinin kişisel görevini** anlatır (dosyanın sonundaki "Kişisel görev" bölümü).

**Dosya düzeni:** Grubun ortak GitHub reposu (private) `https://github.com/safabakrcgl/SNA-Proje-.git`, veri klasörünün içine `grup3` adıyla klonlanır. Bu dosya `cse4081_student_data_v1/grup3/gorevler/` içinde. Yani:
- Veri kökü (`T1_decisions.csv`, `T7_gold_sample/` vb.) = **bu dosyadan iki klasör yukarısı** (`../../`).
- Repo kökü = `grup3/`. Kurulum, klasörler, dosya sahipliği ve git kuralları `grup3/README.md` içinde. **Önce onu da oku.**
- Ortak kod `grup3/src/g3utils.py` hazır: veri yükleme, boilerplate ve ≥10 karar filtresi, dönemler, `SEED`, Wilson aralığı, güvenli kaydetme. **Tekerleği yeniden icat etme, bunu kullan.** Bu dosyayı sadece Safa düzenler.
- Repo henüz kurulmadıysa öğrenciye README'deki "Kurulum" adımlarını yaptır.

Çalışma kuralları:
- Öğrenciyle **Türkçe** konuş. Kod yorumları Türkçe veya İngilizce olabilir.
- Önce `README.txt` ve `DATA_CARD.md` dosyalarını oku, sonra veriyi pandas ile yükleyip sütunları kendin kontrol et. Bu dosyada yazan sütun adları ile gerçek dosya çelişirse **gerçek dosya doğrudur**, öğrenciye söyle.
- **Veriyi elle düzenleme.** Ham CSV'lerin üzerine asla yazma. Her şey koddan üretilir.
- Tüm rastgelelik için `SEED = 2026` kullan (veri setinin kendi tohumu da 2026).
- **Bir notebook = bir figür (veya bir tablo).** Notebook baştan sona "Restart & Run All" ile hatasız çalışmalı.
- Her sayının yanında **dal (criminal/civil) ve dönem** yazılı olmalı.
- Her sonuç bir **null model veya baseline** ile karşılaştırılmalı. Hoca bunu notlandırıyor (%30).
- Veri ders dışına çıkamaz: veri CSV'leri **repoya girmez** (`.gitignore` engelliyor). Tek istisna `annotations/` klasöründeki anotasyon dosyaları: grup kararıyla private repoda paylaşılır. Analiz sırasında üretilen, karar metni içeren tabloları `g3.save_table(df, ad, private=True)` ile `outputs/private/` klasörüne kaydet. Hiçbir şeyi internete veya harici servislere yükleme; karar metinlerini başka bir yapay zeka servisine toplu halde gönderme.
- **Sadece öğrencinin kendi notebook'larını ve çıktılarını düzenle** (dosya sahipliği tablosu: Bölüm 3 ve `grup3/README.md`). Başkasının dosyasına ve `src/g3utils.py`'ye dokunma; değişiklik gerekiyorsa öğrenciye söyle, o ilgili kişiye iletsin.
- Git: işe başlamadan `git pull`, bitince sadece kendi dosyalarını `git add` edip `git push`. Herkes `main` dalında çalışır, kişisel branch yok.
- Belirsiz bir şey varsa tahmin yürütme; varsayımını açıkça yaz ve öğrenciye "bunu grupta/hocaya teyit et" de.

---

## 1. Proje özeti

**CSE4081 Dönem Projesi: Yargıtay Kararlarının Kanun Maddesi Atıf Ağı**

Proje, Yargıtay'ın hangi kanun maddelerine nasıl atıf yaptığını inceler. Veri **iki modlu (bipartite) bir ağdır**: düğümler *kararlar* ve *kanun maddeleri*; bir kenar = bir karar bir maddeye atıf yapıyor. Proje bir araştırmanın parçası; en iyi sonuçlar bir dergi makalesine girecek.

**Araştırma soruları:**
- **RQ1** — Çıkarılan ağ ne kadar güvenilir? ← **Grup 3 (biz)**
- RQ2 — Madde ortak-atıf (co-citation) ağının yapısı nedir? (Grup 1, 2)
- RQ3 — Daireler (chamber) nasıl farklılaşıyor? (Grup 4)
- RQ4 — Büyük reformlar (yeni TCK 5237, yeni CMK 5271, yeni HMK 6100) atıfları nasıl değiştirdi? (Grup 5)

Kanunlar numarayla anılır: 5237 = yeni Türk Ceza Kanunu (eski: 765), 5271 = yeni Ceza Muhakemesi Kanunu (eski: 1412), 6100 = yeni Hukuk Muhakemeleri Kanunu (eski: 1086). Madde kimliği `kanun:madde` biçimindedir, ör. `5237:53`.

### Grup 3'ün resmi görev tanımı (hocanın metni)
- Karar başına iki anotasyonu birleştir, çakışmaları çöz.
- Precision ve recall'u **%95 güven aralığıyla**, **dal ve dönem** kırılımında ver. **Cohen's kappa** ver.
- Hataları sınıflandır.
- İlk 50 maddeyi (degree, strength, PageRank) **madde düzeyinde ve kanun düzeyinde** karşılaştır.
- **Daire ve yıl** bazında kapsamı (coverage) raporla.
- Veri hatalarını hocaya bildir (v1.1 sürümünde düzeltilecek).

### Tüm gruplar için kurallar (hocanın metni)
- Yalnızca **10 veya daha fazla kararda** geçen maddeleri kullan (paketin bu seçimi incelemiyorsa).
- Projeksiyon kurmadan önce **55 adet `candidate_boilerplate` maddeyi çıkar** (`T4_articles.csv` içinde `candidate_boilerplate == 1`; ör. 5320:8, 1412:321, 5237:53 — neredeyse her kararda geçiyorlar).
- **Ceza (criminal) ve hukuk (civil) ayrı analiz edilir.**
- Her sayının dalını ve dönemini belirt.
- Her sonucu bir null model veya baseline ile karşılaştır.
- Bir notebook bir figür yapar. Tüm seed'ler sabit. Veri elle düzenlenmez.
- Araçlar: Python (pandas, NetworkX, igraph, leidenalg, SciPy), harita için Gephi. Bonus: Neo4j'ye yükleyip bir sonucu Cypher/GDS ile tekrar üretmek.
- Zaman analizinde **`karar_year_clean`** kullan. 2006 öncesi veri çok seyrek.

### Ortak görev: Gold anotasyon (herkes)
- Her öğrenci **24 karar** kontrol eder (`T7_gold_sample/gold_assignment.csv`). Her karara iki anotatör bakar.
- Sistemin çıkardığı her atıf için işaretle: **doğru / yanlış kanun / yanlış madde / kanun atfı değil**.
- Sistemin **kaçırdığı** her atıfı ekle.
- Süre: ~2 saat. **Anotasyon dosyası eksiksiz değilse ara sunum notu verilmez.**

### Takvim (güncellenmiş)
| Tarih | Ne |
|---|---|
| 11 Ara Cuma (geçti) | 12 anotasyon + 1 sayfalık analiz planı |
| **16 Ara Çarşamba (grup içi)** | **Herkes 24 anotasyonu bitirip gruba teslim eder** |
| **17 Ara Perşembe (grup içi)** | Herkesin figür/tablosu hazır, prova |
| **18 Ara Cuma** | **Ara sunum (10 dk/grup)** — notun %10'u |
| 25 Ara Cuma | Taslak figürler (tahmini) |
| **29 Ara Salı** | **Final sunum (10 dk/grup)** + tüm teslimler — notun %10'u |

Sunum notlama kriterleri: araştırma sorusuna cevap %40, doğru yöntem + null model/baseline %30, tekrarlanabilir notebook %20, anlaşılırlık %10.

Grup teslimleri (finalde): 1 sayfa analiz planı, her figürü/tabloyu üreten notebook'lar, 2–4 figür + 1–2 tablo, makale formatında 2 sayfa yöntem+bulgular, 10 dk sunum. Her öğrenci ayrıca 24 anotasyonlu karar teslim eder.

---

## 2. Veri seti (kısa rehber)

| Dosya | Satır | İçerik / önemli sütunlar |
|---|---|---|
| `T1_decisions.csv` | 99,728 | Karar başına 1 satır. `decision_id, chamber, chamber_code, branch, is_yargitay, karar_year_clean, n_ref_mentions, n_articles, date_conflict, header_id_conflict, year_source, ...` |
| `T2_references.csv` | 224,215 | Atıf (mention) başına 1 satır. `decision_id, ref_seq, raw_text, law_id, article_id, law_resolved_from, ref_role, anachronism, fix_applied, is_law_level_only` |
| `T3_laws.csv` | 1,033 | Kanun kataloğu: `law_id, n_ref_mentions, n_decisions` (isimler boş) |
| `T4_articles.csv` | 6,033 | Madde kataloğu: `article_id, law_id, n_decisions, n_decisions_criminal, n_decisions_civil, candidate_boilerplate, is_law_level_only` |
| `T5_chambers.csv` | 65 | Daire kataloğu, yıllara göre karar sayıları |
| **`bipartite_article_level.csv`** | 202,740 | **Ana kenar listesi**: `decision_id, article_id, n_mentions, branch, karar_year_clean, is_yargitay` |
| `law_level_mentions.csv` | 12,281 | Madde numarası olmayan, sadece kanun düzeyindeki atıflar: `decision_id, law_id, n_mentions` |
| `coverage_chamber_year.csv` | 702 | `chamber_code, karar_year_clean, decisions, decisions_with_refs, share` |
| `bipartite_non_yargitay.csv` | 774 | Yargıtay dışı kayıtların kenarları (genelde kullanma) |
| `neo4j/` | 5 dosya | Neo4j import dosyaları (bonus) |
| `T7_gold_sample/` | 4 dosya | Anotasyon materyali (aşağıda) |

Yükleme:
```python
import pandas as pd
decs  = pd.read_csv("T1_decisions.csv")
edges = pd.read_csv("bipartite_article_level.csv")
arts  = pd.read_csv("T4_articles.csv")
merged = edges.merge(decs, on="decision_id").merge(arts, on="article_id")
```
Join anahtarları: `decision_id` (T1/T2/edges/gold), `article_id` (T2/T4/edges), `law_id` (T2/T3/law_level_mentions).

### Gold (anotasyon) dosyaları — `T7_gold_sample/`
- `gold_decisions.csv` — 300 karar, tam metin (`decision_text`). **Tabakalı örnek: 2 dal × 3 dönem × 50 karar.** Dönemler: `2006-2010`, `2011-2016`, `2017-2025`. Sütunlar: `decision_id, branch, period, karar_year, n_chars, n_ref_mentions, decision_text`.
- `gold_references_to_check.csv` — 884 çıkarılmış atıf. Sistemin değerleri + boş anotasyon sütunları: `annot_verdict, annot_correct_law_id, annot_correct_article, annot_ref_role, annotator`.
- `gold_missed_references_template.csv` — kaçırılan atıflar için boş şablon: `decision_id, raw_text, law_id, article, annotator`.
- `gold_assignment.csv` — hocanın orijinal dağıtımı (`decision_id, annotator_1, annotator_2`, S01–S25 kodlarıyla). **Biz bunu kullanmıyoruz**: kodlar isimlere çevrildi, kullandığımız dosya `grup3/annotations/anotasyon_dagilimi.csv` (Bölüm 3, "Anotasyon dağılımı").

### Bilinen sınırlar (DATA_CARD'dan)
- 2,128 atıfta kanun "tahmin edilmiş" (`law_resolved_from == "inferred"`).
- 949 satır anakronizm bayraklı (çoğu 6100/HMK'ya 2011 öncesi kararlarda atıf).
- Düzeltme kuralları uygulanmış (`fix_applied`): ör. 6100→1086, 6100→2004.
- Kanun ve madde isimleri boş.
- Örnekleme kuralı belgelenmemiş.
- Sürüm: klasör/README "v1" diyor, hocanın duyurusu "v2" diyor. Rakamlar bazen farklı (README: atıflı karar 58,513; duyuru: kenarı olan karar 54,865 — DATA_CARD'a göre ikisi de doğru, farklı şeyleri sayıyorlar). Sürüm farkı gruba sorulacak.

---

## 3. Grup 3 ortak çalışma düzeni

### Repo ve klasör yapısı
Repo: `https://github.com/safabakrcgl/SNA-Proje-.git` (private). Kurulum adımları `grup3/README.md` içinde.
```
cse4081_student_data_v1/        ← veri (dokunulmaz, repoda DEĞİL)
  grup3/                        ← ORTAK REPO
    README.md                   ← kurulum, kurallar, dosya sahipliği
    gorevler/                   ← bu görev dosyaları
    src/g3utils.py              ← ortak kod (sadece Safa düzenler)
    notebooks/                  ← her figür/tablo için bir notebook (çıktısız commit)
    outputs/                    ← sonuç csv/png (repoda)
    outputs/private/            ← karar metni alıntılı tablolar (repoda DEĞİL)
    annotations/                ← anotasyon_dagilimi.csv, annot_Ad_Soyad.csv, missed_Ad_Soyad.csv (repoda, private)
    docs/                       ← plan, sunum notları, 2 sayfalık metin
```
Notebook isimleri: `NN_kisaad.ipynb` (ör. `02_kappa.ipynb`). Çıktılar `outputs/` altında, notebook ile aynı numarayla başlar (ör. `outputs/02_kappa.csv`).

Her notebook şöyle başlar:
```python
import sys; sys.path.insert(0, "../src")
import g3utils as g3
edges = g3.load_edges()                           # sadece Yargıtay, law_id sütunu eklenmiş
crim  = g3.filter_edges(edges, branch="criminal") # boilerplate çıkar + >=10 karar
rng   = g3.rng()                                  # SEED = 2026
g3.save_table(df, "03_pr_table.csv")              # karar metni sütunu varsa private=True ister
g3.save_fig(fig, "03_fig_pr.png")
```
`g3utils` içindekiler: `load_decisions, load_edges, load_references, load_laws, load_articles, load_chambers, load_coverage, load_law_level, load_gold, load_assignment, my_gold_decisions(ad_soyad), normalize_name, law_of, assign_period, boilerplate_ids, filter_edges(branch, period, min_decisions, drop_boilerplate), wilson_ci, save_table, save_fig`, sabitler `SEED, BRANCHES, PERIODS, VERDICTS`.

### Anotasyon kodları (grup standardı)
Hoca ayrı bir format verirse **hocanınki geçerlidir**. Vermediyse:

`annot_verdict` sütunu şu dört değerden biri:
| Kod | Anlamı |
|---|---|
| `correct` | Kanun ve madde doğru |
| `wrong_law` | Madde numarası doğru ama kanun yanlış → `annot_correct_law_id` doldur |
| `wrong_article` | Kanun doğru ama madde yanlış → `annot_correct_article` doldur |
| `not_statute` | Bu bir kanun maddesi atfı değil (ör. içtihat numarası, tarih, esas no) |

`annotator` sütununa **adını soyadını** yaz, `anotasyon_dagilimi.csv`'de yazdığı gibi (ör. `Safa Bakırcıoğlu`). Kaçırılan atıfları `missed_Ad_Soyad.csv` dosyasına ekle (`decision_id, raw_text, law_id, article, annotator`).

Dosya adı: Türkçe karakter olmadan `annot_Ad_Soyad.csv`, `missed_Ad_Soyad.csv` (ör. `annot_Safa_Bakircioglu.csv`). Sadece kendi kararlarının satırlarını içersin. Kendi kararlarının listesi Bölüm 4'ün başında hazır; kodla görmek için: `g3.my_gold_decisions("Safa Bakırcıoğlu")`.

Anotasyon dosyaları `grup3/annotations/` klasörüne konur ve **repoya push edilir** (repo private). Sadece kendi dosyanı `git add` et. Çağlar herkesinkini oradan okur; diğer gruplardaki öğrencilerin dosyalarını Safa/Çağlar ekler.

### Anotasyon dağılımı (kesinleşti — hocanın 15 Aralık e-postası)
Hocanın verisi 25 kişiye göre (S01–S25 kodlarıyla) hazırlandı, sınıfta **23 kişi** var. Hoca kodları gruplara 5'er verdi; 4 kişilik gruplarda (Grup 2 ve 5) beşinci kodun 24 kararı üyelere eşit bölündü (kişi başı 6 karar, atıf sayısına göre dengelendi).

**Biz S-kodu kullanmıyoruz; her şey isim üzerinden.** Kodlar isimlere çevrildi ve tek bir dosyada toplandı:

- `grup3/annotations/anotasyon_dagilimi.csv` (veri kökünde de aynı dosya var) — `decision_id, anotator_1, anotator_2`, 300 satır, hücrelerde öğrenci adları. Bu dosya sınıfa da gönderildi.
- Her kararı iki farklı kişi etiketler; aynı karara iki kez bakan kimse yok.
- 5 kişilik gruplarda herkes **24**, 4 kişilik gruplarda (Grup 2: Ali Doğan Pekdaş, Ebubekir Bağdaş, Furkan Ekiz, Ömer Faruk Aydın; Grup 5: Sena Can, Berkem Aras, Emirhan Can, Hazal Bahadur) herkes **30** karar yapar.
- Diğer gruplar da `annotator` sütununa adlarını yazar. Ad yazımı farklı olursa (Türkçe karakter, büyük harf, boşluk) birleştirirken düzeltilir: `g3.normalize_name()`.

**Bağımsızlık:** Grup 3'ün kararlarının ikinci anotatörleri Grup 1 ve Grup 5 öğrencileri. Kappa anlamlı olsun diye etiketlerken onlarla cevapları konuşma.

### Grup içi görev dağılımı (18 Aralık'a kadar)
| Kişi | Görev | Çıktı | Kim kullanır |
|---|---|---|---|
| **Çağlar** | Anotasyonları birleştirme + çakışma + **Cohen's kappa** | `outputs/01_gold_merged.csv`, `01_missed_merged.csv`, `02_kappa.csv` | Kutlu, Safa |
| **Kutlu** | **Precision / recall + %95 GA** (dal × dönem) + **hata sınıflandırma** | `03_pr_table.csv`, `03_fig_pr.png`, `04_errors.csv` | Safa |
| **Erol** | **Daire × yıl kapsamı** + **veri hataları raporu** (hocaya) | `05_fig_coverage.png`, `06_data_issues.csv` + `.md` | Safa |
| **Kerem** | **Top-50 madde vs kanun düzeyi** (degree, strength, PageRank) + duyarlılık | `07_top50.csv`, `07_fig_top50.png` | Safa |
| **Safa** | Koordinasyon, ortak kod (`g3utils.py`), anotasyon toplama, **sunum** | `src/g3utils.py`, slaytlar | Herkes |

**Herkes ayrıca kendi 24 anotasyonunu 16 Aralık Çarşamba akşamına kadar bitirir.**

### Ara sunum (18 Aralık) akışı — 10 dk
1. RQ1 ve neden önemli (1 dk) — Safa
2. Veri ve gold örneklem tasarımı: 300 karar, 2 dal × 3 dönem (1 dk) — Safa
3. Kappa ve çakışmalar (1.5 dk) — Çağlar
4. Precision/recall + hata türleri (2 dk) — Kutlu
5. Kapsam ve veri hataları (1.5 dk) — Erol
6. Top-50 madde vs kanun düzeyi (1.5 dk) — Kerem
7. 29 Aralık'a kadar plan (1.5 dk) — Safa

Ara sunumda sonuçlar **ön sonuç** olabilir (tüm sınıfın anotasyonları gelmemiş olabilir). Bunu slaytta dürüstçe yaz: "n = X/300 karar anotasyonlu".

---

## 4. Kişisel görev — KUTLU: Precision, recall (%95 GA) ve hata sınıflandırması

**Rolün:** RQ1'in ana cevabını sen veriyorsun: "Çıkarma sistemi ne kadar doğru ve ne kadarını yakalıyor?" Girdin Çağlar'ın `outputs/01_gold_merged.csv` ve `outputs/01_missed_merged.csv` dosyaları. **Onlar gelene kadar Çağlar'ın simüle verisiyle (veya kendi sahte verinle) kodu yaz, gerçek veri gelince sadece yeniden çalıştır.**

### Senin anotasyonun — 24 karar, 81 atıf
`annotator` sütununa **Kutluay Talay** yaz. Dosyaların: `annotations/annot_Kutluay_Talay.csv`, `annotations/missed_Kutluay_Talay.csv`. Son tarih **16 Aralık Çarşamba akşamı**.

| # | decision_id | dal | dönem | atıf |
|---|---|---|---|---|
| 1 | `YRG_12HD_2006_261_2006_2988` | civil | 2006-2010 | 3 |
| 2 | `YRG_12HD_2007_10383_2007_12395` | civil | 2006-2010 | 2 |
| 3 | `YRG_12HD_2009_27998_2010_9567` | civil | 2006-2010 | 2 |
| 4 | `YRG_14HD_2006_7597_2006_9372` | civil | 2006-2010 | 1 |
| 5 | `YRG_10HD_2012_17931_2013_10625` | civil | 2011-2016 | 3 |
| 6 | `YRG_12HD_2014_16876_2014_20473` | civil | 2011-2016 | 2 |
| 7 | `YRG_13HD_2015_13621_2016_18565` | civil | 2011-2016 | 1 |
| 8 | `YRG_10HD_2019_6538_2021_3137` | civil | 2017-2025 | 10 |
| 9 | `YRG_12HD_2016_28383_2018_1675` | civil | 2017-2025 | 2 |
| 10 | `YRG_12HD_2017_9404_2018_6118` | civil | 2017-2025 | 5 |
| 11 | `YRG_12HD_2024_2560_2024_7559` | civil | 2017-2025 | 2 |
| 12 | `YRG_12HD_2024_4730_2024_9524` | civil | 2017-2025 | 2 |
| 13 | `YRG_22HD_2016_21753_2019_19783` | civil | 2017-2025 | 2 |
| 14 | `YRG_5HD_2018_12819_2019_11063` | civil | 2017-2025 | 1 |
| 15 | `YRG_3CD_2009_12833_2010_9331` | criminal | 2006-2010 | 6 |
| 16 | `YRG_7CD_2007_17185_2010_939` | criminal | 2006-2010 | 5 |
| 17 | `YRG_11CD_2015_5435_2016_2739` | criminal | 2011-2016 | 3 |
| 18 | `YRG_2CD_2012_26199_2013_16221` | criminal | 2011-2016 | 2 |
| 19 | `YRG_4CD_2012_32231_2014_2593` | criminal | 2011-2016 | 0 |
| 20 | `YRG_7CD_2012_19681_2013_9837` | criminal | 2011-2016 | 5 |
| 21 | `YRG_17CD_2019_11878_2019_14792` | criminal | 2017-2025 | 4 |
| 22 | `YRG_19CD_2017_4050_2017_11320` | criminal | 2017-2025 | 2 |
| 23 | `YRG_2CD_2021_7640_2022_21470` | criminal | 2017-2025 | 6 |
| 24 | `YRG_7CD_2019_4754_2021_11825` | criminal | 2017-2025 | 10 |

Yapay zekaya: öğrenciyle her kararı tek tek aç (`gold_decisions.csv` → `decision_text`), o karardaki atıfları (`gold_references_to_check.csv`) metinle karşılaştır, `annot_verdict`'i öğrencinin kararıyla doldur. **Kararı öğrenci verir**; sen metinde atfın geçtiği yeri bulmasına ve kaçırılan atıfları aramasına yardım et. Bu bir insan anotasyonudur, etiketleri kendin otomatik doldurma.

### Teslim tarihleri
- **14 Ara Pzt:** Çağlar'dan çıktı formatını al (sütun adları bölüm 3'te ve Çağlar'ın görevinde yazıyor).
- **15 Ara Sal:** Kod simüle veriyle uçtan uca çalışıyor, figür taslağı hazır.
- **16 Ara Çar:** Kendi 24 anotasyonun bitti.
- **17 Ara Per öğlen:** Gerçek veriyle son tablo + figür + 1 slayt.

### Tanımlar (yapay zekaya: bunları birebir uygula ve notebook'ta markdown olarak yaz)
- **TP (doğru pozitif):** `verdict_final == "correct"` olan çıkarılmış atıf.
- **FP:** `wrong_law`, `wrong_article` veya `not_statute` olan çıkarılmış atıf.
- **FN:** Sistemin kaçırdığı atıf (`01_missed_merged.csv`). Not: `wrong_law`/`wrong_article` olan bir atıfın *doğru* hali de aslında kaçırılmıştır; bunu FN'ye ekleyip eklemediğini **iki varyant** olarak raporla (strict / lenient).
- **Precision = TP / (TP + FP)**, **Recall = TP / (TP + FN)**, F1.
- Birim: atıf (mention). İkinci bir analiz olarak **karar düzeyi** de ver (karar başına "tüm atıfları doğru mu?").

### Adımlar
1. Precision, recall, F1'i hesapla: **genel**, **dal × dönem (6 hücre)**, ve dal bazında.
2. **%95 güven aralığı:** Wilson aralığı (`statsmodels.stats.proportion.proportion_confint(method="wilson")`). Ek olarak karar düzeyinde **küme bootstrap** (kararlar yeniden örneklenir, 1000 tekrar, `SEED = 2026`) — aynı karardaki atıflar bağımsız değil, bunu notebook'ta açıkla.
3. **Belirsizlik bandı:** Çakışmalar henüz çözülmediyse `verdict_strict` ve `verdict_lenient` ile iki precision ver → "gerçek precision bu aralıkta" de.
4. **Baseline / karşılaştırma:**
   - Dönemler arası fark anlamlı mı? (ör. 2006-2010 vs 2017-2025 için iki oran z-testi veya chi-kare, Fisher exact). Criminal vs civil aynı şekilde.
   - Naif baseline: "tüm atıflar doğru" varsayımı (precision = 1) ve sistemin kendi `in_text_check` bayrağının precision'ı (bayrak = 1 olanlar ne kadar doğru?).
5. **Hata sınıflandırması** (`outputs/04_errors.csv` + kısa tablo):
   - Tür: `wrong_law / wrong_article / not_statute / missed`, dal × dönem dağılımı.
   - Olası nedenlerle çaprazla: `law_resolved_from` (ör. `inferred`), `ref_role`, `anachronism`, `fix_applied`, `section`. Hangi koşulda hata oranı yükseliyor?
   - En sık hatalı 10 madde/kanun ve 5–10 tipik örnek (`raw_text` kesiti ile, kısa). Örnekler karar metni içerdiği için `outputs/private/04_error_examples.csv` dosyasına (`private=True`); slayta sadece kısa alıntı.
   - Veri hatası gibi görünen şeyleri (sistematik bir kural hatası gibi) **Erol'a ilet**; o hocaya rapor hazırlıyor.
6. **Figür** (`outputs/03_fig_pr.png`): Forest plot — y ekseninde 6 hücre (criminal/civil × 3 dönem) + genel; x ekseninde precision ve recall noktaları ile %95 GA çubukları. Renk: dal. Başlık/eksen etiketinde n yaz.

### Notebook'lar
- `notebooks/03_precision_recall.ipynb` → `03_pr_table.csv`, `03_fig_pr.png`
- `notebooks/04_error_classes.ipynb` → `04_errors.csv` (+ isteğe bağlı çubuk grafik)

### Sunumda senin slaytın (2 dk)
Forest plot + bir cümlelik cevap: "Ceza davalarında precision X [GA], hukukta Y [GA]; en sık hata türü Z." Kaç karar/atıf üzerinden hesaplandığını yaz.
