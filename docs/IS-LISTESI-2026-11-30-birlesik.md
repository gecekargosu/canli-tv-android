# UMAY Multi TV — 30 Kasım 2026 iş listesi (birleşik)

Bu dosya, `DENETIM-2026-11-30-telefon.md` içindeki P-01…P-22 listesi ile
kullanıcının bu turda verdiği maddeleri **tek listede** birleştirir.
Sürüm: 10.28 → **10.29 (versionCode 138)**. Cihazlar: telefon `Z5R87DU8V4LBSOVG`,
tablet `can7irbyrcztp7pb`.

## A) Kullanıcı maddeleri — bu turda yapılanlar

| # | Madde | Durum | Kanıt |
|---|-------|-------|-------|
| A-1 | Çoklu ekrandan tekli ekrana dönünce ölçü bozuk | **Düzeltildi** | `Slot.resetFrame()` + `setPaneCount` başında sıfırlama; telefonda 4→1 tek pencere tam genişlik 16:9 (`_tmp/m02-tek-s.jpg`) |
| A-2 | Her pencerede ✕ kapatma | **Düzeltildi** | `close` düğmesi (34dp, TOP\|END, "Pencereyi kapat") + `stopPane()`; dokununca "pencere kapalı · değiştirmek için uzun bas" (`_tmp/m07-yeniden-acildi-s.jpg`) |
| A-3 | Radyo kaydı gitmiş — her ülkede kayıt | **Düzeltildi** | Yeni `StreamRecorder` + radyo ekranında "⏺ Kaydet"; 1LIVE (DE) ve TRT FM kaydı: `Music/UMay-Radyo/*.aac` 472–490 KB, `<1 dk` |
| A-4 | TV kaydı sesiyle birlikte | **Düzeltildi** | `HlsRecorder` fMP4 desteği + DVR/jeton tekrarı düzeltmesi; TRT 1 kaydı 3,2 MB / 25 sn, ffprobe: h264 640×360 + aac 2ch |
| A-5 | Kayıt süresi "6 dk" yanlış | **Düzeltildi** | Süre kayıt sırasında ölçülüp `Prefs.saveRecordingSeconds` ile saklanıyor; Kayıtlarım artık `<1 dk` gösteriyor |
| A-6 | Kayıtlarım'da radyo kayıtları | **Eklendi** | `RecordingsActivity` ses kayıtlarını 🎧 ile listeliyor (Music/UMay-Radyo) |
| A-7 | Telefonda reklamlar açılsın | **Düzeltildi (kod)** | Sahip anahtarı kapatılınca `AdManager` süreç ömrü boyunca "kapalı"da kalıyordu; artık `resetForTestMode()` + yeniden `init`. Log: "gecis reklami hazir", "odullu reklam hazir"; oynatıcıda gerçek banner görüldü (`_tmp/u01-s.jpg`) |
| A-8 | Reklam sistemi kod + gözle kontrol | **Kısmen** | Banner dolduruyor, ödüllü/geçiş hazır; UMP "bu bölgede gerekli değil" (TR). Tablet reklam anahtarı **açılmadı** (aşağıda) |
| A-9 | "Bize yaz" gerçekten mail atıyor mu | **Hata bulundu + düzeltildi** | Gmail `ACTION_SENDTO`'da EXTRA_SUBJECT/EXTRA_TEXT'i yok sayıyordu → boş konulu posta gitti. Konu/gövde artık `mailto:` sorgusunda. Düzeltme **henüz test edilmedi** |
| A-10 | ABD / Almanya kontrolü | **Almanya ✓, ABD ✗** | Almanya listesi 113 kanal (3sat, arte, Augsburg TV…), 3sat 720p oynadı. ABD listesi önceki turda "263 kanal · hazır" görünüyor, kanal açılışı denenmedi |
| A-11 | Yedek kaynak / fallback | **Kod ✓, saha testi ✗** | `ChannelRepo.fallbacks()` + oynatıcıda 12 sn eşiği; gerçek "ölü kanal → yedek" senaryosu bu tur denenmedi |
| A-12 | İnternet kopma / zayıf bağlantı | **Kod ✓** | Soket 12/25 sn, 6 tekrar, canlı pencere yeniden hizalama, `Guard`, radyo `AudioService` 12 sn watchdog. Uçak modu testi MIUI'de elle yapılmalı |
| A-13 | PiP iç görüntü küçülüyor mu | **AÇIK SORUN** | `p01-pip.png`: yüzen pencere var ama **içi siyah**, sadece kendi reklamsız şeridimiz görünüyor. `PlayerView` SurfaceView tabanlı; PiP'te Surface katmanı çizilmiyor. Çözüm: TextureView'a geçmek (aşağıda B-1) |
| A-14 | ATV / TV8 geç açılış | **Kısmen** | Yedek kaynağa geçiş eşiği 18 → 12 sn'ye indirildi; ATV/TV8 için bu tur ölçüm yapılmadı |
| A-15 | Farklı dilde TV + radyo + çoklu ekran | **✓ (küçük eksik kapandı)** | EN arayüzde DE listesi, 3sat 720p, radyo 1LIVE, çoklu ekran açıldı. Radyo üst çubuğu Türkçe kalmıştı ("Liste/Ana/Çık/Uyku/Durdur/Kaydet") → `I18n.t` ile sarıldı |
| A-16 | Hata/log sistemi çalışıyor mu | **✓** | Ayarlar → Hata günlüğü: "UMAY Multi TV 10.29 (138) · Cihaz: Xia…" + Gönder/Temizle (`p02-hata-gunlugu.png`) |
| A-17 | GitHub'a yükleme | **YAPILMADI** | Terminal aracı bu turda düştü; commit/push/release yapılamadı |
| A-18 | Telefon + tablet kurulum | **✓ (10.29)** | İki cihaza da `adb install -r` → Success |
| A-19 | Play Store güncelleme | **Onay bekliyor** | Logo: `docs/play/ikon-final-1024.png` (512: `docs/play/ikon-final-512.png`) |

