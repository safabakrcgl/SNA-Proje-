# CSE4081 Dönem Projesi — Grup 3 — Görev dosyası: Kerem

> Bu dosya **Kerem** içindir. Kişisel görev en altta, **Bölüm 4**'te. Bölüm 0–3 grubun tamamı için ortaktır.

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
Hocanın verisi 25 kişiye göre (S01–S25 kodlarıyla) hazırlandı, sınıfta **22 kişi** var. Hoca kodları gruplara 5'er verdi; 4 kişilik gruplarda (Grup 2 ve 5) beşinci kodun 24 kararı üyelere eşit bölündü (kişi başı 6 karar, atıf sayısına göre dengelendi).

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

## 4. Kişisel görev — KEREM: Top-50 madde, madde düzeyi vs kanun düzeyi (duyarlılık analizi)

**Rolün:** "Sonuçlar, ağı madde düzeyinde mi kanun düzeyinde mi kurduğumuza göre değişiyor mu?" Bu, ağın güvenilirliğinin (RQ1) ikinci yarısı: çıkarma hataları ve analiz seçimleri **sıralamaları** ne kadar etkiliyor? Bu iş **anotasyonlara bağlı değil**, hemen başlayabilirsin.

### Senin anotasyonun — 24 karar, 67 atıf
`annotator` sütununa **Kerem Adalı** yaz. Dosyaların: `annotations/annot_Kerem_Adali.csv`, `annotations/missed_Kerem_Adali.csv`. Son tarih **16 Aralık Çarşamba akşamı**.

| # | decision_id | dal | dönem | atıf |
|---|---|---|---|---|
| 1 | `YRG_12HD_2008_27962_2009_7807` | civil | 2006-2010 | 2 |
| 2 | `YRG_12HD_2009_8116_2009_15420` | civil | 2006-2010 | 2 |
| 3 | `YRG_2HD_2006_9492_2006_16725` | civil | 2006-2010 | 1 |
| 4 | `YRG_2HD_2007_674_2007_12756` | civil | 2006-2010 | 2 |
| 5 | `YRG_4HD_2010_1004_2010_12789` | civil | 2006-2010 | 0 |
| 6 | `YRG_12HD_2011_18466_2011_30900` | civil | 2011-2016 | 2 |
| 7 | `YRG_1HD_2011_8206_2011_10065` | civil | 2011-2016 | 1 |
| 8 | `YRG_22HD_2017_11806_2017_27509` | civil | 2017-2025 | 0 |
| 9 | `YRG_4HD_2022_3701_2022_9678` | civil | 2017-2025 | 1 |
| 10 | `YRG_5HD_2021_992_2021_1736` | civil | 2017-2025 | 1 |
| 11 | `YRG_7HD_2021_6767_2022_428` | civil | 2017-2025 | 0 |
| 12 | `YRG_3CD_2009_24842_2010_4813` | criminal | 2006-2010 | 3 |
| 13 | `YRG_6CD_2009_19436_2010_9962` | criminal | 2006-2010 | 3 |
| 14 | `YRG_13CD_2011_6715_2012_6702` | criminal | 2011-2016 | 11 |
| 15 | `YRG_15CD_2012_4167_2012_35834` | criminal | 2011-2016 | 5 |
| 16 | `YRG_22CD_2015_27047_2016_17645` | criminal | 2011-2016 | 2 |
| 17 | `YRG_3CD_2011_38611_2013_7860` | criminal | 2011-2016 | 5 |
| 18 | `YRG_7CD_2008_18121_2011_1525` | criminal | 2011-2016 | 2 |
| 19 | `YRG_11CD_2021_42388_2022_6148` | criminal | 2017-2025 | 6 |
| 20 | `YRG_12CD_2017_2844_2018_2029` | criminal | 2017-2025 | 1 |
| 21 | `YRG_4CD_2021_17579_2023_25429` | criminal | 2017-2025 | 9 |
| 22 | `YRG_6CD_2021_12890_2021_12316` | criminal | 2017-2025 | 2 |
| 23 | `YRG_7CD_2017_5196_2017_5225` | criminal | 2017-2025 | 1 |
| 24 | `YRG_8CD_2021_15620_2022_19575` | criminal | 2017-2025 | 5 |

Yapay zekaya: öğrenciyle her kararı tek tek aç (`gold_decisions.csv` → `decision_text`), o karardaki atıfları (`gold_references_to_check.csv`) metinle karşılaştır, `annot_verdict`'i öğrencinin kararıyla doldur. **Kararı öğrenci verir**; sen metinde atfın geçtiği yeri bulmasına ve kaçırılan atıfları aramasına yardım et. Bu bir insan anotasyonudur, etiketleri kendin otomatik doldurma.

