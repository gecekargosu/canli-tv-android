# Play Store rakipleri + özellik yol haritası — 30 Kasım 2026

## 1. Play Store'da bize benzeyen uygulamalar (kurumsal/lisanslı devler hariç)

Tivibu GO, Exxen, TOD, Netflix gibi lisanslı devler **rakip değil** (onlarla yarışmıyoruz).
Bizim ligimiz: "aç, kanal listesi hazır, reklamla bedava" uygulamalar ve "kendi listeni getir" oynatıcılar.

| Uygulama | Model | Öne çıkan özellikler | Bizden farkı |
|---|---|---|---|
| **TV İzle: Canlı Yayın** | Reklam | TR kanalları, yayın akışı, HD | İçerik odaklı, EPG var |
| **Güneş TV** | Reklam | TR kanal + radyo, kendi M3U/JSON listesi, favoriler, son izlenenler | Kendi liste ekleme |
| **P-IPTV Player** | Reklam · 50K+ indirme · 4,4★ | M3U/Xtream, EPG, çoklu ekran, 4K | Kullanıcı listesi getirir |
| **Wavvy TV Plus** | Freemium + reklam | **1 reklam = 2 saat**, 2/4/8'li multi-view, XMLTV, bulut eşitleme | Süre kazanma modeli (bizde 15 dk) |
| **TVy** | Reklamsız (ücretli) | Xtream/M3U, tam EPG rehberi, catch-up, kayıt, PIN, TMDb | Reklamsız satış |
| **Mono IPTV** | Ücretsiz | EPG, catch-up, kayıt, PiP, 4K/HDR, altyazı | Oynatıcı |
| **ACIPTV** | Ücretsiz | 4/8 ekran multi-view, MAG Stalker, EPG | Oynatıcı |
| **Mind IPTV** | Ücretsiz | EPG, Chromecast/DLNA, kendi listeler | Oynatıcı |
| **Galya IPTV** | Ücretsiz | EPG, VOD+TMDB, PiP, Chromecast, çocuk modu, profil | Oynatıcı |

**Çıkarım:** Pazarın çoğu "oynatıcı" — kullanıcıdan m3u/Xtream ister. **Bizim farkımız içerik:**
liste hazır geliyor, ülke seçiliyor, hesap yok. Bu bizim en güçlü tarafımız ve reklam modelini
de meşru kılıyor. Rakiplerin para kazanma yöntemleri: reklam (P-IPTV), süre-kazan (Wavvy),
reklamsız ücretli (TVy). Bizim model (reklam + ödüllü 15 dk) bu ligde **doğru ve yeterli**.

## 2. 11 özelliğin tek tek kararı (bize zarar verir mi?)

