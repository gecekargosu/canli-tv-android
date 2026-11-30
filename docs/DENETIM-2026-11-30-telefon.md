# Telefon denetimi — 30 Kasım 2026 (UMAY Multi TV 10.28 / versionCode 137)

Cihaz: **Xiaomi (MIUI) `Z5R87DU8V4LBSOVG`**, 1280×2772, Android (targetSdk 36), LTE mobil veri.
Yöntem: kod okuma + cihazda uiautomator/ADB ile uçtan uca senaryo (ekran görüntüsü + arayüz dökümü + logcat).
Kanıt dosyaları: `_tmp/p01…p80*.png` (görüntü), `_tmp/phone-1b.txt … phone-9.txt` (döküm), `_tmp/q1…q4` (oynatma).

> Bu denetimde uygulama **hiç çökmedi** (`logcat -b crash` boş). Sorunlar çökme değil,
> davranış/görünüm/gelir ve “vaat edilen özellik çalışmıyor” sınıfında.

---

## A. Kritik — kullanıcıyı doğrudan etkiliyor

### P-01 · Çift ses: oynatıcıdan çoklu ekrana geçince iki yayın sesi üst üste
- **Belirti:** Tek kanal izlerken `▦ Çoklu`'ya basınca eski kanalın sesi arka planda
  devam ediyor, çoklu ekranın sesli penceresiyle birlikte iki ses duyuluyor.
- **Neden:** `PlayerActivity.onPause()` → `player.isPlaying()` ise `AudioService.start(...)`
  (`PlayerActivity.java`, onPause). `MultiActivity.onPause()` de aynı şeyi yapıyor
  (`MultiActivity.java`, onPause). İki ekran birbirine geçerken ikisi de ses servisi başlatıyor.
- **Kanıt:** Çoklu ekran açıkken `dumpsys activity services` → `isForeground=true`
  (AudioService) + pencerelerin kendi ExoPlayer sesi. Dump: `_tmp/phone-6.txt`.
- **Etki:** Ses karmaşası, fazladan veri tüketimi, kullanıcı “ses bozuk” der.
- **Çözüm önerisi:** Ekran geçişlerinde ortak bir “ses sahibi” kavramı; çoklu ekran
  açılırken `AudioService.stop()` + `screenOffAudio=false`; yalnız gerçek arka plan
  (Home/kilit) durumunda servis başlat. `isPlaying()` yerine “son 10 sn içinde oynadı” bilgisi.

### P-02 · “Arka planda ses” (Home / başka uygulama) çoğu zaman çalışmıyor
- **Belirti:** Kanal oynarken Home'a basınca ses kesiliyor, bildirim de gelmiyor.
- **Kanıt:** `_tmp/phone-6.txt` B bölümü → `home basildi | top=launcher fgs=0 bildirim: 0`.
- **Neden:** Aynı `onPause` koşulu (`player.isPlaying()`); tampon/duraklama anında false.
  Ayrıca `startForegroundService` Android 12+ kısıtlarında exception atarsa `catch (Exception ignored)`
  ile yutuluyor, kullanıcıya hiçbir bilgi verilmiyor.
- **Not:** `🎧 Sadece ses` düğmesi doğru çalışıyor (AudioService + bildirim).

### P-03 · Reklamlar cihazda kapalı — gelir 0, oynatıcıda banner yok
- **Belirti:** Ayarlar → Reklam tanılama: `Reklam istenebilir (rıza): HAYIR`,
  `Reklamlar kapalı (sahip): EVET`, `Hazır reklam: geçiş yok · ödüllü yok`.
  Bu yüzden oynatıcının altında banner şeridi hiç görünmüyor (`_tmp/p10`, `q1`).
- **Neden:** Ayarlar → Geliştirici modu açık ve “Reklamları kapat” düğmesi açık kalmış
  (`Prefs.adsOff`, `AdManager`).
- **Risk:** (a) Bu telefonda reklam geliri yok, (b) Play’e çıkan sürümde de
  “reklamları kapat” anahtarı görünür durumdaysa kullanıcılar kapatır → gelir kaybı +
  mağaza incelemesinde “reklamı kullanıcıya kapattırma” izlenimi.
- **Öneri:** Yayın derlemesinde geliştirici bölümü `BuildConfig.DEBUG` veya gizli jest
  arkasında; “Reklamları kapat” yalnız test modunda.

### P-04 · Kayıt süresi yanlış gösteriliyor (25 sn kayıt → “6 dk”)
- **Kanıt:** TRT 1’de ~25 sn kayıt → Kayıtlarım: `TRT_1_1796069806692.ts · 6 dk · 26,9 MB`
  (`_tmp/phone-8.txt` p75).
- **Neden:** `RecordingsActivity` MediaStore `DURATION` sütununu kullanıyor; `.ts` için
  anlamsız değer dönüyor (satır ~126-129’daki “<1 dk” düzeltmesi bu cihazda devreye girmiyor).
