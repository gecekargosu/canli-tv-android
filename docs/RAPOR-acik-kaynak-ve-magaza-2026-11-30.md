# Açık kaynak canlı TV uygulamaları — derinlemesine karşılaştırma
**Tarih:** 30 Kasım 2026 · **Bizim sürüm:** 10.19 (128)

## 1. İndirilen kaynaklar

| Ne | Nerede | Lisans / yıldız | Teknoloji |
|---|---|---|---|
| **IPTVnator** (en kapsamlı, masaüstü) | `C:\Users\isitm\Desktop\IPTVnator-kaynak\` | MIT · ~7.7k★ | Electron + Angular + TypeScript (208 MB) |
| **Prysm** (telefon/tablet) | `CANLI-TV-APP/REFERANS/prysm/prysm-main/` | MIT · ~54★ | React Native + Expo + Media3/ExoPlayer (Kotlin modül) |

Not: Android TV için `ahXN00/OwnTV` (GPL-3.0) de var; TV kumandası odaklı olduğu ve
telefon deneyimine katkısı Prysm'den az olduğu için indirilmedi.

## 2. Onlarda olup bizde OLMAYAN özellikler (etkiye göre sıralı)

| # | Özellik | Kimde | Bizde | Gerçek etkisi |
|---|---|---|---|---|
| 1 | **EPG / yayın akışı** — kartta "şimdi / sırada", tam program rehberi | Prysm (now/next + grid), IPTVnator (zaman şeridi + çok kanallı grid) | **Yok** (`StatusActivity`: "XMLTV kaynağı yok") | En büyük deneyim farkı. Kullanıcı "şu an ne var" göremeden kanal değiştiriyor. Tutundurma + oturum süresi artar. |
| 2 | **Catch-up / arşiv / timeshift** | IPTVnator (masaüstü) | Yok | TR ücretsiz HLS'lerde yayıncı arşivi yok → teknik olarak bizde de mümkün değil. |
| 3 | **DRM** (Widevine / PlayReady / ClearKey) | Prysm | Yok | TR ücretsiz kanallarda gerekmiyor; eklemek kanal sayısını artırmaz, lisans yükü getirir. |
| 4 | **Xtream Codes / Stalker portal girişi** | Prysm, IPTVnator | Yok (yalnız m3u URL + manuel kanal) | Kullanıcı kendi sağlayıcısını bağlar. **Riskli:** korsan IPTV algısı ve Play politikası riski. |
| 5 | **Çoklu kaynak yönetimi + otomatik yenileme** (5 dk / 15 dk / günlük) | Prysm, IPTVnator | Tek ülke listesi + "Eklediğim yayınlar" | Orta. Bir "kendi listem" yenileme zamanlayıcısı düşük maliyetli. |
| 6 | **Oynatıcı motoru seçimi / VLC yedeği / harici oynatıcı** | Prysm (VLC fallback), IPTVnator (MPV/VLC/IINA) | Yalnız Media3 (donanım çökerse yazılım çözücü) | Birkaç "açılmayan kanal" için işe yarar ama libVLC APK'yı ~20 MB şişirir. |
| 7 | **Manifest kalite merdiveni + kanal bazlı zorlanan kalite + altyazı/ses parçası** | Prysm | 360/480/720/1080 seçimi var; altyazı yok | Düşük maliyet, orta fayda. |
| 8 | **DASH (MPD) ve Smooth Streaming** | Prysm | Yok (HLS) | TR kanallarında neredeyse hiç yok. |
| 9 | **VOD / film-dizi + TMDB + indirme yöneticisi + "devam et"** | IPTVnator | Yok | Kapsam dışı; telif ve mağaza riski yüksek. |
| 10 | **20 dil arayüzü** | IPTVnator | 8 dil | Kozmetik. |
| 11 | **Komut paleti (Ctrl+K), klavye kısayolları, PWA/Docker** | IPTVnator | — | Masaüstü ürünü olduğu için bize uymaz. |
| 12 | **Çoklu listede birleşik favoriler** | IPTVnator | Favoriler tek listede | Bizde zaten tek liste var. |

## 3. Bizde olup onlarda OLMAYAN (savunma hattımız)

- **Hazır ülke listesi:** TR listesi gömülü, internet gerekmeden açılıyor; 54 ülke sunucudan. Onlarda liste yok — kullanıcı kendi m3u'sunu getirmek zorunda. **En büyük farkımız: "kur ve izle".**
- **3'lü / 4'lü çoklu izleme** + pencere başına ses.
- **Uyku zamanlayıcısı** (15–120 dk).
- **Kayıt** (kamu kanalları, telif kuralına uygun).
- **Numaralı kanal / No kutusu ile kumanda hissi** (IPTVnator'da kanal numarası seçimi var, Prysm'de yok).
- **Radyo modu + kilit ekranı oynatma** (ikisinde de radyo var, bizde TR radyo listesi hazır).
- **Veri tasarrufu + günlük internet limiti**, düşük kaliteye otomatik düşme.
- **Reklam/ödüllü reklam/abonelik altyapısı** ve mağaza uyumluluğu.

## 4. Karar: ne alınır, ne alınmaz

**Alınmalı (gelire/akışa zarar vermez, tutundurmayı artırır)**
1. **Hafif EPG:** yalnız büyük TR kanalları için "şimdi / sırada" iki satır, kendi sunucumuzda JSON (program adı + saat). Telif riski yok, tam rehber değil.
2. **Kendi listemi otomatik yenile** (Prysm'deki gibi 15 dk/günlük).
3. **Kalite merdiveni:** manifestten gelen gerçek kaliteler + kanal bazlı kilit.

**Alınmamalı (riskli veya zararlı)**
- Xtream / Stalker portal girişi → korsan IPTV algısı, Play inceleme riski, abonelik gelirini baltalar.
- VOD/film-dizi kataloğu → telif davası riski.
- libVLC gömme → APK şişer, indirme oranı düşer.
- DRM → TR ücretsiz yayınlarda gereksiz.

## 5. Ülke karışması — çözüldü (10.19)

**Neden:** `ChannelRepo.all()` her ülke listesine `assets/intl.m3u` içindeki **8 kanalı** ekliyordu
(DW English, France 24 ×4, TRT World, NASA TV, Red Bull TV). TR bayrağı seçiliyken listenin sonunda
Fransız/NASA kanalları görünüyordu.

**Ne yapıldı:** ekleme kaldırıldı; her ülke listesi yalnız kendi kanallarını gösteriyor.
Cihazda doğrulandı: TR listesi **127 → 120 kanal**, karışık yabancı kanal yok.
`appendIntl` metodu ileride ayrı "🌐 Uluslararası" sekmesi için kodda duruyor (şu an çağrılmıyor).

**Yan etki (dürüst not):** kanal sayısı az olan ülkelerde (ör. 3 kanallı ülkeler) o 8 global kanal
artık görünmüyor. İstenirse ayrı sekme olarak geri getirilir; karışık liste olmaz.

## 6. Play mağaza tutarlılığı

Simülasyon: `docs/play-magaza-simulasyon.html` (ekran görüntüsü: `docs/magaza-simulasyon.png`)

| Bulgu | Durum |
|---|---|
| Başlık 30 karakter, kısa açıklama "120 kanal" | ✅ doğru (10.19 ile gerçekten 120) |
| "55 ülke / 31'inde 30+ kanal" | ✅ doğru |
| Ekran görüntüleri 9.74–9.77'den | ⚠️ eski; 9.88/9.89 görüntüleri mağazaya bağlanmamış |
| Öne çıkan görsel 9.74 | ⚠️ yeni üst barla uyumsuz |
| Öne çıkan görseldeki sayılar | ❌ “25 radyo / 50 ülke / 4 dil” yazıyor; gerçek **31 radyo / 55 ülke / 8 dil** |
| Tanıtım videosu | ❌ yok (zorunlu değil) |
| "Aylık reklamsız abonelik" | ❌ Play'de ürün yok → satın alınamıyor |
| "Diller: İng/Rus/Arap kısmen" | ⚠️ 8 dil var, metin gerçeğin altında |
