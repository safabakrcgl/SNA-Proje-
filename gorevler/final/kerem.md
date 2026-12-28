# Grup 3 final görevi: Kerem Adalı

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Bu dosya yalnızca kalan işleri anlatır. Projenin tam anlatımı: `gorevler/kerem.md` (oradaki 18 Aralık takvimi geçti).

## Yapay zeka asistanına not
Öğrenciyle Türkçe konuş. Önce bu dosyayı, sonra `README.md`'yi oku. Yollar `grup3/` klasörüne göredir.

- **Proje:** Yargıtay kararları ile kanun maddeleri arasındaki atıf ağı. Grup 3'ün sorusu (RQ1): *How reliably does the system identify statute articles in court decisions, and how sensitive are network rankings to extraction errors?*
- **Hakemlik kararını öğrenci verir.** Sen etiket önerme. Karar metinleri yalnızca ders içinde kullanılabilir: hakem formunu ve karar metnini yapay zekaya veya internete yükletme.
- Ham veriyi ve sonuç CSV'lerini elle değiştirme, sonuçlar koddan üretilir. `SEED = 2026`.
- Yalnızca bu dosyada öğrenciye verilen dosyalara dokun.
- Her sayıda dal (criminal/civil), dönem ve n yazsın. Karşılaştırmalarda baseline veya null olsun.
- Emin olmadığın sayıyı uydurma, `outputs/` içindeki tablodan oku.

**Notlandırma:** soruya cevap %40, doğru yöntem ve null/baseline %30, tekrarlanabilir notebook %20, anlaşılırlık %10.

## 1. Hakemlik: 11 satır
İki değerlendirici bu satırlarda anlaşamadı. Sen üçüncü gözsün, bu kararların hiçbirini daha önce etiketlemedin.

1. `git pull` yap, `outputs/private/hakem/hakem_Kerem_Adali.html` dosyasını bilgisayarda tarayıcıyla aç. Karar metni içinde.
2. Metni oku, her satır için seçim yap:
   - "Sistemin bulduğu atıf": `correct`, `wrong_law`, `wrong_article` veya `not_statute`.
   - "Kaçırılmış atıf": metinde varsa ve sistem bulmamışsa `confirmed`, değilse `rejected`.
3. `wrong_law` veya `wrong_article` seçersen doğru kanun ve maddeyi nota yaz.
4. "CSV indir"e bas, inen `hakem_Kerem_Adali.csv` dosyasını Safa'ya özelden gönder. **GitHub'a koyma.**

Grup kuralları: AİHS gibi sözleşmeler `not_statute`. Metinde madde numarası olmadan yalnızca kanun geçiyorsa bu da geçerli bir atıftır, `confirmed` olabilir (01 notebook'undaki kural). Form "sistem bunu zaten bulmuş" diyorsa atıf kaçırılmamıştır: `rejected`. Kararsız kalırsan tahmin etme, nota yaz ve Safa'ya söyle.

Kararların (parantez: satır sayısı, yoksa 1):
- `YRG_11CD_2008_18136_2010_4222` (3)
- `YRG_20HD_2009_7831_2009_10013` (2)
- `YRG_7CD_2008_17350_2010_11682` (2)
- `YRG_7CD_2012_19681_2013_9837` (2)
- `YRG_14HD_2007_9620_2007_10773`
- `YRG_5HD_2018_12819_2019_11063`

## 2. Notebook'lar: 07 ve 08
- [x] 08'in yeni hali GitHub'da: oranlar 03'ten dal bazında okunuyor (`outputs/08_measured_error.csv`).
- [ ] Hata oranını 03'ten okurken strict mi lenient mi kullandığını yaz. Hakemlik öncesi toplam kaçırma oranı: strict %16,1, lenient %12,4.
- [ ] Kutluay 03'ü push edince 08'i yeniden çalıştır. `07`'yi hakemlik etkilemez, temiz kernel ile bir kez çalıştırıp aynı sonucu verdiğini gör.
- [x] Slayt notundaki "%10 varsayım" cümlesi güncellendi.
- [ ] `outputs/07_*`, `outputs/08_*`, `docs/07_kerem_slayt.md` ve notebook'larını push et, Safa'ya haber ver.

## 3. Metin paragrafı (İngilizce, yaklaşık 200 kelime)
- Yöntem: en az 10 kararda geçen maddeler, 55 kalıp madde çıkarıldı, degree/strength/PageRank ile top-50, madde ve kanun düzeyi, silme ve kaydırma hataları, dereceyi koruyan null (100 tekrar).
- Ölçülen oranlarla (strict, ikisi birlikte): ilk 50'de ceza 48, hukuk 41 madde kalıyor; null 37 ve 34. Taslağın hazır: `docs/08_kerem_final_EN.md`. Hakemlikten sonra `[UPDATE]` sayılarını yenile.
- En büyük etki kalıp maddelerden geliyor: çıkarılmazsa ceza top-50'sinde yalnızca 11 madde ortak kalıyor, hukukta 36.
- Sınır: eklenen hatalar rastgele. Gerçek hatalar sistematikse etki daha büyük olabilir.

**Şekil 3 sende:** `outputs/08_fig_measured_error.png`. `outputs/07_fig_top50.png` yer kalırsa Şekil 4 olur.

## 4. Sunum: yaklaşık 2:15
- [ ] Sıralamalar, kalıp maddelerin etkisi ve hata deneyi. Ana mesaj: ceza sıralaması çıkarım hatasına dayanıklı, hukuk daha kırılgan. Yeni sonuç farklı çıkarsa mesajı değiştir.
- [ ] Çalış: null model neyi koruyor, neyi karıştırıyor? Gerçek hata oranını kullanmak sonucu nasıl değiştirdi?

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
