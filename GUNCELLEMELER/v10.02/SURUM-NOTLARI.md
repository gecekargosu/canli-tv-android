# v10.02 (111) — 27 Kasım 2026

Ayrıntılı kök neden + doğrulama: `CANLI-TV-APP/releases/v10.02/SURUM-NOTLARI.md`

## Değişen / eklenen dosyalar
- `RadioPlayerActivity.java` — radyo ekranı tasarım 2 ile yeniden yazıldı (cam panel,
  neon halka, genişletilmiş ekolayzır bölümü). Eski `EqView` ve `RadioArt` kaldırıldı.
- `EqFader.java` (yeni) — dikey ekolayzır fader'ı (dB/Hz etiketli, sürüklenebilir).
- `SpectrumView.java` (yeni) — 8 bantlı canlı tayf.
- `RingGauge.java` (yeni) — neon halka göstergesi.
- `AudioService.java` — `LevelTap` + `LevelChain`: ExoPlayer ses hattından gerçek seviye
  ölçümü (mikrofon izni gerekmez), `spectrum()` ile ekrana verilir.
- `AdManager.java` — `BannerSlot`, sınırsız kademeli yeniden deneme, `refreshBanners()`,
  tam ekran reklam kapanışında ve kanal değişiminde tazeleme.
- `PlayerActivity.java` — `step()` içinde `refreshBanners()`.
- `app/build.gradle` — versionCode 111, versionName '10.02'.

## Doğrulama
Telefon: yeni radyo ekranı + hareket eden tayf + fader'lar + şerit + gerçek banner.
Logcat: `leveltap hazir ch=2 hz=44100 enc=2`, `tayf 100/100/100 → 100/90/70`.
Telefon TV: Show TV açıkken şerit + banner. Tablet: ana sayfa şerit + banner.

## Kapasite
3.891.274 bayt · 393 dosya · sınıf 7040 (+4) · imza aynı · `verify-apk.py` **TEMİZ**.

## Yayın
Play/GitHub/site: yüklenmedi. APK: `releases/v10.02/CanliTV.apk`,
`GUNCELLEMELER/v10.02/CanliTV.apk`. İki cihaza kuruldu.
