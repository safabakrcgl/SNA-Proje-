# CSE4081 Dönem Projesi — Grup 3 — Görev dosyası: Safa

> Bu dosya **Safa** içindir. Kişisel görev en altta, **Bölüm 4**'te. Bölüm 0–3 grubun tamamı için ortaktır.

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

## 4. Kişisel görev — SAFA: Koordinasyon, ortak kod, anotasyon toplama, sunum

**Rolün:** Grubun sunuma hazır ve tekrarlanabilir olmasından sen sorumlusun. Herkesin işi senin kurduğun klasör yapısına ve ortak koda oturacak; sunumu sen birleştireceksin.

### Senin anotasyonun — 24 karar, 75 atıf
`annotator` sütununa **Safa Bakırcıoğlu** yaz. Dosyaların: `annotations/annot_Safa_Bakircioglu.csv`, `annotations/missed_Safa_Bakircioglu.csv`. Son tarih **16 Aralık Çarşamba akşamı**.

| # | decision_id | dal | dönem | atıf |
|---|---|---|---|---|
| 1 | `YRG_12HD_2007_8840_2007_11220` | civil | 2006-2010 | 1 |
| 2 | `YRG_12HD_2009_15614_2009_24306` | civil | 2006-2010 | 2 |
| 3 | `YRG_2HD_2007_21170_2008_37` | civil | 2006-2010 | 3 |
| 4 | `YRG_2HD_2010_744_2010_2212` | civil | 2006-2010 | 8 |
| 5 | `YRG_5HD_2009_15120_2010_459` | civil | 2006-2010 | 2 |
| 6 | `YRG_5HD_2010_1990_2010_9661` | civil | 2006-2010 | 3 |
| 7 | `YRG_7HD_2009_7562_2009_5401` | civil | 2006-2010 | 1 |
| 8 | `YRG_13HD_2014_31307_2014_28184` | civil | 2011-2016 | 1 |
| 9 | `YRG_16HD_2011_8346_2012_3342` | civil | 2011-2016 | 2 |
| 10 | `YRG_21HD_2015_20882_2016_15190` | civil | 2011-2016 | 0 |
| 11 | `YRG_22HD_2012_19897_2013_7455` | civil | 2011-2016 | 0 |
| 12 | `YRG_5HD_2014_14586_2014_28666` | civil | 2011-2016 | 1 |
| 13 | `YRG_12HD_2019_9856_2020_5609` | civil | 2017-2025 | 2 |
| 14 | `YRG_6HD_2021_2413_2022_842` | civil | 2017-2025 | 0 |
| 15 | `YRG_11CD_2008_18136_2010_4222` | criminal | 2006-2010 | 7 |
| 16 | `YRG_2CD_2009_24517_2010_31382` | criminal | 2006-2010 | 3 |
| 17 | `YRG_2CD_2010_26733_2010_30235` | criminal | 2006-2010 | 3 |
| 18 | `YRG_CGK_2007_187_2007_212` | criminal | 2006-2010 | 1 |
| 19 | `YRG_12CD_2012_27089_2012_28611` | criminal | 2011-2016 | 2 |
| 20 | `YRG_15CD_2012_16386_2014_8195` | criminal | 2011-2016 | 6 |
| 21 | `YRG_15CD_2012_4168_2012_35843` | criminal | 2011-2016 | 6 |
| 22 | `YRG_15CD_2013_13521_2015_27463` | criminal | 2011-2016 | 7 |
| 23 | `YRG_16CD_2016_3750_2016_7278` | criminal | 2011-2016 | 8 |
| 24 | `YRG_17CD_2018_3978_2018_10836` | criminal | 2017-2025 | 6 |

Yapay zekaya: öğrenciyle her kararı tek tek aç (`gold_decisions.csv` → `decision_text`), o karardaki atıfları (`gold_references_to_check.csv`) metinle karşılaştır, `annot_verdict`'i öğrencinin kararıyla doldur. **Kararı öğrenci verir**; sen metinde atfın geçtiği yeri bulmasına ve kaçırılan atıfları aramasına yardım et. Bu bir insan anotasyonudur, etiketleri kendin otomatik doldurma.

