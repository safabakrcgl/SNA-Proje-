# Grup 3: final için kalanlar

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Son güncelleme: 28 Aralık akşamı.

## Kim ne yapıyor
| Kişi | Hakemlik | Notebook | Metin | Sunum |
|---|---|---|---|---|
| Safa | 12 satır | birleştirme, push, ZIP | giriş, sonuç, birleştirme | 1:30 |
| Çağlar | 12 satır | 01, 02 | uyum, Tablo 1 | 1:45 |
| Kutluay | 12 satır | 03, 04 | precision/recall, Şekil 1, Tablo 2 | 2:00 |
| Erol | 11 satır | 05, 06 | kapsam ve veri hataları, Şekil 2 | 1:45 |
| Kerem | 11 satır | 07, 08 | ağ duyarlılığı, Şekil 3 | 2:15 |

Konuşma toplamı 9:15, geçişlere 45 saniye kalıyor.

## Bugün, sırayla

### 1. Hakemlik (beş kişi) - SÜRÜYOR
Kişisel görev dosyaları: `gorevler/final/`. Hakem formları: `outputs/private/hakem/` (GitHub'da, herkes yalnızca kendi formunu doldurur).

- [ ] 58 uyuşmazlığa üçüncü göz bakacak. Birleşik çizelgeye henüz karar girilmedi, beş kişinin CSV'si bekleniyor.
  - 24 satır etiket farkı: `correct`, `wrong_law`, `wrong_article` veya `not_statute` yazılacak.
  - 34 satır olası eksik atıf: `confirmed` veya `rejected` yazılacak.
- [ ] Kimse kendi incelediği karara hakemlik yapmayacak. Dağılım aşağıda.
- [ ] Karar metni okunacak, tahminle doldurulmayacak. Yalnızca `verdict_final` sütunu değişecek.

**Maddesiz atıf kuralı:** Metinde yalnızca kanun geçiyor, madde yazmıyorsa bu geçerli bir atıftır (01 notebook'undaki kural). İki değerlendiricinin de bulduğu 85 eksik atıf (8'i maddesiz) `confirmed` kalır, bunlara hakemlik yapılmaz. 28 Aralık'ta kısa süre yayında kalan "maddesiz atıf sayılmaz" kuralı yanlıştı.

**Hakemlik dağılımı** (parantez: satır sayısı, yoksa 1)

- **Kerem (11, kendisi seçti):** `YRG_11CD_2008_18136_2010_4222` (3), `YRG_20HD_2009_7831_2009_10013` (2), `YRG_7CD_2008_17350_2010_11682` (2), `YRG_7CD_2012_19681_2013_9837` (2), `YRG_14HD_2007_9620_2007_10773`, `YRG_5HD_2018_12819_2019_11063`
- **Safa (12):** `YRG_10HD_2019_6538_2021_3137` (3), `YRG_20HD_2007_7191_2007_8456` (2), `YRG_5HD_2015_5584_2015_18615` (2), `YRG_7CD_2019_4754_2021_11825`, `YRG_15CD_2012_4167_2012_35834`, `YRG_20HD_2013_3154_2013_8600`, `YRG_4CD_2021_17579_2023_25429`, `YRG_6CD_2009_8363_2010_3381`
- **Çağlar (12):** `YRG_1CD_2015_5202_2017_73` (3), `YRG_19CD_2017_4050_2017_11320` (2), `YRG_12HD_2024_2560_2024_7559`, `YRG_12CD_2013_26951_2014_5668`, `YRG_12HD_2021_1118_2021_5562`, `YRG_18HD_2014_10262_2014_11573`, `YRG_2CD_2023_8548_2023_9723`, `YRG_5HD_2021_11841_2021_13510`, `YRG_6CD_2021_12890_2021_12316`
- **Kutluay (12):** `YRG_13CD_2019_10214_2020_1021` (3), `YRG_2CD_2021_8356_2022_4555` (2), `YRG_20HD_2016_1931_2016_4810`, `YRG_5HD_2009_15120_2010_459`, `YRG_12HD_2022_1720_2022_9136`, `YRG_18HD_2016_9322_2016_10610`, `YRG_3CD_2011_38611_2013_7860`, `YRG_5HD_2021_992_2021_1736`, `YRG_7CD_2008_18121_2011_1525`
- **Erol (11):** `YRG_13CD_2011_6715_2012_6702` (2), `YRG_2HD_2006_12904_2007_1171` (2), `YRG_12HD_2009_27998_2010_9567`, `YRG_12HD_2024_4730_2024_9524`, `YRG_12HD_2023_3964_2024_1825`, `YRG_19HD_2016_7269_2016_7953`, `YRG_3CD_2015_15701_2015_29550`, `YRG_5HD_2022_7608_2022_14735`, `YRG_7CD_2017_5196_2017_5225`

Dosya: `outputs/private/01_conflicts_to_review.csv`. Karar metni içerdiği için Git'e ve teslim ZIP'ine girmez.

**Yetişmezse:** mevcut sayılar "preliminary, 58 disagreements not adjudicated" notuyla sunulur. 18 Aralık'ta bunu bitireceğimizi söylemiştik, bitmediğini açıkça belirtmek gerekir.

### 2. Sayıları yenilemek - hakemlikten sonra
- [ ] Eksik Python paketlerini kur: statsmodels, networkx, igraph, nbconvert (Python 3.12).
- [ ] 01-04 notebook'larını yeniden çalıştır. Kappa değişmemeli, precision ve recall değişebilir.
- [ ] 08: Kerem ölçülen oranları 03'ün tablosundan okutuyor (`outputs/08_measured_error.csv`). 03 yenilenince 08 bir kez daha çalışacak.
- [ ] Mümkünse 01-08'in tamamını temiz kernel ile baştan çalıştır (tekrarlanabilirlik notun %20'si).