| # | Özellik | Mümkün mü? | Karar | Gerekçe |
|---|---|---|---|---|
| 1 | **EPG / şimdi-sırada** | Evet | ✅ **YAPILACAK (hafif sürüm)** | Veri kaynağı bizde olmalı: büyük TR kanalları için günlük "program adı + saat" JSON'u. Telif riski düşük (yalnız program adı/saat). Uygulama tarafı: kanal kartında 2 satır + oynatıcıda şerit. |
| 2 | Catch-up / arşiv | Teknik olarak evet | ❌ Yapılmayacak | Ücretsiz TR HLS yayınlarında yayıncı arşivi (catch-up URL'i) yok. Sahte vaat olur. |
| 3 | DRM (Widevine) | Evet | ❌ Yapılmayacak | Lisanslı kanal gelmedikçe gereksiz; lisans + sertifika yükü. |
| 4 | Xtream / Stalker | Evet | ❌ Yapılmayacak | Korsan IPTV algısı → Play inceleme ve hesap riski. Gelirimize zarar. |
| 5 | Çoklu kaynak + otomatik yenileme | Evet | ✅ **YAPILACAK (küçük)** | "Eklediğim yayınlar" listesini 15 dk/günlük tazele. 1 dosya, ~60 satır. |
| 6 | VLC/MPV yedek oynatıcı | Evet | ❌ Yapılmayacak | libVLC ~20 MB APK şişmesi, indirme oranı düşer. Mevcut Media3 + yazılım çözücü yeterli. |
| 7 | Kalite merdiveni + altyazı | Kalite zaten var | 🟡 Kısmi | Manifest kalite listesi zaten okunuyor; altyazı TR canlı yayında neredeyse yok → düşük öncelik. |
| 8 | DASH / MSS | Evet | ❌ Yapılmayacak | TR kanallarında kullanılmıyor. |
| 9 | VOD + TMDB + indirme | Evet | ❌ Yapılmayacak | Telif riski + mağaza politikası. Gelire zarar. |
| 10 | 20 dil | Evet | 🟡 Ertelendi | 8 dil yeterli; çeviri maliyeti getirisi düşük. |
| 11 | PWA / komut paleti | Evet | ❌ Yapılmayacak | Masaüstü/konsol ürünü, mobil odaklıyız. |

**Net plan:** ① hafif EPG + ⑤ liste otomatik yenileme. Diğerleri bilinçli olarak elenir.

## 3. n8n bana/projeye yarıyor mu?

Bu bilgisayarda **n8n çalışıyor** (http://localhost:5678 → 200). Ben kod yazarken onu
kullanmıyorum; ama şu işler için tam uygun:

1. **EPG verisi üretimi (en değerli):** günde 2 kez TR kanallarının yayın akışını toplayıp
   bizim sunucudaki `epg-tr.json` dosyasını güncellemek → uygulama bu dosyayı okur. EPG'nin
   "veri kaynağı" problemini n8n çözer.
2. **Kanal sağlık kontrolü:** gece 03:00'te 120 kanalın HLS adresini test edip ölü olanları
   listeye almak, sabah bana/ sana özet e-posta.
3. **AdMob günlük raporu:** her sabah gelir + dolum oranı e-postası.
4. **Play yorum/çökme uyarısı:** yeni 1★ yorum veya ANR gelince Telegram/e-posta.

Kurulum: n8n'de HTTP Request + Schedule Trigger + Gmail düğümü yeterli, ek lisans yok.
İstersen 2. ve 3. akışı ben yazayım (JSON olarak içe aktarılır).

## 4. Video

`https://youtu.be/EMBpWqNEArM` — "UMAY Multi TV - Canli TV, Radyo ve Haber Tek Uygulamada
(Sesli Anlatim)", kanal: Cengiz Kılıç. Video herkese açık ve gömülebilir (oEmbed doğruladı).
Yapılanlar: mağaza kaydı dosyasına işlendi, simülasyon sayfasına eklendi.
Kalan tek adım: Play Console → Mağaza kaydı → **Tanıtım videosu** alanına YouTube bağlantısını
yapıştırmak (hesap sende).

## 5. Abonelik kaldırıldı (v10.20 / 129)

- `SettingsActivity`: "Reklamsız abonelik" satırı ve bölümü silindi.
- `MainActivity`: Play faturalandırma çağrıları (açılış + onResume) kaldırıldı.
- Mağaza metni: "abonelik yoktur, tüm özellikler herkese açık" olarak güncellendi.
- Play formu: "Uygulama içi satın alma → **Hayır**".
- Cihazda doğrulandı: Ayarlar'da abonelik satırı yok, sürüm 10.20.
- Ödüllü reklamla 15 dk reklamsız süre **korundu** (gelir için önemli).

**Gelir uyarısı:** reklamsız süre 15 dk'da kalırsa ödüllü reklam izlenme sayısı yükselir;
Wavvy'nin "1 reklam = 2 saat" modeli daha cömert. Şimdilik 15 dk doğru denge, abartmayalım.

## 6. Logo / uygulama adı değiştirme riski

| Ne değişir | Risk | Not |
|---|---|---|
| Paket adı (`com.cengiz.canlitv`) | ⛔ **Değiştirilemez** | Değişirse yeni uygulama olur: test 14 günü, indirmeler, yorumlar sıfırlanır. |
| Uygulama adı (mağaza) | 🟡 Orta | İncelemeden geçer; ama test süresince değişirse mağaza sayfası tutarsız görünür. Üretimden **önce** yap. |
| İkon / öne çıkan görsel | 🟢 Düşük | Her zaman değişebilir, inceleme gerekmez. |
| İçerideki başlık ("UMAY CANLI MULTI TV VE RADYO") | 🟢 Düşük | Kod değişikliği + yeni sürüm. |

**Önerim:** paket adına dokunma. İsim/ikon değişikliği yapacaksan üretim başvurusundan önce,
tek seferde yap — kapalı testin 14 gününü bozacak bir değişiklik yapma.

## 7. "Açık test" ve "bağlantıyla paylaşma" gerçeği

- **Dahili uygulama paylaşımı:** e-posta listesi **istemez**. AAB'yi Console'a yükleyip
  "Dahili uygulama paylaşımı" bölümünden bir **bağlantı** alırsın; bağlantıya tıklayan herkes
  (Google hesabıyla) uygulamayı kurar. Arkadaşlarına atmak için en pratik yol bu.
- **Açık test:** mağaza sayfası herkese açılır, indirme sınırı yok; **puan/yorum da herkese açık**
  olur. İyi yorum toplamak için gerçekten hazır olduğumuzda açmak mantıklı; sen "arkadaşlarım
  yorum veremedi" dediğin için açık test en doğru çözüm — ama önce ekran görüntüleri/metin
  düzgün olmalı (bugün yapıldı).

## 8. Bugün atlanan / eklenen maddeler (kontrol listesi)

- [x] Ülke karışması düzeltildi (10.19)
- [x] DE→TR geçişi cihazda test edildi: DE 113 kanal (saf Almanca), TR 120 kanal, karışık kanal 0
- [x] AAB 10.19 üretildi → şimdi 10.20 ile yeniden üretilecek
- [x] Abonelik kaldırıldı (10.20)
- [x] Öne çıkan görsel + 3 ekran görüntüsü yenilendi
- [x] Mağaza metni: 8 dil, 31 radyo, abonelik yok
- [x] Video kaydı + simülasyona eklendi
- [x] Rakip analizi (Play Store, 9 uygulama)
- [ ] Play Console'a: video, görseller, yeni AAB, "uygulama içi satın alma: hayır" — hesap sende
- [ ] Açık test başlatma / dahili paylaşım bağlantısı — Console'da 2 tık
- [ ] EPG hafif sürüm + liste otomatik yenileme (sıradaki kod işi)
- [ ] n8n: EPG verisi + kanal sağlık + AdMob rapor akışları
