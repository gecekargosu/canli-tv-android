# UMAY Multi TV — v10.23 (versionCode 132)

Tarih: 30 Kasım 2026 · APK 4.490.578 bayt · imza `f3996c67…`

## Ne değişti

- **Yeni uygulama ikonu.** Eskisinin dış çerçevesi ve TV'nin iç siyah paneli
  kaldırıldı; TV artık ikonun neredeyse tamamını kaplıyor. Turuncu retro gövde,
  üç ekran (maç / stüdyo / şehir), hoparlör ızgarası ve ses düğmesi, sinyal yayları.
  Adaptive icon güvenli alanı %74.
- Play mağaza ikonu (512×512) ve site ikonları aynı kaynaktan üretildi:
  `docs/play/ikon-v2-512.png`.
- Uygulama kodu, kanal listeleri ve reklam akışı **değişmedi** (10.22 ile aynı).

## Doğrulama

- `bash build.sh` → BUILD SUCCESSFUL, 4.490.578 bayt, imza `f3996c67…` (aynı keystore)
- Telefon 2506BPN68G: `install -r` Success, `versionName=10.23`, açıldı, çökme yok
- Tablet 25040RP0AG: `install -r` Success, `versionName=10.23`, açıldı, çökme yok
- `logcat -b crash` boş · FATAL EXCEPTION 0

## Notlar

- Play'e yüklenecek dosya: `releases/v10.23/app-release.aab`
- Mağaza ikonu: Play Console → Mağaza girişi → Uygulama simgesi → 512×512 PNG
