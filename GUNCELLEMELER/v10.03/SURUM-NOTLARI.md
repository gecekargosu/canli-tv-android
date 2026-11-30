# v10.03 (versionCode 112) — 27 Kasım 2026

Önceki sürüm: v10.02 (111) · `releases/v10.02/`
Bu sürüm, dış incelemede (ChatGPT) doğrulanan üç somut bulgunun düzeltmesidir. Yeni özellik yok.

## 1. Banner istekleri artık ekranın yaşam döngüsüne bağlı (`AdManager.java`)
**Sorun:** Reklam dolmadığında `retryBanner()` 15→30→60→90 sn aralıkla **sınırsız** deniyordu; ekran arkaya gitse (başka uygulama, kilit) ya da internet olmasa bile istekler sürüyordu. Pil ve gereksiz ağ trafiği.

**Çözüm:**
- `ActivityLifecycleCallbacks` bir kez bağlanır (`hookLifecycle`).
- `onPause`/`onStop` → `pauseBanners()`: bekleyen `postDelayed` denemesi `removeCallbacks` ile **iptal**, yuva `paused` işaretlenir.
- `onResume` → `resumeBanners()`: `paused` kalkar, reklam yoksa **tek** istek.
- `onDestroy` → `dropSlots()`: yuva + bekleyen deneme temizlenir.
- `loadBanner()` başında `Net.online()` kontrolü: internet yoksa istek gönderilmez, `registerDefaultNetworkCallback` ile ağ gelince **bir kez** denenir (yoklama döngüsü yok).
- Aynı anda aynı yuvada ikinci istek olmaması için `slot.retry` kimlik kontrolü.

## 2. Radyolar HTTPS'e taşındı, gereksiz cleartext izinleri kaldırıldı
`curl` ile **geçerli sertifika** doğrulaması yapıldı (200 + doğru `content-type`):

| İstasyon | Yeni adres |
|---|---|
| Virgin Radio Türkiye | `https://25503.live.streamtheworld.com/VIRGIN_RADIO_SC` |
| Süper FM | `https://22343.live.streamtheworld.com/SUPER_FMAAC_SC` |
| Metro FM | `https://29341.live.streamtheworld.com/METRO_FMAAC_SC` |
| Joy FM | `https://25443.live.streamtheworld.com/JOY_FMAAC_SC` |
| Show Radyo | `https://showradyo.radyotvonline.net/showradyoaac/` |
| Damarın Merkezi FM | `https://canli.arabeskinmerkezi.com:9180/stream` |

`backup_radio.json` anahtarları da aynı adreslere güncellendi (yedek eşleşmesi bozulmasın).
`res/xml/network_security_config.xml`: `live.streamtheworld.com`, `radyotvonline.net`, `arabeskinmerkezi.com` istisnaları **kaldırıldı**.

**HTTP'de kalanlar (bilinçli):** Radyo 7 `46.20.3.250`, NTV Radyo `46.20.3.207` (TLS yok), TV tarafında `1.rtmp.org` (https 404) ve `m.live.net.sa:1935` (TLS yok). Bunların istisnası korundu.

## 3. Doğrulanmış liste eşleşmesi ada göre de yapılıyor (`Good.java`)
**Sorun:** `channels.m3u` ile `good_tr.json` arasında 14 kayıt URL olarak farklı. `Good.apply()` yalnız URL eşleştirdiği için bu kanallar "çalışmıyor" sayılıp listenin sonuna düşüyordu.
**Çözüm:** `key(name)` ile ad normalizasyonu (`"TRT 1 (1080p) [Not 24/7]"` → `"trt 1"`), `order()` önce URL sonra ad ile sıra verir.

## Kapasite
- 3.891.866 bayt · 393 dosya · 7042 sınıf (+2) · imza `f3996c67…`
- `python tools/verify-apk.py CanliTV.apk --prev releases/v10.02/CanliTV.apk --expect-version 10.03` → **TEMİZ**

## Doğrulama
- Derleme: `cd CANLI-TV-APP && MSYS_NO_PATHCONV=1 bash build.sh` → BUILD SUCCESSFUL (3 dk 1 sn).
- İki cihaza kuruldu: telefon `Z5R87DU8V4LBSOVG`, tablet `can7irbyrcztp7pb`.
- Telefonda açılış: çökme yok (`pidof` 21918), logcat `SDK hazir`, `banner dolmadi (deneme 1): No fill` (AdMob doluluk yok, beklenen).
- Yaşam döngüsü testi: HOME ile arkaya alınıp 45 sn beklendi → logcat'te (UmayAds) **tek bir banner isteği/hatası yok**.
- Geri dönüş testi: uygulama öne alındı, `uiautomator` dökümünde banner alanında `android.webkit.WebView` [1,2421][1278,2619] göründü → reklam **yüklendi** (bu yüzden hata logu yok).
- **Dinlenerek/izlenerek test edilmedi:** radyo HTTPS yayınlarının cihazda ses vermesi (TLS zinciri cihazda ayrıca denenmeli). Ayrıca AdMob doluluğu düşük olduğu için banner bazen "No fill" veriyor; bu değişiklikle ilgisi yok.

## Yükleme
Play/GitHub/site: **yüklenmedi.** APK: `releases/v10.03/CanliTV.apk`, `GUNCELLEMELER/v10.03/CanliTV.apk`.