### 3. Teslim edilecekler
| İş | Durum |
|---|---|
| 1 sayfalık analiz planı | Hazır: `docs/00_analysis_plan.md`, PDF'i `output/pdf/00_analysis_plan.pdf` |
| 8 notebook | Hazır, son çalıştırma bekliyor |
| 2-4 şekil | Adaylar hazır, metin için son seçim yapılmadı |
| 1-2 tablo | Yapılmadı (öneri: kappa + precision/recall, hata türleri) |
| 2 sayfa yöntem ve bulgular, İngilizce | Kerem'in paragrafı hazır (`docs/08_kerem_final_EN.md`), diğerleri bekleniyor |
| 10 dakikalık İngilizce final sunumu | Taslak hazır: `sunum_final/`, hakemlikten sonra yenilenecek |
| Prova metinleri | İngilizcesi hazır: `sunum_final/speech_EN.md`. Türkçesi yok |
| Final ZIP'i | **Yapılmadı** |

Şekil adayları: `outputs/03_fig_pr.png`, `outputs/05_fig_coverage.png`, `outputs/07_fig_top50.png`, `outputs/08_fig_measured_error.png`.

### 4. Sunumda değişecekler
- [x] "Next steps" yerine RQ1'in cevabı kondu.
- [ ] 01-04 ve 08 bitince sunumu yenile: `python sunum_final/build_final.py`.
- [ ] Her sayıda dal, dönem ve n; karşılaştırmalarda baseline veya null.
- [ ] Beş kişinin konuşma sırası ve süresi, birlikte en az bir prova.

## Safa'nın yapacakları
- [ ] 19 maddelik veri hataları raporunu hocaya gönder: `docs/06_data_issues.md`. Gönderildiğine dair kayıt yok; gönderdiysen işaretle.
- [ ] Final paketinin adını, içeriğini ve teslim yolunu hocanın duyurusundan doğrula.
- [ ] Bireysel 24 kararlık anotasyonların nasıl teslim edileceğini doğrula.
- [ ] Yapay zekâ desteği konusunu netleştir: Safa'nın 24 kararındaki etiketler yapay zekâ önerisiyle yapıldı. Diğer üyelere de sor, yöntem bölümüne bir cümle ekle. Kappa "tamamen bağımsız iki insan" diye anlatılmamalı.
- [x] Anotasyonlar, tablolar, formlar ve sunum GitHub'da.

## Hazır olanlar
- 23 kişinin anotasyonu geldi, 300 kararın hepsi iki kişi tarafından incelendi.
- Kappa: 0,76 (ceza 0,63, hukuk 0,83).
- Precision: strict %92,9, lenient %95,4. Recall: strict %83,9, lenient %87,6. **Ön sonuç**, 300 kararlık örneklem, 2006-2025, iki dal birlikte.
- Kapsam, veri hataları ve top-50 analizleri bir kez tamamlandı.

## Yetişmezse ilk bırakılacaklar
1. Türkçe prova metni
2. 05-07'nin yeniden çalıştırılması (hakemlik bu sonuçları etkilemiyor)

Bırakılmaması gerekenler: 2 sayfalık metin, final sunumu, güncel sayılar veya açık "preliminary" notu.
