# v10.01 (110) — 27 Kasım 2026

**Alt reklam barı kalıcı düzeltmesi.** Ayrıntılı kök neden tablosu:
`CANLI-TV-APP/releases/v10.01/SURUM-NOTLARI.md`

## Değişen dosyalar
- `src/com/cengiz/canlitv/AdManager.java`
  - yeni `bottomBar(activity)` — şerit + banner'ın tek kurucusu
  - `bannerWithStrip()` → `bottomBar()` (TV oynatıcı, çoklu ekran)
  - `wrap()` → artık her ekranda şerit + banner (ana sayfa, ayarlar, radyo, ülke,
    kayıtlar, durum, hakkında)
  - yeni `loadBanner(...)` — ekran hazır olana kadar bekler, `NO_FILL`'de 3 deneme
  - yeni `adPlaceholder(...)` — banner dolmazsa sessiz yer tutucu
  - `houseBar()` (ölü kod) kaldırıldı
- `app/build.gradle` — versionCode 110, versionName '10.01'

## Doğrulama
Telefon (1280×2772): ana sayfa şerit + gerçek banner; radyo NO_FILL → 20 sn sonra banner geldi;
ayarlar şerit + banner yuvası. Tablet (2560×1600): ana sayfa şerit + banner; TV oynatıcı
şerit + banner yuvası, gezinme çubuğunun üstünde.

## Kapasite
3.888.654 bayt · 393 dosya · sınıf 7036 (-1: kaldırılan ölü `houseBar` + dinleyicisi) · imza aynı.

## Yayın
Play/GitHub/site: **yüklenmedi.** APK: `releases/v10.01/CanliTV.apk` ve
`GUNCELLEMELER/v10.01/CanliTV.apk`. İki cihaza kuruldu.
