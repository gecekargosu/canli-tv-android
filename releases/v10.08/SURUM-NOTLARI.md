# UMAY Multi TV 10.08 (117)

Tarih: 27 Kasım 2026 · APK 4.465.883 bayt · AAB 7.719.820 bayt · imza `f3996c67…b8d5`

## Değişiklikler

**Kumanda / D-pad desteği (yeni)**
- Harici kumanda, TV box veya klavye ile gezinirken odaklanan kutuda turuncu çerçeve çıkar.
- Kumandadan rakam yazınca kanal doğrudan açılır (ör. `5` → 5. kanal, `12` → 12. kanal).
  Onay diyaloğu sorulmaz; arama kutusu açıkken devre dışı.
- Açılışta ilk kanal satırı odaklanır; OK tuşu hemen çalışır.
- Dokunmatik telefonda odak halkası görünmez (görünüm değişmedi).

**Kod bakımı (davranış aynı)**
- `MainActivity` 1460 → 1240 satır. Görsel yardımcılar `MainUi`, üst çubuk `MainHeader`,
  kanal satırı `ChannelRow`, odak `TvFocus` sınıflarına taşındı.
- Kanal listesi RecyclerView olarak kaldı (K-16 turunda geçilmişti).

## Doğrulama

- Derleme başarılı, R8/minify açık, imza doğru.
- `verify-apk --expect-version 10.08` → TEMİZ (429 dosya, 7863 sınıf).
- Telefonda kuruldu ve açıldı: FATAL/ANR yok, 127 kanal listelendi.
- Kumanda testi: aşağı tuşuyla odak satıra geçti, `5` ile 5. kanal açıldı.

## Notlar

- Manifest'e Android TV (leanback) bildirimi **eklenmedi**; istenirse ayrı tur.
- 10.07 (116) Play'e yüklenmedi; alpha kanalında 10.06 (115) yayında.
