# annotations/

Herkesin anotasyon dosyaları burada, **repoda** paylaşılır (repo private).

- `anotasyon_dagilimi.csv`: hangi kararı kimin etiketleyeceği (`decision_id, anotator_1, anotator_2`, 300 satır). **S-kodu kullanmıyoruz, her şey isim üzerinden.**
- Kendi dosyalarını buraya koy: `annot_Ad_Soyad.csv`, `missed_Ad_Soyad.csv` (Türkçe karakter olmadan, ör. `annot_Safa_Bakircioglu.csv`).
- `annotator` sütununa adını soyadını **listede yazdığı gibi** yaz.
- Sadece kendi dosyanı `git add` et, başkasınınkine dokunma.
- Grup dışından gelen anotasyonları (diğer gruplardaki öğrenciler) Safa veya Çağlar buraya ekler.
- Simüle (sahte) test dosyaları `SIM_` önekiyle başlar.
