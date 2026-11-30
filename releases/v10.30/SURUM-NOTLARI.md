# UMAY Multi TV — v10.30 (versionCode 139)

Tarih: 1 Aralık 2026 · Paket: `com.cengiz.canlitv`

## Düzeltmeler

- **PiP (yüzen pencere) düzeldi.** İki ayrı hata vardı:
  1. Yüzen pencerede yalnızca alttaki reklam şeridi görünüyordu, yayın görüntüsü
     gelmiyordu. Sebep: oynatıcı ekranı, sistem çubuğu boşluklarını (üst 152 px +
     alt 153 px) PiP penceresinin içinde de uyguluyordu; 419 px yüksekliğindeki
     yüzen pencerede videoya yalnızca 114 px kalıyor, gerisini siyah alan ve
     reklam bandı dolduruyordu. Artık PiP'te bu boşluklar uygulanmıyor.
  2. PiP'te reklam bandı/şerit tamamen gizleniyor — yüzen pencerede yalnızca
     yayının tam görüntüsü (16:9 veya yayının kendi oranı) görünüyor.
  Pencere oranı artık yayının gerçek oranından alınıyor (`sourceRectHint`
  kaldırıldı; MIUI onu içerik alanı sanıp görüntüyü şeride sıkıştırıyordu).
  Pencereye girerken/çıkarken video yüzeyi yeniden bağlanıyor.
  Telefonda doğrulandı: PiP'te TRT 1 tam görüntü, dönüşte tam ekran + reklam
  bandı yerinde.

## Notlar

- Sürüm 10.29'un tüm düzeltmeleri (çoklu ekran ölçüsü, pencere kapatma, radyo/TV
  kaydı, reklamlar, "Bize yaz" maili, ağ dayanıklılığı) bu sürümde de var.
- APK denetimi temiz: 4.411.134 bayt, 426 dosya, 7.355 sınıf, imza
  `f3996c67…b8d5`. Önceki sürüme göre sınıf sayısı düşmedi.
