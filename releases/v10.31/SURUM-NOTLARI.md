# UMAY Multi TV 10.31 (versionCode 140)

**Tarih:** 1 Aralık 2026

## Yenilikler

### 1. Uygulama içi güncelleme (Ayarlar → 🔄 Güncelleme denetle)
- Sunucudaki `update.json` okunur; **kuruludan yeni sürüm varsa** "Güncelleme hazır" penceresi açılır.
- "İndir ve kur" → APK indirilir (bildirimde ilerleme), indirme bitince **sistem kurulum ekranı** açılır.
- Kurulumu kullanıcı onaylar (bilinmeyen kaynak izni yoksa uygulama doğrudan ilgili ayar ekranına gönderir).
- Play sürümünde de çalışır; Play politikası gereği arka planda sessiz kurulum yapılmaz.
- Yeni izin: `REQUEST_INSTALL_PACKAGES`; APK paylaşımı için FileProvider (`com.cengiz.canlitv.files`).

### 2. Star TV geri geldi + büyük kanallar listenin başında
- Star TV 9.88'de (parametresiz kaynak yok diye) listeden çıkarılmıştı; yayın adresi yeniden doğrulandı ve **listeye geri eklendi**.
- Sabit (öne alınan) kanallar: **1 ATV · 2 TV8 · 3 Show TV · 4 Star TV · 5 Kanal D · 6 Teve2**.
  Bu kanallar "ölü kanal" sayacından muaf; doğrulanmış liste taraması onları listenin sonuna düşüremiyor.
- Yedek adres (mirror) tanımları: Star TV 720p ↔ 1080p/master, DMAX ve TLC için daioncdn yedeği.

### 3. Yeni kanallar
- **Teve2** (Genel) — `live.duhnet.tv` yayını 1 Aralık 2026'da doğrulandı.
- **DMAX** (Belgesel) — `dygvideo.dygdigital.com` → daioncdn, segment seviyesinde doğrulandı.
- **TLC** (Belgesel) — aynı kaynak, doğrulandı.
- Discovery Türkiye: kapalı olduğu için eklenemedi (kaynak yok).

## Doğrulama
- Telefon (2506BPN68G, Android 15) ve tablet (25040RP0AG) → 10.31 kuruldu.
- Tablet yüzen pencere (PiP) testi: yayın tam görünüyor, siyah şerit ve reklam bandı yok; pencere sisteme `PictureInPictureMode=true` olarak bildirildi.
- Derleme: `CanliTV.apk` (4.415.402 bayt), `app-release.aab`.

## Not
Bu sürüm kapalı test (alpha) kanalına yüklenir; test kullanıcılarına gider.
