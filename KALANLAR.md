# Grup 3: final için kalanlar

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Son güncelleme: 28 Aralık gecesi.

## Sabah: Erol'un 11 satırı

Hakemlikte 58 satırın 47'si bitti. Kalan 11 satır Erol'da.

1. Erol'un dosyasını `hakem_Erol_Kahyaoglu.csv` adıyla veri köküne (`grup3` klasörünün bir üstüne) koy.
2. Önce kontrol et, bu adım hiçbir şeyi değiştirmez: `.venv/bin/python src/finalize.py --check`
3. Sonra her şeyi yenile, yaklaşık 7 dakika sürer: `.venv/bin/python src/finalize.py`
4. Sunuma ve rapora bir kez göz at, commit et.

Komut kararları işler, 01-04 ve 08'i çalıştırır, sunumu, kişi kişi rehberi, raporu ve teslim ZIP'ini yeniler. "Preliminary" notları kendiliğinden kalkar.

**Erol'un dikkat etmesi gereken 3 satır:** `YRG_13CD_2011_6715_2012_6702` için 5237:66 ve 5237:67, `YRG_3CD_2015_15701_2015_29550` için 5237:87. Sistem bu maddeleri aynı kararda zaten bulmuş, iki değerlendirici de `correct` demiş. Kurala göre bunlar eksik atıf sayılmaz (`rejected`). `confirmed` yazılırsa komut durur ve sorar.

**Yetişmezse** sunum şu haliyle de kullanılabilir. 11 satırın beklediği slaytlarda yazıyor.

## Kim ne sunacak?

Slayt slayt anlatım: `sunum_final/Kim_Ne_Sunacak.pdf`

| Kişi | Slaytlar | Süre |
|---|---|---|
| Safa | 1-2, 14-15 | 1:35 |
| Çağlar | 3-4 | 1:45 |
| Kutluay | 5-7 | 2:05 |
| Erol | 8-9 | 1:45 |
| Kerem | 10-13 | 2:30 |

Toplam 9:40.

## Teslim edilecekler

| İş | Durum |
|---|---|
| 1 sayfalık analiz planı | Hazır: `output/pdf/00_analysis_plan.pdf` |
| 8 notebook | Hazır. 01-04 ve 08 sabah bir kez daha çalışacak |
| 2 sayfa yöntem ve bulgular, 2 tablo, 3 şekil | Hazır: `sunum_final/Group3_Final_Report.pdf` |
| 10 dakikalık sunum | Hazır: `sunum_final/Group3_Final_Presentation.pptx` ve `.pdf` |
| Final ZIP'i | Sabah komutu üretir, adı ve içeriği doğrulanacak |

## Safa'nın yapacakları

- [ ] Final paketinin adını, içeriğini ve teslim yolunu hocanın duyurusundan doğrula.
- [ ] 24 kararlık bireysel anotasyonların nasıl teslim edileceğini doğrula.
- [ ] 19 maddelik veri hataları raporunu hocaya gönder: `docs/06_data_issues.md`. Gönderdiysen işaretle.
- [ ] Yapay zeka önerisi kullanıp kullanmadıklarını diğer üyelere sor. Slayt 3'te ve raporda "some labels and third reviews used AI suggestions" yazıyor.
- [ ] PPTX dosyasını PowerPoint'te bir kez aç.
- [ ] Beş kişi birlikte en az bir prova yapsın.

## Netleşmeyen iki hakem kararı (Kerem)

Şimdilik Kerem'in yazdığı gibi işlendi.

- `YRG_7CD_2012_19681_2013_9837`, kanun 1163: `rejected`. Benzer maddesiz satırlar (2863, 5311, 5607) `confirmed` olmuş.
- `YRG_11CD_2008_18136_2010_4222`, 5252: hem `wrong_article` hem eksik atıf (5252:9) sayılmış. Strict recall'da iki kez geçiyor.

## Güncel sayılar (ön sonuç, 47/58 hakem kararı)

300 karar, 884 atıf, 2006-2025, iki dal birlikte.

- Kappa: 0,76 (ceza 0,63, hukuk 0,83). Hakemlikle değişmez.
- Precision: strict %93,9, lenient %94,2. Recall: strict %84,6, lenient %88,1.
- Ölçülen hatalarla PageRank ilk 50'de kalan: ceza 48, hukuk 42 (null model 37 ve 34).
