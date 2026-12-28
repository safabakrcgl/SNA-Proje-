# Grup 3 final görevi: Safa Bakırcıoğlu

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Bu dosya yalnızca kalan işleri anlatır. Projenin tam anlatımı: `gorevler/safa.md` (oradaki 18 Aralık takvimi geçti).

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

1. `git pull` yap, `outputs/private/hakem/hakem_Safa_Bakircioglu.html` dosyasını bilgisayarda tarayıcıyla aç. Karar metni içinde.
2. Metni oku, her satır için seçim yap:
   - "Sistemin bulduğu atıf": `correct`, `wrong_law`, `wrong_article` veya `not_statute`.
   - "Kaçırılmış atıf": metinde varsa ve sistem bulmamışsa `confirmed`, değilse `rejected`.
3. `wrong_law` veya `wrong_article` seçersen doğru kanun ve maddeyi nota yaz.
4. "CSV indir"e bas, inen `hakem_Safa_Bakircioglu.csv` dosyasını Safa'ya özelden gönder. **GitHub'a koyma.**

Grup kuralları: AİHS gibi sözleşmeler `not_statute`. Metinde madde numarası olmadan yalnızca kanun geçiyorsa bu da geçerli bir atıftır, `confirmed` olabilir (01 notebook'undaki kural). Form "sistem bunu zaten bulmuş" diyorsa atıf kaçırılmamıştır: `rejected`. Kararsız kalırsan tahmin etme, nota yaz ve Safa'ya söyle.

Kararların (parantez: satır sayısı, yoksa 1):
- `YRG_10HD_2019_6538_2021_3137` (3)
- `YRG_20HD_2007_7191_2007_8456` (2)
- `YRG_5HD_2015_5584_2015_18615` (2)
- `YRG_7CD_2019_4754_2021_11825`
- `YRG_15CD_2012_4167_2012_35834`
- `YRG_20HD_2013_3154_2013_8600`
- `YRG_4CD_2021_17579_2023_25429`
- `YRG_6CD_2009_8363_2010_3381`

## 2. Koordinasyon
- [ ] Hakem formları GitHub'da: `outputs/private/hakem/`. Herkese kendi formunu doldurmasını hatırlat.
- [x] Yerel değişiklikler GitHub'da.
- [ ] Gelen beş CSV'yi tek çizelgede birleştir (bu bilgisayardaki Claude yapabilir), Çağlar'a özelden gönder.
- [ ] `docs/06_data_issues.md` raporunu hocaya gönder.
- [ ] Final paketinin adını, içeriğini, teslim yolunu ve bireysel anotasyonların teslimini hocanın duyurusundan doğrula.
- [ ] Yapay zeka desteğini herkese sor. Senin 24 kararındaki etiketler yapay zeka önerisiyle yapıldı, beyana bu da girecek.

## 3. İki sayfalık metin (İngilizce)
- [ ] Giriş ve veri paragrafı, yaklaşık 120 kelime: RQ1, 300 karar, 2 dal × 3 dönem × 50, karar başına iki değerlendirici.
- [ ] Sonuç paragrafı, yaklaşık 80 kelime: RQ1'in açık cevabı ve sınırlar.
- [ ] Dört paragrafı birleştir. Toplam 2 sayfa, 2-4 şekil, 1-2 tablo.

## 4. Sunum: yaklaşık 1:30
- [ ] Açılış: soru ve örneklem. Kapanış: 18 Aralık'taki "Next steps" yerine RQ1'in cevabı.
- [x] Taslak hazır: `sunum_final/`, konuşma metni `sunum_final/speech_EN.md`.
- [ ] 01-04 ve 08 bitince sunumu yenile: `python sunum_final/build_final.py`.
- [ ] Ortak provayı topla. Final ZIP'ine ham veri, karar metni ve hakem dosyaları girmez.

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