### Teslim tarihleri
- **15 Ara Sal:** Top-50 tabloları (ceza + hukuk) hazır.
- **16 Ara Çar:** Kendi 24 anotasyonun bitti; baseline/null hesabı hazır.
- **17 Ara Per öğlen:** Son figür + 1 slayt.

### Veri hazırlığı (kurallara uy)
- Kenarlar: `bipartite_article_level.csv`, sadece `is_yargitay == 1`.
- **55 `candidate_boilerplate` maddeyi çıkar** (`T4_articles.csv`).
- **≥ 10 karar** kuralı: madde, ilgili dalda en az 10 kararda geçmeli. (Duyarlılık için 5 ve 20 eşikleriyle de tekrarla — bu bizim paketimizin bu seçimi incelemesi sayılır.)
- **Ceza ve hukuk ayrı.** Dönem: önce tüm yıllar (2006–2025), sonra zaman kalırsa 3 dönem ayrı.

### Ağlar ve ölçüler
1. **Madde düzeyi:** Karar × madde ikili ağından madde-madde ortak-atıf projeksiyonu (iki madde aynı kararda geçiyorsa kenar; ağırlık = ortak karar sayısı). Büyük olabilir: seyrek matris kullan (`scipy.sparse`; `B.T @ B`).
   - **degree** = bağlantılı madde sayısı, **strength** = ağırlıklı derece, **PageRank** (ağırlıklı, `igraph` veya NetworkX).
   - Ayrıca ikili ağdaki derece (= maddenin geçtiği karar sayısı) — en basit ölçü.
2. **Kanun düzeyi:** Maddeleri kanuna topla (`law_id` = `article_id`'nin `:` öncesi). Bir karar bir kanunun herhangi bir maddesine atıf yapıyorsa kanuna kenar. İki varyant:
   - (a) sadece madde-düzeyi kenarlardan toplanmış,
   - (b) (a) + `law_level_mentions.csv` (madde numarası olmayan atıflar).
   Aynı üç ölçüyü kanun-kanun projeksiyonunda hesapla.
3. **Karşılaştırma:**
   - Madde düzeyindeki top-50'yi kanunlarına indir: top-50 maddenin kaçı hangi kanundan? Bu dağılım, kanun düzeyindeki sıralamayla uyumlu mu?
   - Ölçüler arası: degree vs strength vs PageRank top-50'leri ne kadar örtüşüyor (Jaccard) ve sıralama korelasyonu (Kendall τ, Spearman ρ)?
   - Kanun düzeyi (a) vs (b): law-level atıfları eklemek sıralamayı değiştiriyor mu?
   - Eşik duyarlılığı: 5 / 10 / 20 karar eşikleriyle top-50 Jaccard'ı.
4. **Null model / baseline (zorunlu):**
   - **Hata enjeksiyonu:** Kutlu'nun bulduğu hata oranıyla (gelene kadar %10 varsay) kenarların o kadarını rastgele sil veya başka maddeye kaydır, top-50'yi yeniden hesapla. 100 tekrar, `SEED = 2026`. Ortalama top-50 Jaccard ve Kendall τ → "Sıralama, ölçülen hata düzeyine karşı ne kadar sağlam?"
   - **Rastgele baseline:** İki rastgele 50'lik küme arasındaki beklenen Jaccard (karşılaştırma için alt sınır).
   - İsteğe bağlı: derece-koruyan ikili ağ karıştırma (bipartite configuration model) ile PageRank'in sadece dereceden gelip gelmediği.

### Çıktılar
- `outputs/07_top50.csv` — dal, düzey (article/law_a/law_b), ölçü, sıra, id, değer.
- `outputs/07_overlap.csv` — karşılaştırma çiftleri için Jaccard, Kendall τ, Spearman ρ.
- `outputs/07_fig_top50.png` — öneri: Ölçü çiftleri × dal için Jaccard ısı haritası **veya** hata enjeksiyonu altında Jaccard'ın hata oranına göre eğrisi (%0–20), dal başına bir çizgi. Hangisi daha net bir mesaj veriyorsa.

### Notebook'lar
- `notebooks/07_top50_article_vs_law.ipynb`
- `notebooks/08_top50_robustness.ipynb` (hata enjeksiyonu / null) → `outputs/08_robustness.csv`, `outputs/08_fig_robustness.png`

### Sunumda senin slaytın (1.5 dk)
"Ceza davalarında en merkezi maddeler / kanunlar şunlar; madde ve kanun düzeyi sıralamaları τ = X ile uyumlu; %10 hata eklense bile top-50'nin %Y'si değişmiyor."
