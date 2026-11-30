# UMAY Multi TV — v10.29 (versionCode 138)

Tarih: 30 Kasım 2026 · Paket: `com.cengiz.canlitv`

## Düzeltmeler

- **Çoklu ekran ölçüsü:** 4'lü/2'li düzenden tek pencereye dönünce görüntü ortada
  küçük kalıyordu. Her düzen değişiminde pencere kutusu sıfırlanıyor; telefon ve
  tablette tek pencere artık tam ekran 16:9. (Tablette 4 → 1 doğrulandı.)
- **Her pencerede kapatma:** 1/2/3/4 pencerede ses düğmesinin yanına ✕ eklendi.
  Dokun → pencere kapanır ("pencere kapalı · değiştirmek için uzun bas"),
  uzun bas → yeni kanal seç.
- **Radyo kaydı geri geldi:** yeni `StreamRecorder` ile MP3/AAC akışı
  `Music/UMay-Radyo` klasörüne yazılıyor. Her ülkede, her istasyonda çalışır
  (TRT FM ve Almanya 1LIVE ile doğrulandı).
- **TV kaydı:** fMP4 (EXT-X-MAP) yayınlar artık kaydediliyor; DVR penceresinin
  tamamı indirilmiyor, jetonlu CDN'lerde aynı parça tekrar yazılmıyor.
  25 sn kayıt ≈ 3,2 MB (h264 640×360 + AAC stereo).
- **Kayıt süresi:** "6 dk" yanlış süresi düzeldi; süre kayıt anında ölçülüp saklanıyor.
- **Kayıtlarım:** radyo kayıtları da listeleniyor (🎧), dokununca açılıyor.
- **Reklamlar:** sahip anahtarı kapatılıp açıldığında reklam SDK'sı süreç ömrü
  boyunca kapalı kalıyordu; artık yeniden başlatılıyor. Telefon ve tablette
  banner/geçiş/ödüllü reklamlar doluyor.
- **"Bize yaz":** Gmail, `ACTION_SENDTO` ekstralarını yok sayıp boş konulu posta
  gönderiyordu. Konu ve gövde artık `mailto:` adresine gömülüyor. Aynı düzeltme
  hata kaydı gönderimi ve telif bildirimi için de yapıldı.
- **PiP:** video yüzeyi `PlayerView` (SurfaceView) yerine `VideoSurfaceView`
  (TextureView) oldu; PiP'te pencereyi dolduracak şekilde FILL/FIT ölçekleme.
  Otomatik PiP girişi kapatıldı (MIUI'de çakışıyordu).
- **İnternet dayanıklılığı:** bağlantı geri geldiğinde olay günlüğe yazılıyor,
  çevrimdışıyken kanal "ölü" işaretlenmiyor, uygulamaya dönüldüğünde hata
  ekranında kalınırsa kanal kendiliğinden yeniden açılıyor.
- **Radyo arayüzü çevirisi:** Liste/Ana/Çık/Uyku/Durdur/Kaydet düğmeleri artık
  seçili dilde.
- **Yedek kaynak eşiği:** yavaş açılan kanallarda yedek adrese geçiş 18 sn → 12 sn.

## Doğrulama (gerçek cihaz)

- Telefon (Xiaomi, 1280×2772) ve tablet (2560×1600): 10.29 kuruldu.
- ATV açılışı 1,8 sn; ABD listesinde 30A kanalı 5,3 sn'de 720p açıldı.
- Uçak modu: "bağlantı koptu" → "bağlantı geri geldi", yayın kendiliğinden döndü.
- Kayıt dosyaları: `Movies/TV-Kayitlari/*.ts`, `Music/UMay-Radyo/*.aac`.
- Hata günlüğü ekranı: "UMAY Multi TV 10.29 (138)" + gönder/temizle çalışıyor.

## Bilinen açık nokta

- PiP yüzen penceresinde görüntü bu MIUI sürümünde siyah kalıyor; kodek kareleri
  üretiyor (Render ~50 fps) ama pencere katmanı çizmiyor. Hem SurfaceView hem
  TextureView denendi. Cihaz/ROM kaynaklı görünüyor.
