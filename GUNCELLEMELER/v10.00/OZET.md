# v10.00 — özet

**Durum:** yerel, yayınlanmadı (AAB yok, Play/GitHub'a yükleme yok).

## Değişen dosyalar
| Dosya | Ne yapıldı |
|---|---|
| `src/com/cengiz/canlitv/AdManager.java` | `banner(activity, withHouse)` ayrımı; `bannerWithStrip()`; `adFreeStrip()` + `stripText()`; `wrap(..., withStrip)` |
| `src/com/cengiz/canlitv/PlayerActivity.java` | alt bar artık `AdManager.bannerWithStrip(this)` |
| `src/com/cengiz/canlitv/MultiActivity.java` | `AdManager.wrap(this, root, null, Prefs.showUsage(this), true)` |
| `app/build.gradle` | `versionCode 109`, `versionName '10.00'` |
| `releases/v10.00/` | `CanliTV.apk` + `SURUM-NOTLARI.md` |
| `GUNCELLEMELER/v10.00/` | `CanliTV.apk` + `OZET.md` + `SURUM-NOTLARI.md` |

## Davranış
- Tek kanal oynatıcıda: üstte ince turuncu "▶ Reklam izle · 15 dk reklamsız" şeridi,
  ALTINDA sabit banner alanı (reklam dolarsa gerçek banner, dolmazsa boş koyu alan).
- Çoklu ekranda da en altta aynı şerit + banner.
- 30 sn'de bir şerit metni tazelenir ("✅ Reklamsız · N dk kaldı").
- Reklam yüklenemediğinde bile düzen kaymıyor (56dp alan korunuyor).

## Test
- Telefon + tablet: kuruldu, açıldı, şerit ve gerçek banner aynı anda görüldü (ekran görüntüsü alındı).
- 60 sn TV / 40 sn radyo: hata, takılma, yeniden bağlanma yok (logcat).
- `tools/verify-apk.py` TEMİZ: sınıf +3, dosya +0, boyut +320 bayt, imza upload key.
