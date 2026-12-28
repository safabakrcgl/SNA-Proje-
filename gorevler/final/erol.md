# Grup 3 final görevi: Erol Kahyaoğlu

**Final sunum: 29 Aralık 2026 Salı, 10 dakika.** Bu dosya yalnızca kalan işleri anlatır. Projenin tam anlatımı: `gorevler/erol.md` (oradaki 18 Aralık takvimi geçti).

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

1. `git pull` yap, `outputs/private/hakem/hakem_Erol_Kahyaoglu.html` dosyasını bilgisayarda tarayıcıyla aç. Karar metni içinde.
2. Metni oku, her satır için seçim yap:
   - "Sistemin bulduğu atıf": `correct`, `wrong_law`, `wrong_article` veya `not_statute`.
   - "Kaçırılmış atıf": metinde varsa ve sistem bulmamışsa `confirmed`, değilse `rejected`.
3. `wrong_law` veya `wrong_article` seçersen doğru kanun ve maddeyi nota yaz.
4. "CSV indir"e bas, inen `hakem_Erol_Kahyaoglu.csv` dosyasını Safa'ya özelden gönder. **GitHub'a koyma.**

Grup kuralları: AİHS gibi sözleşmeler `not_statute`. Metinde madde numarası olmadan yalnızca kanun geçiyorsa bu da geçerli bir atıftır, `confirmed` olabilir (01 notebook'undaki kural). Form "sistem bunu zaten bulmuş" diyorsa atıf kaçırılmamıştır: `rejected`. Kararsız kalırsan tahmin etme, nota yaz ve Safa'ya söyle.

Kararların (parantez: satır sayısı, yoksa 1):
- `YRG_13CD_2011_6715_2012_6702` (2)
- `YRG_2HD_2006_12904_2007_1171` (2)
- `YRG_12HD_2009_27998_2010_9567`
- `YRG_12HD_2024_4730_2024_9524`
- `YRG_12HD_2023_3964_2024_1825`
- `YRG_19HD_2016_7269_2016_7953`
- `YRG_3CD_2015_15701_2015_29550`
- `YRG_5HD_2022_7608_2022_14735`
- `YRG_7CD_2017_5196_2017_5225`

## 2. Notebook'lar: 05 ve 06
Hakemlik bu ikisini değiştirmez, **beklemeden başlayabilirsin**.
- [ ] `05_coverage.ipynb` ve `06_data_issues.ipynb`'yi temiz kernel ile çalıştır. Sonuçlar mevcut `outputs/05_*` ve `outputs/06_*` ile aynı çıkmalı, 06'da 15/15 kontrol geçmeli. 06 için önce Safa'nın push'unu al.
- [ ] `docs/06_data_issues.md` raporunu son kez oku. Hocaya Safa gönderecek, hazır olduğunu ona bildir.

## 3. Metin paragrafı (İngilizce, yaklaşık 170 kelime)
- Yöntem: daire ve yıl bazında atıflı karar oranı, dal içinde ki-kare testi, Cramér's V.
- Bulgular (2006-2025, Genel Kurullar hariç): ceza %67,8 (60.579 karar), hukuk %43,8 (38.502 karar). V: ceza 0,37, hukuk 0,63.
- Veri: 19 sorun (3 yüksek, 8 orta, 8 düşük). En önemlileri 2025 ceza düşüşü (%62'den %1,8'e), 675 hatalı kanun numarası, 167 çelişkili tarih.
- 2025 düşüşünün **nedeni doğrulanmadı**, "possible extraction problem" yaz. Örneklemde 2025 kararı yok.
- Düşük oran her zaman hata değildir, bazı kararlar kısa usul kararlarıdır.

**Şekil 2 sende:** `outputs/05_fig_coverage.png`.

## 4. Sunum: yaklaşık 1:45
- [ ] Kapsam ve en önemli üç veri sorunu. Ana mesaj: ağ ceza kararlarını hukuktan daha iyi kapsıyor, daireler arasında büyük fark var.
- [ ] Çalış: düşük atıf oranı neden kesin hata sayılmaz? 2025 yılı neden dikkatli kullanılmalı?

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