## B) Açık maddeler (öncelik sırası)

1. **PiP siyah görüntü (P-A13).** `PlayerActivity.video` bir `PlayerView` (SurfaceView).
   PiP'te Surface katmanı sistem tarafından çizilmiyor. Yapılacak: video yüzeyini
   `TextureView` ile bağlamak (`player.setVideoTextureView(tv)`) veya PlayerView'ı
   `surface_type=texture_view` ile kuran bir layout kullanmak. Sonra PiP'te
   4:3 / 16:9 içerikte kutu içi ölçü ve küçültme tekrar denenmeli.
2. **"Bize yaz" mail düzeltmesinin doğrulanması** — 10.29 ile bir kez daha yazıp
   gönder; gelen kutuda **konu dolu** olmalı ("UMAY Multi TV · istek / öneri") ve
   gövdede mesaj + `Sürüm: 10.29 · Cihaz … · Ülke listesi: …` satırları olmalı.
3. **Tablet reklam anahtarı**: tablette Ayarlar → Geliştirici → "Reklamları kapat"
   yoluyla reklamlar açılmadı; tablette banner/geçiş reklamı görsel doğrulanmadı.
4. **Tablet 4→1 ölçü**: `resetFrame` tablette denenmedi (4'lü → 2'li → tekli).
5. **ABD listesi**: kanal açılışı ve çoklu ekran denenmedi.
6. **Fallback saha testi**: ölü kanal uydurup yedek adrese düşüş logdan izlenmeli.
7. **Uçak modu / zayıf bağlantı**: MIUI'de `svc data disable` işe yaramıyor, elle
   uçak modu açılıp yayının kendiliğinden dönmesi izlenmeli.
8. **ATV/TV8 açılış süresi**: `CrashLog` "tv · hazır (… ms)" satırlarıyla 3 kez ölçüm.
9. **Ülke/dil son durumu**: telefon şu an EN arayüz + Almanya listesinde bırakıldı;
   kullanıcı isterse TR/TR'ye geri alınmalı (Ayarlar → Ülke / Dil).
10. **GitHub push + release + Play yükleme** (kullanıcı onayı ile).

## C) Önceki oturum listesi (P-01…P-22) durumu

`docs/DENETIM-2026-11-30-telefon.md` içindeki bulgular bu turda kapatılanlarla
birlikte geçerli. Bu turda ek olarak kapananlar: P-01 (çift ses → `AudioService.stop`),
P-05 (tek pencere ölçüsü), P-07 (pencere kapatma), P-09 (radyo kaydı), P-11 (TV kaydı
fMP4), P-13 (kayıt süresi), P-18 (radyo i18n). Açık kalanlar: yukarıdaki B listesi.

## D) Bu turda değişen dosyalar

- `MultiActivity.java` (resetFrame, ✕, stopPane, off bayrağı, açılışta ses susturma)
- `PlayerActivity.java` (StreamRecorder, suppressBgAudio, PiP FILL/FIT, 12 sn yedek)
- `RadioPlayerActivity.java` (⏺ Kaydet, `rec`, i18n başlıklar)
- `HlsRecorder.java` (fMP4 → .mp4, DVR penceresi atlama, jeton tekrarı, süre)
- `StreamRecorder.java` (yeni: MP3/AAC/TS akış kaydı + süre)
- `RecordingsActivity.java` (ölçülen süre, radyo kayıtları)
- `SettingsActivity.java` (reklam anahtarı yeniden init, mailto konu/gövde)
- `Prefs.java` (`saveRecordingSeconds` / `recordingSeconds`)
- `app/build.gradle` (10.29 / 138)
