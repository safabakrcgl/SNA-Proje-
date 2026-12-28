# Grup 3 final görevi: Umut Çağlar Çelik

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Bu dosya yalnızca kalan işleri anlatır. Projenin tam anlatımı: `gorevler/caglar.md` (oradaki 18 Aralık takvimi geçti).

## Yapay zeka asistanına not
Öğrenciyle Türkçe konuş. Önce bu dosyayı, sonra `README.md`'yi oku. Yollar `grup3/` klasörüne göredir.

- **Proje:** Yargıtay kararları ile kanun maddeleri arasındaki atıf ağı. Grup 3'ün sorusu (RQ1): *How reliably does the system identify statute articles in court decisions, and how sensitive are network rankings to extraction errors?*
- **Hakemlik kararını öğrenci verir.** Sen etiket önerme. Karar metinleri yalnızca ders içinde kullanılabilir: hakem formunu ve karar metnini yapay zekaya veya internete yükletme.
- Ham veriyi ve sonuç CSV'lerini elle değiştirme, sonuçlar koddan üretilir. `SEED = 2026`.
- Yalnızca bu dosyada öğrenciye verilen dosyalara dokun.
- Her sayıda dal (criminal/civil), dönem ve n yazsın. Karşılaştırmalarda baseline veya null olsun.
- Emin olmadığın sayıyı uydurma, `outputs/` içindeki tablodan oku.

**Notlandırma:** soruya cevap %40, doğru yöntem ve null/baseline %30, tekrarlanabilir notebook %20, anlaşılırlık %10.

## 1. Hakemlik: 12 satır
İki değerlendirici bu satırlarda anlaşamadı. Sen üçüncü gözsün, bu kararların hiçbirini daha önce etiketlemedin.

1. `git pull` yap, `outputs/private/hakem/hakem_Umut_Caglar_Celik.html` dosyasını bilgisayarda tarayıcıyla aç. Karar metni içinde.
2. Metni oku, her satır için seçim yap:
   - "Sistemin bulduğu atıf": `correct`, `wrong_law`, `wrong_article` veya `not_statute`.
   - "Kaçırılmış atıf": metinde varsa ve sistem bulmamışsa `confirmed`, değilse `rejected`.
3. `wrong_law` veya `wrong_article` seçersen doğru kanun ve maddeyi nota yaz.
4. "CSV indir"e bas, inen `hakem_Umut_Caglar_Celik.csv` dosyasını Safa'ya özelden gönder. **GitHub'a koyma.**

Grup kuralları: AİHS gibi sözleşmeler `not_statute`. Metinde madde numarası olmadan yalnızca kanun geçiyorsa bu da geçerli bir atıftır, `confirmed` olabilir (01 notebook'undaki kural). Form "sistem bunu zaten bulmuş" diyorsa atıf kaçırılmamıştır: `rejected`. Kararsız kalırsan tahmin etme, nota yaz ve Safa'ya söyle.

Kararların (parantez: satır sayısı, yoksa 1):
- `YRG_1CD_2015_5202_2017_73` (3)
- `YRG_19CD_2017_4050_2017_11320` (2)
- `YRG_12HD_2024_2560_2024_7559`
- `YRG_12CD_2013_26951_2014_5668`
- `YRG_12HD_2021_1118_2021_5562`
- `YRG_18HD_2014_10262_2014_11573`
- `YRG_2CD_2023_8548_2023_9723`
- `YRG_5HD_2021_11841_2021_13510`
- `YRG_6CD_2021_12890_2021_12316`

## 2. Notebook'lar: 01 ve 02
- [ ] Safa'nın push'undan sonra `git pull` yap. 23 öğrencinin dosyası `annotations/` içinde olmalı.
- [ ] Safa'dan gelen birleşik çizelgeyi `outputs/private/01_conflicts_to_review.csv` olarak koy.
- [ ] **01'e maddesiz atıfları `rejected` yapan bir kural ekleme.** İki değerlendiricinin de bulduğu 85 eksik atıfın hepsi (8'i maddesiz) `confirmed` kalmalı. Eklediysen yalnızca o değişikliği geri al.
- [ ] `01_merge_annotations.ipynb`'yi çalıştır. Kontrol: 58 `verdict_final` dolu, 300 karar, 884 atıf.
- [ ] `02_kappa.ipynb`'yi çalıştır. **Kappa değişmemeli**, çünkü ilk iki etiketi kullanır: genel 0,76, ceza 0,63, hukuk 0,83. Değişirse dur ve Safa'ya haber ver.
- [ ] `outputs/01_*`, `outputs/02_*` ve `docs/02_caglar_slayt.md` dosyalarını push et, Kutluay'a haber ver.

## 3. Metin paragrafı (İngilizce, yaklaşık 150 kelime)
İki bağımsız değerlendirme, üçüncü hakem, Cohen's kappa (%95 GA, karar bazında bootstrap, 1000 tekrar), kaçırılan atıflarda Jaccard.
- Ham uyum %97, şansla beklenen %89, kappa 0,76 [0,63; 0,87] (884 atıf, 270 karar, 2006-2025).
- Eksik atıf listelerinde Jaccard 0,67, rastgele eşlemede 0,00.
- Yaz: 30 kararda sistem hiç atıf çıkarmadı, bunlar kappaya girmez. Ceza aralığı geniş [0,36; 0,86].

**Tablo 1 sende:** genel, ceza ve hukuk için n, ham uyum, beklenen uyum, kappa ve GA. Kaynak: `outputs/02_kappa.csv`.

## 4. Sunum: yaklaşık 1:45
- [ ] Değerlendirme süreci ve uyum. Hakemlikte kaç satırın nasıl çözüldüğünü bir cümleyle söyle.
- [ ] Çalış: ham uyum %97 iken ceza kappası neden 0,63? (Etiketlerin çoğu `correct`, şansla beklenen uyum yüksek.)

**Slaytların ve İngilizce konuşman:** `sunum_final/Group3_Final_Presentation.pdf` ve `sunum_final/speech_EN.md`. Süreler oradaki tabloda.

## Ortak sıra
| Adım | Kim | Neyi bekler |
|---|---|---|
| Hakemlik | Herkes | - |
| Kararları tek çizelgede birleştirme | Safa | Beş hakem CSV'si |
| 01, 02 | Çağlar | Birleşik çizelge ve Safa'nın push'u |
| 03, 04 | Kutluay | 01'in çıktıları |
| 08 | Kerem | 03'ün tablosu |
| Metin ve slaytlara son sayılar | Safa | Hepsi |

Paragrafını beklemeden yaz, değişebilecek sayıları `[UPDATE]` ile işaretle. Hakemlik yetişmezse sayılar "preliminary, 58 disagreements not adjudicated" notuyla sunulur.

**Git:** önce `git pull`, sonra yalnızca kendi dosyalarını tek tek `git add` et. `git add .` kullanma.

**Ortam:** Python 3.12, `pip install -r requirements.txt`. Notebook'u `notebooks/` klasöründen, `G3_MODE=REAL` ile ve "Restart & Run All" yaparak çalıştır.

**Yapay zeka beyanı:** 24 kararını etiketlerken yapay zekadan destek aldıysan Safa'ya söyle. Yöntem bölümüne tek bir ortak cümle yazılacak.
