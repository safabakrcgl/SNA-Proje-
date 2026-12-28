# CSE4081 veri seti v1: bulunan veri hataları (Grup 3)

Hazırlayan: Grup 3 (RQ1, veri kalitesi). Bu dosya `notebooks/06_data_issues.ipynb` tarafından üretilir; elle düzenlemeyin.
Tüm sayılar veri setinin kendisinden koddan hesaplandı. Örnek kimlikler `decision_id` (veya ilgili katalog kimliği).

**Özet:** 19 sorun (3 yüksek, 8 orta, 8 düşük önem). 15/15 tutarlılık kontrolü geçti.

Önem: **Yüksek** = ağ veya zaman analizini doğrudan bozar; **Orta** = belli kanun/madde veya alt kümeleri bozar; **Düşük** = belgeleme veya küçük etki.

## Sorunlar

### I01. [Yüksek] T1_decisions.csv

- **Ne:** date_conflict == 1 olan kararlarda karar_year_clean yine de (çelişkili) decision_date'ten alınmış; kimlikteki karar yılıyla uyuşmuyor. 57 kararda karar tarihi esas yılından bile önce (imkânsız). 2006 öncesi görünen 45 Yargıtay kararının 9'u bu yüzden.
- **Kaç satır:** 167
- **Örnek:** YRG_10CD_2017_3685_2018_9459; YRG_10HD_2009_13953_2010_1042; YRG_10HD_2009_16831_2010_461
- **Önerilen düzeltme:** date_conflict == 1 ise karar_year_clean = kimlikteki/başlıktaki karar yılı (karar_year); year_source = 'id'.

### I02. [Yüksek] T1_decisions.csv / T2_references.csv

- **Ne:** 2025 kararlarında atıf oranı çöküyor: ceza %62 (2024) → %1.8 (2025, n=737), hukuk %17 (n=48). Metinler kısa değil (ceza 2025 medyan 1876 karakter). Gold örneklemde 2025 kararı yok, metinden doğrulanamadı — kontrol edilmeli.
- **Kaç satır:** 764
- **Örnek:** YRG_10CD_2023_15999_2025_728; YRG_10CD_2023_16006_2025_719; YRG_10CD_2023_17426_2025_4914
- **Önerilen düzeltme:** 2025 karar metinlerinin biçimini kontrol et (ör. yeni şablon, 'sayılı Kanun' yazımı); ayrıştırıcıyı bu metinlerde tekrar çalıştır.

### I03. [Yüksek] T2_references.csv

- **Ne:** 1–2 haneli kanun numarası (49 farklı 'kanun'): fıkra/madde numarası (ör. 'TCK 53/1-2-3' → kanun 53), para tutarı (ör. harç tutarı) veya tarifelerin madde numarası kanun sanılmış. law_resolved_from: {'context': 519, 'inferred': 129, 'number': 27}.
- **Kaç satır:** 675
- **Örnek:** YRG_10CD_2015_3165_2019_7862; YRG_10CD_2016_5_2020_2755; YRG_10CD_2017_1130_2019_9269
- **Önerilen düzeltme:** Kanun no < 3 hane ise reddet ya da en yakın kanun göstergesine (TCK/CMK…) ata; T3/T4'ten bu kimlikleri çıkar.

### I04. [Orta] T1_decisions.csv

- **Ne:** header_id_conflict == 1: kimlikteki esas/karar numarası başlıktaki sütunlarla farklı (esas_year 45, esas_no 173, karar_no 113 satır). Hangisinin doğru olduğu belgelenmemiş; aynı karar iki farklı kimlikle tekrar ediyor olabilir.
- **Kaç satır:** 178
- **Örnek:** YRG_12HD_2006_13742_2006_16616; YRG_12HD_2008_25006_2009_4860; YRG_12HD_2008_25143_2009_4888
- **Önerilen düzeltme:** Kaynak başlığı esas al, kimliği yeniden üret ya da hangisinin kanonik olduğunu DATA_CARD'a yaz.

### I05. [Orta] coverage_chamber_year.csv

