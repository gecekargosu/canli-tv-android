# v10.02 (versionCode 111) — 27 Kasım 2026

## 1) Radyo ekranı: tasarım 2 uygulandı (cam + neon halka)

Seçilen tasarım (2 numara) koda geçirildi:

- **Neon halka**: istasyonun listedeki yerini gösteren daire; çalarken ince parlama.
- Halka ortasında **kanal numarası**, altında istasyon adı ve `AAC+ · 130 kbps · Türkiye`.
- Eski "boş çerçeve" (RadioArt) ve 22 çubuklu sahte ekolayzır (EqView) **kaldırıldı**.
- Halkanın altında **canlı ses seviyesi** şeridi.

## 2) Ekolayzır: artık gerçekten sesle çalışıyor

Eski ekranın sorunu: 5 `SeekBar` 270° döndürülüyordu → ray görünmüyor, sadece başlık
noktaları kalıyordu; 170 dp boş alan; `60 · 230 · 910 · 3k · 14k` etiketleri çubuklardan kopuk.

Yeni yapı:

| Parça | Ne yapıyor |
|---|---|
| `EqFader` (yeni) | Dikey fader: dB değeri, görünür ray, turuncu dolgu, tutup sürüklenen başlık, Hz etiketi, 0 dB referans çizgisi. Dokunma doğrudan `AudioService.eqSet()` çağırır (gerçek `Equalizer` efekti). |
| `SpectrumView` (yeni) | 8 bantlı canlı tayf; değerler **yayının kendi sesinden** gelir. |
| `RingGauge` (yeni) | Neon halka göstergesi. |
| `AudioService.LevelTap` (yeni) | ExoPlayer'ın ses hattına ölçüm parçası: PCM aynen geçer, 8 bantta enerji hesaplanır. **Mikrofon izni yok, ses kaydedilmiyor** — yalnız kendi çözdüğümüz örnekler. |
| `AudioService.LevelChain` (yeni) | Varsayılan ses işleyicileri korunur, ölçüm parçası başa eklenir. |

Ekolayzır efekti de kendi yayın oturumumuza bağlandı (log: `eq baglandi oturum=353241 bant=5`);
manifest'e `MODIFY_AUDIO_SETTINGS` eklendi. Böylece fader'lar gerçekten radyonun sesini değiştirir.

Ölçek otomatik: her bandın tepe değeri izlenir, yayının ses seviyesine göre normalize
edilir (sessiz kanalda da görünür, yüksek seste taşmaz). Ses durunca çubuklar söner.

Doğrulama (logcat): `leveltap hazir ch=2 hz=44100 enc=2` (PCM 16-bit) ve
`tayf 100/100/100 → 100/94/84 → 100/90/70` — gerçek veri aktığı görüldü.
Ekran görüntüsünde çubuklar farklı yüksekliklerde, fader'lar çizili, banner yüklü.

## 3) Banner: "kanal değişince / reklamdan sonra kayboluyor" düzeltmesi

Kullanıcı: "kanal değişme, reklam gelince izleyip atlama, ekran donması gibi durumlarda
banner gidiyor, yerinde 'UMAY Multi TV · reklam alanı' kalıyor."

Sebep: v10.01'de banner **3 deneme** yapıp vazgeçiyordu. AdMob `NO_FILL` döndüğünde
(o akşam sık) yuva bir daha reklam almıyordu; ekran saatlerce açık kaldığı için kalıcı
boş görünüyordu.

Yapılan (v10.02):

- `BannerSlot`: her ekranın banner yuvası ayrı izlenir.
- **Deneme sayısı sınırsız**, aralık büyüyerek (15 → 30 → 60 → 90 sn). Ekran açık olduğu
  sürece reklam şansı tekrar denenir; pil/istek fırtınası olmaz.
- Yuva pencereye **yeniden eklendiğinde** (başka uygulamadan dönüş, tam ekran reklam
  sonrası, döndürme) reklam yoksa hemen istenir.
- Tam ekran reklam (geçiş/ödüllü) kapandığında `refreshBanners()` çağrılır.
- `PlayerActivity.step()` (kanal değişimi) öncesi `refreshBanners()` çağrılır.
- Aynı yuvada reklam birikmesini önlemek için eski `AdView` kaldırılıp `destroy()` edilir.

## Kapasite

`verify-apk.py CanliTV.apk --prev releases/v10.01/CanliTV.apk --expect-version 10.02`

- 3.891.274 bayt (v10.01: 3.888.654 → +2.620)
- 393 dosya (aynı)
- sınıf 7040 (+4: EqFader, SpectrumView, RingGauge, LevelTap/LevelChain; EqView + RadioArt kaldırıldı)
- imza `f3996c67…` aynı

## Cihaz testi

- Telefon (1280×2772): radyo ekranı yeni tasarımla açıldı, canlı tayf hareket etti,
  fader'lar çizildi, altta şerit + **gerçek banner**.
- Telefon: Show TV açıkken şerit + banner birlikte göründü.
- Tablet (2560×1600): ana sayfa şerit + banner.

## Yayın

Play/GitHub/site: **yüklenmedi**. APK: `releases/v10.02/CanliTV.apk`,
`GUNCELLEMELER/v10.02/CanliTV.apk`. İki cihaza kuruldu.