### Teslim tarihleri
- **13–14 Ara (hemen):** Repo hazır → ilk push + arkadaşları davet et.
- **15 Ara Sal:** ✅ Dağılım netleşti (hocanın e-postası); kodlar isimlere çevrildi, `anotasyon_dagilimi.csv` hazır. Güncellenmiş md dosyalarını grubuna dağıt.
- **14 Ara Pzt:** Class stream'e anotasyon dosyası formatı/teslim çağrısı (aşağıda).
- **16 Ara Çar akşam:** Grup içi anotasyonlar tamam; sınıftan gelen dosyalar Çağlar'a.
- **17 Ara Per akşam:** Tüm slaytlar birleşti, **prova** (10 dk'yı aşmasın).
- **18 Ara Cuma:** Ara sunum.

### A. Ortak altyapı — ✅ KURULDU (13 Ara)
Repo `grup3/` olarak hazır: klasörler, `.gitignore` (veri CSV'lerini engeller, anotasyonlara izin verir), `.gitattributes` (nbstripout), `requirements.txt`, `README.md`, test edilmiş `src/g3utils.py`. Aşağıdaki liste ne kurulduğunun özeti; senin kalan işlerin:
- İlk push'u yap, 4 arkadaşı GitHub'da Collaborator olarak ekle (Settings → Collaborators → Add people).
- Diğer gruplardaki öğrencilerin anotasyon dosyalarını topla ve `annotations/` klasörüne ekle (hocanın teslim yoluna göre).
- Herkesin kurulumu çalıştırdığını kontrol et (README'deki kontrol komutu `202740` yazmalı).
- Grup 5 dönemleri açıklayınca `g3utils.PERIODS`'u güncelle.

Kurulanlar:
1. Klasörleri oluştur (bölüm 3'teki yapı).
2. `grup3/src/g3utils.py`:
   - `DATA` yolu (veri kökü), `SEED = 2026`.
   - `load_decisions()`, `load_edges(yargitay_only=True)`, `load_articles()`, `load_gold()`.
   - `boilerplate_ids()` → 55 madde; `filter_edges(edges, branch, min_decisions=10, drop_boilerplate=True)`.
   - `PERIODS = {"2006-2010": (2006, 2010), "2011-2016": (2011, 2016), "2017-2025": (2017, 2025)}` ve `assign_period(year)`. (Gold örneklemin dönemleri. Grup 5 resmi dönemleri açıklayınca burayı güncelle; o zamana kadar bunları kullanıyoruz — slaytta belirt.)
   - Basit bir `save_fig(fig, name)` (300 dpi, `outputs/` altına).
3. `grup3/README.md`: hangi notebook hangi figürü üretir, nasıl çalıştırılır, Python sürümü, paket listesi (`requirements.txt`: pandas, numpy, scipy, statsmodels, scikit-learn, networkx, python-igraph, matplotlib, seaborn).
4. Paylaşım: private repo `https://github.com/safabakrcgl/SNA-Proje-.git`. CSV verileri ve anotasyonlar `.gitignore` ile engelli.

### B. Anotasyon toplama (en kritik iş)
Precision/recall için **bütün sınıfın** anotasyonlarına ihtiyacımız var (300 kararın her biri 2 öğrencide). Tek başına grubumuzun 5 × 24 = 120 anotasyonu yetmez.

**Yapılanlar (15 Ara):**
- Hocanın e-postasıyla dağılım netleşti. Kodlar, sınıfın gönderdiği grup listelerindeki sırayla isimlere çevrildi; 4 kişilik gruplarda boşta kalan kodun kararları 6'şar bölündü.
- **Grup kararı: S-kodu kullanılmıyor, her şey isim üzerinden.** Sınıfa `anotasyon_dagilimi.csv` (isimli) gönderiliyor; aynı dosya `annotations/` içinde.

**Kalanlar:**
1. Gruplara mesajları ve `anotasyon_dagilimi.csv`'yi gönder: herkes `annotator` sütununa adını soyadını listedeki gibi yazsın.
2. Gelen dosyaları `annotations/` klasörüne `annot_Ad_Soyad.csv` / `missed_Ad_Soyad.csv` adıyla ekle.
3. Çağlar'ın doğrulama çıktısıyla eksik/hatalı dosyaları ve tutmayan ad yazımlarını takip et, sahiplerine haber ver.
4. **İş yükü dengesizliği:** 4 kişilik gruplarda herkes 30 karar yapıyor (5 kişilik gruplarda 24, ortalama ~71 atıf). Grup 2'de Ali Doğan Pekdaş toplam 122 atıfla en yüklü kişi. Grup 2 kendi içinde değiş tokuş yaparsa `anotasyon_dagilimi.csv`'yi güncelle.
5. Hocaya hâlâ sorulacaklar: veri sürümü (v1 vs v2), anotasyonların resmi teslim yolu ve formatı (isimle teslim kabul mü?), Grup 5'in dönemleri ne zaman hazır, 13–14. hafta ara teslim tarihleri.

### C. Sunum (18 Aralık, 10 dk)
- Şablon: başlık → RQ1 → veri + gold örneklem tasarımı (300 karar, 2 dal × 3 dönem × 50) → kappa (Çağlar) → precision/recall + hatalar (Kutlu) → kapsam + veri hataları (Erol) → top-50 duyarlılığı (Kerem) → 29 Aralık planı.
- Her slaytta: **dal, dönem, n** ve **baseline/null** görünür olsun (notun %30'u).
- Kapanış slaytı "29 Aralık'a kadar": çakışmaların tamamen çözülmesi, recall'un tüm sınıf verisiyle kesinleşmesi, hata enjeksiyonunun gerçek hata oranıyla tekrarı, veri hataları raporunun hocaya gönderilmesi, 2 sayfalık yöntem+bulgular metni.
- Notlama: araştırma sorusuna cevap %40 → her bölüm bir cümlelik **cevapla** bitsin ("Ağ ceza davalarında güvenilir: precision X").

### D. Final (29 Aralık) için şimdiden
Figür/tablo listesini tut (2–4 figür + 1–2 tablo). Aday: (1) precision/recall forest plot, (2) kapsam ısı haritası, (3) top-50 sağlamlık eğrisi, tablo: kappa + hata türleri. 2 sayfalık metnin iskeletini (Methods / Results) şimdiden aç, herkes kendi paragrafını yazsın.

### Senin de 24 anotasyonun var — 16 Aralık'a kadar bitir.
