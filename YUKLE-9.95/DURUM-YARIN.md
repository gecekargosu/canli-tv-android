# DURUM — 26 Kasım 2026 gecesi

## Play Console'da KAYITLI olanlar (silinmez, taslak olarak duruyor)
- Telefon ekran görüntüleri: **8/8**
  1. ekran-9.93-1-ana (ana ekran)
  2. ekran-9.93-2-oynatici (oynatıcı)
  3. ekran-9.93-3-radyo (radyo)
  4. ekran-9.95-4-ayarlar (ayarlar)
  5. ekran-9.95-6-ulke (ülke seç)
  6. ekran-9.95-5-coklu.jpg (çoklu ekran / 2 kanal)
  7. ekran-9.95-7-menu (kanal menüsü)
  8. ekran-9.95-8-kayit (kayıtlarım)
- Özellik grafiği: **1/1 → one-cikan-8dil-1024x500.png** (eski "4 dil"li görsel kaldırıldı)
- Metinler (8 dil): TR ad 29/30 · kısa 78/80 ("Canlı TV izle: 120 kanal + 25 radyo, numaralı kanal, favoriler, 3 ekran, uyku.") · tam 2.527/4.000
- "Taslak olarak kaydet" **pasif** = bekleyen kaydedilmemiş değişiklik yok
- Mağaza girişi rozeti: "Taslak halindeki değişiklikler" (henüz incelemeye gönderilmedi)

## Yapılamayan tek adım
**Yayın özeti** sayfasındaki değişiklik paneli boş geliyor (sayfa ~620 karakterde kalıyor,
"Henüz incelemeye gönderilmeyen değişiklikler" listesi ve "N değişikliği incelemeye gönder"
butonu render edilmiyor). Google tarafında 500/429 hataları görüldü; 6+ deneme, 2 sekme,
farklı URL'ler (publishing, ?hl=tr, ?cb=1, client-side nav) — hepsi aynı.
Bu yüzden **incelemeye gönderim yapılamadı**.

## Yarın yapılacak (tek tık)
1. Play Console → Uygulaman → **Yayın özeti**
2. Panel yüklendiyse **"N değişikliği incelemeye gönder"** (8 değişiklik)
3. Gönderdikten sonra **Gönderim etkinliği**'nde kaydı gör (şu an sadece 1 kayıt var: 26 Kas 03:18, Yayınlandı)

Kalan diğer işler:
- Abonelik ürünü `umay_reklamsiz_aylik` (₺20/ay) — Para kazanma → Ürünler → Abonelikler
- Test kullanıcı listesi (kullanıcı 15 e-posta getirecek) → Kapalı test → Test kullanıcıları

## Dosyalar
`YUKLE-9.95/magaza-gorselleri/` içinde 8 ekran + `one-cikan-1024x500-8dil.png`;
`YUKLE-9.95/UMAY-MULTI-TV-9.95.aab` (versionCode 104, hedef SDK 36).
Yerel köprü: `_build/upload_sunucu.js` (127.0.0.1:8765).
