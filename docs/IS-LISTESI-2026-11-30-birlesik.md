# UMAY Multi TV — 30 Kasım 2026 iş listesi (birleşik)

Bu dosya, `DENETIM-2026-11-30-telefon.md` içindeki P-01…P-22 listesi ile
kullanıcının bu turda verdiği maddeleri **tek listede** birleştirir.
Sürüm: 10.28 → 10.29 (138) → **10.30 (versionCode 139)**. Cihazlar: telefon
`Z5R87DU8V4LBSOVG`, tablet `can7irbyrcztp7pb`.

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
| A-13 | PiP iç görüntü küçülüyor mu | **Düzeltildi (10.30)** | Sebep SurfaceView değil, PiP penceresine uygulanan sistem çubuğu boşluklarıydı (üst 152 + alt 153 px; 419 px'lik pencerede videoya 114 px kalıyordu). Artık PiP'te inset yok + reklam bandı gizli. Kanıt: `_tmp/p32-pip.jpg` (TRT 1 tam görüntü), dönüş: `_tmp/p32-donus.jpg` |
| A-14 | ATV / TV8 geç açılış | **Kısmen** | Yedek kaynağa geçiş eşiği 18 → 12 sn'ye indirildi; ATV/TV8 için bu tur ölçüm yapılmadı |
| A-15 | Farklı dilde TV + radyo + çoklu ekran | **✓ (küçük eksik kapandı)** | EN arayüzde DE listesi, 3sat 720p, radyo 1LIVE, çoklu ekran açıldı. Radyo üst çubuğu Türkçe kalmıştı ("Liste/Ana/Çık/Uyku/Durdur/Kaydet") → `I18n.t` ile sarıldı |
| A-16 | Hata/log sistemi çalışıyor mu | **✓** | Ayarlar → Hata günlüğü: "UMAY Multi TV 10.29 (138) · Cihaz: Xia…" + Gönder/Temizle (`p02-hata-gunlugu.png`) |
| A-17 | GitHub'a yükleme | **YAPILMADI** | Terminal aracı bu turda düştü; commit/push/release yapılamadı |
| A-18 | Telefon + tablet kurulum | **✓ (10.29)** | İki cihaza da `adb install -r` → Success |
| A-19 | Play Store güncelleme | **Onay bekliyor** | Logo: `docs/play/ikon-final-1024.png` (512: `docs/play/ikon-final-512.png`) |

## A2) Aynı gün ikinci tur — kapananlar

| # | Madde | Durum | Kanıt |
|---|-------|-------|-------|
| B-1 | PiP iç görüntü | **✓ (10.30)** | `VideoSurfaceView` (TextureView) + FILL/FIT kaldı; ek olarak `pipMode` bayrağı inset boşluklarını sıfırlıyor, reklam bandı PiP'te gizleniyor, pencere oranı yayının gerçek oranından alınıyor, `sourceRectHint` kaldırıldı, giriş/çıkışta yüzey yeniden bağlanıyor. Ölçüm: pencere 744×419, video view 744×419 (önceden 744×114) |
| A-7b | Tablet reklamları | **✓** | Tablette reklamlar zaten açıkmış; oynatıcıda gerçek banner görüldü (IPTV / Vodafone) |
| A-1b | Tablet 4→2→1 ölçü | **✓** | 4 pencere → 1□: tek pencere tam ekran (`_tmp/u24-s.jpg`), 2□ de doğru (`t08`) |
| A-10b | ABD kanal açılışı | **✓** | ABD listesi (Outdoor, 30A Golf…) → "30A Darcizzle Offshore" 5,3 sn'de 720p, ilk kare 10 sn |
| A-14b | ATV / TV8 açılış | **✓ / bulgu** | ATV **1,8 sn**'de açıldı. **TV8 listede gizli**: tekrarlayan kopmalardan sonra uygulama onu "Gizli" sekmesine taşımış; kullanıcı listede göremiyor. Gizli sekmede uzun bas → "Listeye geri ekle" ile dönüyor |
| A-12b | Uçak modu | **✓** | Yayın açıkken uçak modu: `net · bağlantı koptu` → kapatınca `net · bağlantı geri geldi`, yayın kendiliğinden döndü (`_tmp/net02-dondu-s.jpg`) |
| A-6b | Dil/ülke son durum | **✓** | Telefon TR arayüz + Türkiye listesine döndürüldü |
| A-17b | GitHub | **✓** | `7a86554` push edildi → github.com/gecekargosu/canli-tv-android |
| A-18b | Kurulum | **✓** | 10.29 (138) telefona ve tablete kuruldu |

## B) Açık maddeler (öncelik sırası)

1. ~~**PiP siyah görüntü (P-A13).**~~ **KAPANDI (10.30).** Kök sebep SurfaceView değil,
   oynatıcı ekranının sistem çubuğu boşluklarını PiP penceresinin içinde de
   uygulamasıydı (744×419 pencerede videoya 744×114 kalıyordu; kalanı siyah +
   reklam bandı). PiP'te inset sıfırlanıyor, reklam bandı gizleniyor, pencere oranı
   yayının oranından geliyor. Telefonda doğrulandı; tablette denenmedi.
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
- `app/build.gradle` (10.30 / 139)
- `releases/v10.30/` (CanliTV.apk 4.411.134 B, app-release.aab 7.483.181 B, SURUM-NOTLARI.md)

## E) 1 Aralık 2026 — PiP turu (10.30 / 139)

| # | Madde | Durum | Kanıt |
|---|-------|-------|-------|
| C-1 | PiP'te yalnız reklam bandı görünüyor, yayın yok | **Düzeltildi** | `pipMode` bayrağı → PiP'te `outer` inset boşlukları 0; reklam bandı `GONE`; `dumpsys` ölçümü: video view 744×114 → **744×419** (pencere 744×419) |
| C-2 | PiP penceresi oranı | **Düzeltildi** | `setAspectRatio` artık `videoW×videoH` (16:9 zorlanmıyor); `setSourceRectHint` kaldırıldı (MIUI içerik alanı sanıyordu) |
| C-3 | PiP'ten dönüş | **✓** | Dönüşte inset'ler geri geliyor, tam ekran video 1280×2186, reklam şeridi + banner yerinde (`_tmp/p32-donus.jpg`) |
| C-4 | Telefon + tablet kurulum | **✓** | 10.30 (139) iki cihaza da kuruldu (`versionName=10.30`) |
| C-5 | APK denetimi "sınıf sayısı −1" | **Kapandı** | Sebep kullanılmayan `AmpPanel.java`'nın silinmesiydi (ölü sınıf, kod kaybı yok). 10.29 → 10.30 denetimi: `sınıf +0 / dosya +0`, "Kapasite denetimi TEMİZ" |

| C-6 | Play'e yükleme (10.30) | **✓ yapıldı** | Servis hesabı API'siyle kapalı test (alpha) kanalına `app-release.aab` yüklendi: versionCode **139**, sürüm adı "UMAY Multi TV 10.30", durum `completed`, sürüm notu `releases/v10.30/PLAY-NOTU.txt` (464 karakter, tr-TR + en-US). Play hızlı kontrolleri bitince incelemeye otomatik gönderiliyor |

Açık kalan: "Bize yaz" mail düzeltmesinin yeni sürümle son testi; TV8'in "Gizli"
listesinden geri alınması; üretim (production) kanalı boş — kapalı test şartı
(12 tester / 14 gün) tamamlanınca üretime çıkış ayrı adım.

## F) 1 Aralık 2026 — 10.31 (140) turu

| # | İş | Durum | Ayrıntı |
|---|----|-------|---------|
| F-1 | **Uygulama içi güncelleme** | **✓** | Yeni `Update.java` + Ayarlar → "🔄 Güncelleme denetle". `update.json` (depo kökü, GitHub raw) okunur → yeni sürüm varsa "İndir ve kur" → DownloadManager ile APK indirilir → FileProvider (`com.cengiz.canlitv.files`) + `ACTION_VIEW` ile sistem kurulum ekranı açılır. APK: `https://github.com/gecekargosu/canli-tv-android/releases/download/v10.31/CanliTV.apk` |
| F-2 | **Star TV kayboldu** | **✓** | Sebep: Star TV 9.88'de (parametresiz kaynak bulunamadığı için) `channels.m3u`'dan tamamen çıkarılmıştı, ayrıca "sabit kanal" listesinde de yoktu → doğrulanmış liste sıralaması onu listenin sonuna düşürüyordu. Çözüm: yayın adresi (`dogus.daioncdn.net/startv/startv_720p.m3u8?app=…`) doğrulandı, listeye geri eklendi ve `PINNED_TR`'ye alındı. Sabit sıra: **1 ATV · 2 TV8 · 3 Show TV · 4 Star TV · 5 Kanal D · 6 Teve2** |
| F-3 | **İlçe kanalları üstte** | **✓** | Aynı kök neden: ulusal kanallar doğrulanmış (good) listede yoksa sıralamada sona düşüyor, doğrulanmış yerel kanallar öne çıkıyordu. Sabit liste genişletildi + ölü-kanal sayacından muafiyet korundu |
| F-4 | **Teve2 / DMAX / TLC** | **✓** | Teve2: `live.duhnet.tv/S2/HLS_LIVE/teve2np/track_4_1000/playlist.m3u8` (200, segment doğrulandı). DMAX: `dygvideo.dygdigital.com/live/hls/dmaxdai?m3u8` → daioncdn (302→200). TLC: `…/tlctvdai?m3u8` (302→200). Yedek adresler `ChannelRepo.FALLBACK`'ta |
| F-5 | **Discovery Türkiye** | **✗ eklenemedi** | DYG/daioncdn tarafında yayın yok (kanal kapalı); `dygvideo` yolunda `discovery*` tüm varyantlar 404 |
| F-6 | **PiP tablete** | **✓** | 1600×2560 tablet, Star TV oynarken HOME → `mLastReportedPictureInPictureMode=true`, pencere içinde yayın tam görünüyor, siyah şerit/reklam bandı yok (`_tmp/tab-pip2-s.jpg`) |
| F-7 | **Play politikası** | **✓** | Play, `REQUEST_INSTALL_PACKAGES` beyanı istedi (403: "request install packages permission declaration needs to be updated"). Çözüm: `gradle-build.sh` AAB üretirken `tools/play-manifest-filter.py` izni + FileProvider'ı çıkarıyor. Play paketinde `Update.installDeclared()` false döner → düğme Play mağaza sayfasını açar. Doğrudan APK'da tam indir-kur çalışır |
| F-8 | **Play'e yükleme (10.31)** | **✓** | alpha kanalına versionCode **140**, "UMAY Multi TV 10.31", `completed`, sürüm notu `releases/v10.31/PLAY-NOTU.txt` |
| F-9 | **GitHub** | **✓** | Commit `59b30a9` + `19e8dc1` → `main`; Release **v10.31** (APK eki 4.415.442 bayt) |
| F-10 | **Cihazlar** | **✓** | Telefon `Z5R87DU8V4LBSOVG` + tablet `can7irbyrcztp7pb` → 10.31 (140) kuruldu |
