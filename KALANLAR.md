# Grup 3: final için kalanlar

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Son güncelleme: 29 Aralık sabahı.

## Hakemlik bitti

58 satırın hepsine karar verildi, sunum, rehber ve rapor son sayılarla yenilendi. Bir karar değişirse `.venv/bin/python src/finalize.py` her şeyi yeniden üretir (yaklaşık 7 dakika).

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
| 8 notebook | Hazır, son sayılarla çalıştırıldı |
| 2 sayfa yöntem ve bulgular, 2 tablo, 3 şekil | Hazır: `sunum_final/Group3_Final_Report.pdf` |
| 10 dakikalık sunum | Hazır: `sunum_final/Group3_Final_Presentation.pptx` ve `.pdf` |
| Final ZIP'i | Üretildi: `../CSE4081SNA_F26_ProjectFinalPresentation_group3.zip`. Adı ve içeriği doğrulanacak |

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

## Son sayılar (58/58 hakem kararı)

300 karar, 884 atıf, 2006-2025, iki dal birlikte.

- Kappa: 0,76 (ceza 0,63, hukuk 0,83).
- Precision: %94,0. Recall: strict %84,9, lenient %88,3.
- Ölçülen hatalarla PageRank ilk 50'de kalan: ceza 48, hukuk 42 (null model 37 ve 34).