- **Ne:** 2025 dışında ≥30 kararı olup hiç atıf içermeyen daire-yıllar: 17HD 2021 (357), 19HD 2020 (86), 6HD 2017 (59), 7HD 2017 (55). Kısa usul kararları olabilir (ör. 17HD 2021 medyan 639 karakter) — kontrol edilmeli.
- **Kaç satır:** 557
- **Örnek:** YRG_17HD_2019_3010_2021_3477; YRG_17HD_2019_3798_2021_3506; YRG_17HD_2019_4788_2021_3635
- **Önerilen düzeltme:** Bu daire-yılların metin türünü (usul/gönderme kararı mı) belgele; gerekirse kapsam dışı işaretle.

### I06. [Orta] T2_references.csv

- **Ne:** 5–6 haneli 'kanun' numarası: Resmî Gazete sayısı, vekaletname/karar sayısı veya tüzük atfı kanun sanılmış (ör. 28344, 23955, 412059).
- **Kaç satır:** 25
- **Örnek:** YRG_10CD_2003_8030_2004_752; YRG_11HD_2009_1318_2010_12346; YRG_13CD_2014_2233_2015_2282
- **Önerilen düzeltme:** 'sayılı Resmî Gazete', 'vekaletname', 'Tüzük' bağlamındaki sayıları kanun olarak alma.

### I07. [Orta] T2_references.csv

- **Ne:** Madde numarası kanunun madde sayısını aşıyor (5237>345: 65, 5271>334: 43, 6098>649: 4, 6100>452: 66, 765>592: 8, 818>544: 3). 110 satırda 'madde' aslında değiştiren kanunun numarası (ör. 5237:5560, 5271:1412, 6100:6217). Kalanların çoğu eski kanun (765/1412/1086) maddelerinin yeni kanuna atanması (ör. 2008 kararında 5237:522).
- **Kaç satır:** 189
- **Örnek:** YRG_10CD_2020_18512_2023_1892; YRG_10CD_2022_14775_2023_2448; YRG_10HD_2012_1851_2012_4256
- **Önerilen düzeltme:** Madde no > kanunun madde sayısı ise reddet; 'X sayılı Kanunla değişik' kalıbındaki X'i madde olarak alma; karar yılına göre eski/yeni kanun seçimini uygula.

### I08. [Orta] T2_references.csv

- **Ne:** Anakronizm bayraklı 949 satır hâlâ düzeltilmemiş: hepsi ['6100'] (2005–2010 kararları). 6100 (HMK) 2011'de yayımlandı; bu kararlarda büyük olasılıkla 1086 (HUMK) veya 2004 (İİK) kastediliyor.
- **Kaç satır:** 949
- **Örnek:** YRG_10HD_2006_14540_2007_2519; YRG_10HD_2008_14592_2010_2328; YRG_10HD_2008_15914_2010_1240
- **Önerilen düzeltme:** R_HUMK_APPEAL / R_IIK_366 kurallarını bu satırlara da uygula veya madde no eşlemesiyle 1086'ya taşı.

### I09. [Orta] T2_references.csv

