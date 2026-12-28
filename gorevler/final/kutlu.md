# Grup 3 final görevi: Kutluay Talay

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Bu dosya yalnızca kalan işleri anlatır. Projenin tam anlatımı: `gorevler/kutlu.md` (oradaki 18 Aralık takvimi geçti).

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

1. `git pull` yap, `outputs/private/hakem/hakem_Kutluay_Talay.html` dosyasını bilgisayarda tarayıcıyla aç. Karar metni içinde.
2. Metni oku, her satır için seçim yap:
   - "Sistemin bulduğu atıf": `correct`, `wrong_law`, `wrong_article` veya `not_statute`.
   - "Kaçırılmış atıf": metinde varsa ve sistem bulmamışsa `confirmed`, değilse `rejected`.
3. `wrong_law` veya `wrong_article` seçersen doğru kanun ve maddeyi nota yaz.
4. "CSV indir"e bas, inen `hakem_Kutluay_Talay.csv` dosyasını Safa'ya özelden gönder. **GitHub'a koyma.**

Grup kuralları: AİHS gibi sözleşmeler `not_statute`. Metinde madde numarası olmadan yalnızca kanun geçiyorsa bu da geçerli bir atıftır, `confirmed` olabilir (01 notebook'undaki kural). Form "sistem bunu zaten bulmuş" diyorsa atıf kaçırılmamıştır: `rejected`. Kararsız kalırsan tahmin etme, nota yaz ve Safa'ya söyle.

Kararların (parantez: satır sayısı, yoksa 1):
- `YRG_13CD_2019_10214_2020_1021` (3)
- `YRG_2CD_2021_8356_2022_4555` (2)
- `YRG_20HD_2016_1931_2016_4810`
- `YRG_5HD_2009_15120_2010_459`
- `YRG_12HD_2022_1720_2022_9136`
- `YRG_18HD_2016_9322_2016_10610`
- `YRG_3CD_2011_38611_2013_7860`
- `YRG_5HD_2021_992_2021_1736`
- `YRG_7CD_2008_18121_2011_1525`

## 2. Notebook'lar: 03 ve 04
- [ ] Çağlar'ın 01 çıktıları gelince `git pull` yap.
- [ ] `03_precision_recall.ipynb`, sonra `04_error_classes.ipynb` çalıştır.
- [ ] Eski ve yeni sayıları karşılaştır. Hakemlik öncesi: precision strict %92,9, lenient %95,4; recall strict %83,9, lenient %87,6.
- [ ] 03'ün ürettiği slayt notundaki "Anotasyonların çoğu henüz tek kişiden geliyor" cümlesi artık yanlış: 884 atıfın hepsine iki kişi baktı. Metni notebook içinde düzelt.
- [ ] `outputs/03_*`, `outputs/04_errors.csv`, `docs/03_kutlu_slayt.md` ve notebook'larını push et, Kerem'e haber ver.

## 3. Metin paragrafı (İngilizce, yaklaşık 200 kelime)
- Yöntem: strict ve lenient tanımı, %95 GA (karar bazında bootstrap, 1000 tekrar), ceza/hukuk karşılaştırması ve baseline.
- Bulgular: dal bazında precision ve recall, en sık hata türü. Hakemlik öncesi strict: ceza 95,4 / 85,1, hukuk 88,6 / 81,6.
- Hakemlik öncesi hatalar: 31 `wrong_law`, 8 `wrong_article`, 24 `not_statute`, 119 kaçırılan atıf.
- `p = 0.000` yazma, `p < 0.001` yaz.
- Sınır: kaçırılan atıflar değerlendiricinin dikkatine bağlı, gerçek recall daha düşük olabilir.

**Şekil 1 ve Tablo 2 sende:** `outputs/03_fig_pr.png` ve hata türleri tablosu (`outputs/04_errors.csv`).

## 4. Sunum: yaklaşık 2:00
- [ ] Precision/recall ve hata türleri. Ana mesaj: bulunan atıfların çoğu doğru, asıl sorun kaçırılanlar.
- [ ] Çalış: strict ve lenient farkı nedir? Hakemlikten sonra ne değişti?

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
