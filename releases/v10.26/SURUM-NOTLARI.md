# UMAY Multi TV 10.26 (135)

## Ne değişti
- **Telefon yatay 4 ekran: ortadaki boşluk artık anfi paneli.** Kanallar sola/sağa
  yaslanıyor, araya giren boşluğu "UMAY AMP" paneli kapatıyor (sadece telefonda;
  tablette yok). Genişlik ekran ölçüsünden hesaplanıyor (16:9 pencere + kalan
  boşluk), küçük/büyük ekranda kendini ölçekliyor.
- Panel **dekoratif ama çalışıyor**: LED VU metre (akan veriyi gösterir),
  canlı hız yazısı (KB/s — MB/s), yuvarlak hoparlör düğmeleri (1. pencereyi dinle /
  tümünü sustur), hoparlör ızgarası, o an oynayan 4 kanalın listesi (dokun → o
  pencereyi sesli yap), "4 KANAL · CANLI" altlığı. Turuncu/gri/beyaz palet.
- **Yeni uygulama ikonu**: sade retro TV silüeti (yeşil saha + mavi yayın penceresi,
  kalın anten, sinyal yayları, hoparlör ızgarası + ses düğmesi). Küçük boyutta
  (48 px) okunacak şekilde sadeleştirildi; `tools/make_icon.py` ile üretiliyor.
  Tüm yoğunluklar + adaptive icon ön planı + mağaza 512 ikonu + site ikonları
  yenilendi.

## Doğrulama
- Telefon (Z5R87DU8V4LBSOVG) yatay 4 ekran: anfi paneli ortada, kanallar kenarlarda —
  `_tmp/amp6.png`. Dikeyde 3 ekran alt alta (değişmedi).
- Tablet (can7irbyrcztp7pb): anfi yok, yatay 4 / dikey 3 (değişmedi).
- `verify-apk.py`: 4.407.362 bayt · 426 dosya · 7356 sınıf · imza f3996c67… · ✅ temiz