- **Ne:** anachronism sütunu yalnızca ['6100'] için hesaplanmış, diğer satırlarda boş. Yayımından önceki yıllarda verilmiş kararlarda atıf: 6102: 9, 6098: 6, 5237: 5, 5271: 3, 4721: 2. Bir kısmı yanlış karar_year_clean'den (bkz. date_conflict sorunu) kaynaklanıyor.
- **Kaç satır:** 25
- **Örnek:** YRG_11CD_2012_9499_2013_14479; YRG_12HD_2009_14582_2009_22693; YRG_12HD_2009_6383_2009_14333
- **Önerilen düzeltme:** Anakronizmi tüm kanunlar için yayım/yürürlük tarihine göre hesapla (T3'teki boş in_force_date doldurulmalı).

### I10. [Orta] T3_laws.csv

- **Ne:** Kanun kataloğunda kanun olmayan kimlikler (1–2 veya 5+ haneli; ayrıştırma hatalarından geliyor). Ayrıca 1,033 kanunun tamamında name, abbreviation, in_force_date boş.
- **Kaç satır:** 64
- **Örnek:** 1; 13; 17
- **Önerilen düzeltme:** Hatalı kimlikleri katalogdan çıkar; en az ağda geçen kanunların adını/yürürlük tarihini doldur.

### I11. [Orta] T2_references.csv (gold)

- **Ne:** Ön sonuç (1768 etiketli atıf, 23 anotatör): yanlış kanun hataları tekrar eden çiftlerde toplanıyor: 5311→2004 (18), 6545→5607 (6), 4721→818 (6), 5237→5271 (4), 6183→492 (3), 914→5237 (3), 90→5237 (2), 5271→5237 (2), UNK→2797 (2), 6762→6098 (2), 2949→2797 (2), 6723→2797 (2), 1402→5271 (1), 6644→2797 (1). Kanun kısaltmasından (abbreviation) çözülen atıflarda yanlış kanun oranı 6/356.
- **Kaç satır:** 54
- **Örnek:** YRG_12HD_2024_2560_2024_7559; YRG_12HD_2024_4730_2024_9524; YRG_12HD_2022_1720_2022_9136
- **Önerilen düzeltme:** Tüm anotasyonlar gelince (Kutlu, 04) kesinleştirilecek; tekrar eden çiftler için kural ekle.

### I12. [Düşük] README.txt / DATA_CARD.md

- **Ne:** Atıflı karar sayısı üç yerde farklı: 58,513 (README; Yargıtay dışı 404 kayıt dahil T2'deki tüm kararlar), 58,159 (DATA_CARD; yalnız Yargıtay), 54,865 (duyuru; en az bir madde kenarı olan Yargıtay kararı — kanun-düzeyi atıflar hariç). Ayrıca klasör/manifest 'v1', duyuru 'v2' diyor.
- **Kaç satır:** 3,648
- **Örnek:** —
- **Önerilen düzeltme:** README'de üç sayıyı tanımlarıyla birlikte ver; sürüm adını tekleştir.

### I13. [Düşük] T4_articles.csv

- **Ne:** n_decisions Yargıtay dışı kayıtları da sayıyor; Yargıtay kenar listesinden sayılan karar sayısıyla uyuşmayan madde sayısı. ≥10 karar filtresi T4'ten uygulanırsa sınırdaki maddeler yanlış tarafa düşebilir.
- **Kaç satır:** 391
- **Örnek:** 1086:414; 1111:35; 1136:34
- **Önerilen düzeltme:** n_decisions'ı yalnız Yargıtay kenarlarından hesapla ya da ayrı sütun (n_decisions_yargitay) ekle.

### I14. [Düşük] T1_decisions.csv

- **Ne:** decision_id standart biçimde değil (YRG_daire_esasyıl_esasno_kararyıl_kararno). Yargıtay: 2 (eksik esas no '-'); kalanı Yargıtay dışı kurumlar ama 'YRG_' önekli.
- **Kaç satır:** 32
- **Örnek:** YRG_12HD_2013_-_2013_28159; YRG_20462152; YRG_20462661
- **Önerilen düzeltme:** Eksik numara için açık bir yer tutucu kullan; Yargıtay dışı kayıtlara farklı önek ver.

### I15. [Düşük] T1_decisions.csv

- **Ne:** Aynı metin (text_sha256) birden fazla kayıtta: 14 metin, 43 kayıt; bunların 35 tanesi Yargıtay (medyan 734 karakter, en kısası 164). Aynı metin farklı dairelerde, hatta Yargıtay ve Yargıtay dışı kurumlarda tekrar ediyor.
- **Kaç satır:** 43
- **Örnek:** YRG_X_2019_1388_2019_1180; YRG_2CD_2019_1436_2019_5407; YRG_2_2016_15144_2020_673
- **Önerilen düzeltme:** Kısa/şablon metinleri işaretle (ör. is_stub); gerçek mükerrerleri tekilleştir.

### I16. [Düşük] T1_decisions.csv

- **Ne:** n_articles kanun-düzeyi (maddesiz) atıfları da sayıyor: n_articles > 0 olduğu halde ağda hiç kenarı olmayan Yargıtay kararları.
- **Kaç satır:** 3,294
- **Örnek:** YRG_10CD_2012_5107_2014_2961; YRG_10CD_2016_2274_2017_5820; YRG_10CD_2017_463_2018_3403
- **Önerilen düzeltme:** Sütun açıklamasını düzelt ya da n_articles_edges sütunu ekle.

### I17. [Düşük] T2_references.csv

- **Ne:** law_resolved_from == 'inferred': kanun metinde ayrı sayı olarak geçmiyor, tahmin edilmiş (DATA_CARD ile tutarlı).
- **Kaç satır:** 2,128
- **Örnek:** YRG_10CD_2012_28171_2017_1205; YRG_10CD_2018_1970_2023_5259; YRG_10CD_2019_9406_2022_5924
- **Önerilen düzeltme:** Bu satırları gold'da ayrıca ölç; düşük kesinlikteyse ağdan çıkarma seçeneği sun.

### I18. [Düşük] T2_references.csv

- **Ne:** article_id boş (çözümlenemeyen atıf; DATA_CARD ile tutarlı).
- **Kaç satır:** 104
- **Örnek:** YRG_10HD_2013_13159_2014_5409; YRG_10HD_2013_20643_2013_20994; YRG_10HD_2013_3883_2013_19293
- **Önerilen düzeltme:** Çalışma kitabındaki listeyi zip'e ekle.

### I19. [Düşük] T5_chambers.csv

- **Ne:** Yargıtay olmayan mahkemeler daire kataloğunda branch='civil' ile duruyor (İstanbul BAM 37. HD, İstanbul Anadolu FSHHM); Danıştay daireleri de aynı katalogda.
- **Kaç satır:** 2
- **Örnek:** 37HD; HD
- **Önerilen düzeltme:** T5'e is_yargitay sütunu ekle ya da Yargıtay dışı daireleri ayır.

## Geçen tutarlılık kontrolleri

| Kontrol | Beklenen | Gözlenen | Sonuç |
|---|---|---|---|
| T1 kayıt sayısı (README 99,728) | 99,728 | 99,728 | ✓ |
| Yargıtay kararı (README 99,324) | 99,324 | 99,324 | ✓ |
| Atıflı kayıt, tüm mahkemeler (README 58,513) | 58,513 | 58,513 | ✓ |
| Atıflı Yargıtay kararı (DATA_CARD 58,159) | 58,159 | 58,159 | ✓ |
| Kenarı olan karar (duyuru 54,865) | 54,865 | 54,865 | ✓ |
| Kenar sayısı (202,740) | 202,740 | 202,740 | ✓ |
| n_mentions toplamı (210,998) | 210,998 | 210,998 | ✓ |
| Kenar ↔ T2 (karar, madde) çiftleri birebir | 0 | 0 | ✓ |
| Kenar n_mentions = T2 atıf sayısı | 0 | 0 | ✓ |
| Kanun-düzeyi: law_level_mentions toplamı = T2 is_law_level_only | 12,336 | 12,336 | ✓ |
| Kenarlarda tekrar eden (karar, madde) yok | 0 | 0 | ✓ |
| T4 n_decisions = tüm kayıtların kenarları (Yargıtay + dışı) | 0 | 0 | ✓ |
| Kimlikteki daire = chamber_code | 0 | 0 | ✓ |
| decision_id tekil | 0 | 0 | ✓ |
| Yargıtay kararında year_source == 'none' yok | 0 | 0 | ✓ |

## Notlar

- Kanun madde sayıları (madde sınırı kontrolü) resmi metinden alındı; ek ve geçici maddeler veride ayrı (`E`/`G`) kodlandığı için hariç.
- Gold anotasyondan gelen sistematik hatalar ön sonuçtur; tüm sınıfın anotasyonları birleştirilince güncellenecek.
- Ham metinli örnekler grup içinde `outputs/private/06_issue_examples.csv` dosyasında; karar metni bu rapora konmadı.