- **Ek şüphe:** 26,9 MB / ~25 sn ≈ **8–9 Mbps** — 360p bir kayıt için çok yüksek;
  segmentlerin tekrar yazılması olabilir (HlsRecorder döngüsü `seen` listesi).
  Kayıt dosyasının gerçek süresi/bit hızı ayrıca ölçülmeli.

### P-05 · PiP düğmesi “sessizce” çalışmayabiliyor
- **Kanıt:** `enterPip()` `if (!player.isPlaying()) return false;` → tampon anında
  dokunulursa hiç PiP açılmıyor, yalnız “önce kanal açılmalı” toast’ı çıkıyor.
  Testte PiP bir kez açıldı (`_tmp/p60-pip.png`), bir kez açılmadı.
- **Ek:** PiP’ten çıkıp ana ekrana dönüldüğünde liste yerleşimi bozuk çizildi
  (başlık kırpık, satırlar iri — `_tmp/p60-pip-s.jpg`). Activity’nin yeniden
  ölçeklenmesi (config change) sonrası `recreate()` gerekiyor olabilir.

---

## B. Orta — kullanılabilirlik / tutarlılık

### P-06 · Ana ekran veri şeridi kırpılıyor
`_tmp/phone-1.txt` p03: `Bugün kullanılan veri: 4,95 GB · l` — “limit yok · 🎚 360p · 📺 118 kanal”
kısmı kesiliyor (`dataBar.setSingleLine(true)` + ellipsize). Bazı anlarda tam görünüyor
(`p60-pip.png`), yani genişliğe göre değişiyor → güvenilmez.

### P-07 · İlk kurulumda kalite 360p
`Prefs.maxHeight` varsayılanı **360**. Yeni kullanıcı ilk açılışta en düşük kaliteyi görüyor
(“görüntü bulanık” geri bildirimi riski). Öneri: varsayılan “Otomatik” (0).

### P-08 · Oynatıcı üst barı yatay kaydırmalı ama ipucu yok
1280 px genişlikte `PiP` ve `🔒 Kilit` düğmeleri ekran dışında kalıyor
(`_tmp/phone-2.txt` p10: PiP 1196–1254). Kullanıcı sağa kaydırılabileceğini bilmiyor.
Öneri: son düğmede “…” göstergesi veya düğmeleri iki satıra alma.

### P-09 · Çoklu ekranda pencere sayısı hatırlanıyor; kullanıcı siyah ekranla karşılaşıyor
`Prefs.multiLast` paneCount’u saklıyor. Tek pencere kalmışsa `▦` ile açılan ekran
neredeyse tamamen siyah görünüyor (`_tmp/p13`, `q2`, `q3`) — kullanıcı “bozuk” sanıyor.
Öneri: portre açılışta en az 3 pencere veya belirgin “+ pencere ekle” çağrısı.

### P-10 · Çoklu ekranda pencere başına “yükleniyor” göstergesi yok
Pencereler 15–60 sn siyah kalıyor (mobil veride 3 pencere ~60-90 sn). Sadece bir
“⏳ … yeniden bağlanıyorum” şeridi var; hangi pencerenin hangi kanalda olduğu belli değil.
Öneri: her pencerede küçük kanal adı + spinner.

### P-11 · Kanal seçimi yalnız “uzun bas” ile — keşfedilemiyor
Pencereye **uzun basınca** “Kanal seç” listesi açılıyor (`_tmp/phone-9.txt`, çalışıyor ✓)
ama ekranda hiçbir ipucu yok; kısa dokunuş sadece paneli açıyor.
Öneri: pencerede küçük “⋮ / değiştir” düğmesi.

### P-12 · Bildirim izni her çoklu ekran girişinde isteniyor
`MultiActivity.onCreate` → `requestPermissions(POST_NOTIFICATIONS)` reddedilmişse
**her girişte** tekrar soruyor (satır 258). Öneri: bir kez sor, sonra Ayarlar’a yönlendir.

### P-13 · Kayıt düğmesinde durum metni yok
Kayıt başlarken yalnız renk kırmızıya dönüyor; düğme yazısı “Kayıt” kalıyor
(`_tmp/phone-8.txt` p73). Kullanıcı kaydın başladığını anlamıyor.
Öneri: “⏺ REC 00:12” sayacı.

### P-14 · Reklamlar kapalıyken 🎁 düğmesi anlamsız
`headerGift` reklam yoksa “Reklam şu an hazır değil” diyor; reklamlar tamamen kapalıyken
düğme hiçbir işe yaramıyor (`_tmp/phone-4.txt` p35).

### P-15 · “Geliştirici modu” yayın sürümünde açık
- **Ek kanıt (P-03 ile aynı):** logcat `UmayAds: reklamlar kapalı (sahip modu) — istek gönderilmeyecek`
  → SDK’ya hiç istek gitmiyor; dolayısıyla dolum/NO_FILL ölçülemiyor.
Ayarlar’da “Reklam sayacım · 574 reklam · ~₺4,54”, “Reklamları kapat”, “Reklam test modu”,
“Reklam teşhisi” satırları görünür. Play’e çıkan kullanıcı bunları görmemeli.

---

