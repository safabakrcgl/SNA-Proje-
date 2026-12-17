# Slayt 3: İki anotatör ne kadar uyuşuyor? (Çağlar, 1,5 dk)

> Bu dosyayı `notebooks/02_kappa.ipynb` üretir; elle düzenlemeyin.

Figür: `outputs/02_fig_kappa.png`. Kaynak tablolar: `01_gold_merged.csv`, `02_kappa.csv`, `02_missed_agreement.csv`.

## Slayt metni

**n = 0/300 karar iki kişi tarafından etiketlendi** (0/884 atıf; 2/23 öğrenci teslim etti). Dal: ceza + hukuk, dönem: 2006-2025. Ön sonuç.

Henüz iki kişinin de etiketlediği karar yok; bu yüzden kappa hesaplanamıyor. Slaytta sayı yerine yöntem anlatılır:

- Her kararı iki öğrenci birbirinden bağımsız etiketliyor (23 öğrenci, 300 karar, 884 atıf).
- Dört etiket: doğru / yanlış kanun / yanlış madde / kanun atfı değil.
- Ölçü: Cohen's kappa; %95 güven aralığı kararlar üzerinden 1000 bootstrap tekrarı.
- Baseline: ham uyum ve şansa bağlı beklenen uyum.
- Uyuşmazlıkları üçüncü kişi metne bakarak çözüyor.

## Konuşma notu

1. "Her kararı iki kişi bağımsız okuyor. Ağın güvenilirliğini ölçmeden önce kendi etiketlerimizin güvenilir olduğunu göstermemiz gerekiyor."
2. "Şu an 2 öğrencinin dosyası elimizde; aynı kararın iki etiketi de henüz gelmedi. Bu yüzden bugün kappa vermiyoruz."
3. "Kod hazır ve simüle veriyle denendi; dosyalar geldikçe tablo otomatik dolacak."

## Dürüstçe söylenecek sınırlar

- 300 kararın 30 tanesinde sistem hiç atıf çıkarmadı. Bu kararlar kappaya giremez, yalnızca kaçırılan atıf kontrolünde kullanılır. Kappa için üst sınır 270 karardır.
- Etiketlerin çoğu `correct` olduğunda şansla beklenen uyum yükselir ve kappa, ham uyum yüksekken bile düşük çıkabilir. Bu yüzden ikisi birlikte verilir.
- Kappa yalnızca etiketi karşılaştırır. İki kişi `wrong_law` deyip farklı doğru kanun yazdıysa bu uyum sayılır.
- Alt gruplarda karar sayısı azsa güven aralığı geniştir; gruplar arası fark yorumlanmamalı.
