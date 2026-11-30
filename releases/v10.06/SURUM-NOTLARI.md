# UMAY Multi TV 10.06 (versionCode 115)

Yayın: 27 Kasım 2026 · Kapalı test (alpha) · Play commit 09784953183942627694

## Bu sürümde
- Çeviri borcu büyük ölçüde kapatıldı: arayüz metinleri I18n sarmalamasına alındı
  (QualityDialog 6, PlayerActivity 15, RadioPlayerActivity 16, MultiActivity 22,
  MainActivity 13, AdManager 1, About 3) → tablo 425 → **492 anahtar**.
- 8 dilde yer tutucu (%s/%d) ve satır sonu uyumu doğrulandı: 0 uyumsuzluk.
- About ekranındaki e-posta/WhatsApp metinleri çeviriye bağlandı.
- Önceki tur düzeltmeleri: 13 yerde Locale.ROOT, arama Lang.fold, PiP auto-enter,
  SpectrumView/RingGauge onDraw allocation, diyalog "Kaydet" çevirisi.

## Doğrulama
- build.sh: BUILD SUCCESSFUL · verify-apk: TEMİZ (imza f3996c67…b8d5)
- APK 3.968.504 bayt · 395 dosya · 7044 sınıf
- AAB 6.763.763 bayt · içindeki i18n.tsv 492 satır
- Telefon (Z5R87DU8V4LBSOVG): kuruldu, açıldı, FATAL/ANR yok
- lint: 89 error / 68 warning — 86'sı UnsafeOptInUsageError (Media3 opt-in), crash riski yok

## Bilinen açıklar
- SettingsActivity diyaloglarında ~42 metin hâlâ yalnız Türkçe (kozmetik).
- B-14 tablet kapanması: kesin kök neden yok, koruma var.