## C. Küçük / kozmetik

- **P-16** Düzenleme modunda **iki “Bitti”** düğmesi (sekme çipi + üst çubuk) ve seçim
  çubuğu listeyi aşağı itiyor (`_tmp/phone-1b.txt` p06/p07).
- **P-17** Kanal menüsündeki maddeler **Türkçe sabit**: “▶ Aç”, “★ Favoriden çıkar”,
  “☑ Seçim / sıralama modu” — arayüz dili değişince çevrilmiyor
  (`MainActivity.channelMenu`).
- **P-18** Mobil veri onayı **1 saat** geçerli (`Prefs.mobileOk`), sonra yine soruyor;
  canlı TV’de günde birkaç kez kesinti gibi görünüyor.
- **P-19** Oynatıcıda ilk kare LTE’de ~10 sn (`UmayEvent: ilk kare 10 sn · TRT 1`);
  “yavaş açılıyor” uyarısı 8. sn’de geliyor — kabul edilebilir ama iyileştirilebilir.
- **P-20** Kayıtlar `.ts` olarak dış oynatıcıya (`ACTION_VIEW video/*`) gönderiliyor;
  telefonda .ts destekleyen uygulama yoksa “Oynatıcı bulunamadı”. Uygulama içi oynatma yok.
- **P-21** `MainActivity` içinde `import android.view.ViewGroup;` iki kez (zararsız, temizlik).
- **P-22** Sürüm 10.28 / 137 derlendi ama **yayınlanmadı** (releases/v10.28 yok, GitHub/site
  güncel değil, commit edilmemiş çalışma ağacı var). “Hangi sürümü test ettim?” karışıklığı sürüyor.

---

## D. Doğrulanan ve sorunsuz çalışanlar (telefon)

| Senaryo | Sonuç | Kanıt |
|---|---|---|
| Soğuk açılış, liste, 118 kanal | ✅ | `_tmp/p01-liste` |
| Arama (“trt”) ve temizleme | ✅ 10 sonuç | `p02`, `p03` |
| Sekmeler: Tümü / Favori / Son / Gizli | ✅ doğru filtre | `p04-*` |
| Kalite penceresi (6 seçenek + Kapat) | ✅ | `p05` |
| Düzenleme modu, seçim, taşıma çubuğu | ✅ (iki “Bitti” hariç) | `p06`–`p08` |
| Kanal menüsü (uzun bas) 6 madde | ✅ | `p09` |
| Tek kanal oynatma (TRT 1, 360p) | ✅ 10 sn’de açıldı | `q1` |
| Kanal değiştirme ⏭ | ✅ TV8 | `p12` |
| Çoklu ekran 3 pencere | ✅ (yükleme yavaş) | `p80`, `q3`, `q4` |
| Pencerede kanal seç (uzun bas → liste) | ✅ | `phone-9.txt` |
| Radyo: liste 24 istasyon, çalma, ana ekranda “çalıyor ⏹ Kapat” | ✅ | `p24`–`p27` |
| PiP | ✅ bir kez açıldı (kırılgan, P-05) | `p60-pip` |
| Uyku zamanlayıcısı (15 dk, geri sayım) | ✅ | `p72` |
| Kayıt başlat/durdur + Kayıtlarım’da dosya | ✅ (süre etiketi hatalı) | `p73`–`p75` |
| Ayarlar tüm bölümler, Ülke, Tanıtım, Kayıtlar | ✅ açılıyor | `p31`–`p34` |
| ✕ Kapat → ana listeye dönüş | ✅ | `phone-6.txt` C |
| No + Git ile kanal atlama (6 → TRT 1 onay penceresi) | ✅ diyalog doğru | `p90`, `phone-10.txt` |
| Çökme kaydı | ✅ boş | `logcat -b crash` |

---

## E. Doğrulanamayanlar (telefon)

- **Ekran döndürme / yatay 4 ekran:** cihazda sistem düzeyinde döndürme kilidi var,
  `settings put system user_rotation 1` etkisiz → telefonda yatay ölçülemedi.
- **Uçak modu / ağ kesme:** MIUI `svc wifi/data disable` komutlarını yok sayıyor;
  elle uçak modu gerekiyor.
- **Reklam dolumu:** cihazda reklamlar kapalı olduğu için banner/geçiş/ödüllü hiç denenmedi (P-03).
- **İki hesaplı / iki cihazlı senaryo, Play’den kurulum, AAB doğrulaması:** yapılmadı.

---

## Önceli sıra (çözüm sırası önerisi)

1. **P-01** çift ses (en görünür hata)
2. **P-02** arka plan sesi güvenilirliği
3. **P-03 + P-15** reklam anahtarı / geliştirici bölümü yayın derlemesinden çıkarma
4. **P-04** kayıt süresi (+ bit hızı ölçümü)
5. **P-05** PiP koşulu + PiP sonrası yerleşim
6. **P-06, P-07, P-09, P-10, P-13** kullanılabilirlik paketi
7. **P-08, P-11, P-12, P-14, P-16, P-17, P-18** küçük paket
