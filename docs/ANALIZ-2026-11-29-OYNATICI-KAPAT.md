# Oynatıcı ekranı: kapatma düğmesi ve geri tuşu analizi
**Tarih:** 2026-11-29 · **Sürüm:** 10.10 (119) altında · **Cihaz:** 2506BPN68G (Android 16)

Kullanıcı bildirimi:
1. "Kanalı açınca geri tuşu veya kapama tuşu gerekiyor, buna gerek var mı?"
2. "Ana sayfa zaten bir önceki sayfa ama kapama tuşu bazen görünmüyor."

---

## 1. Geri tuşu / kapatma düğmesi gerekli mi?

**Tespit:** `PlayerActivity` içinde `onBackPressed()` yoktu. Geri tuşu Android'in
varsayılan `finish()` davranışını kullanıyordu. Çoğu durumda liste ekranına dönüyordu
ama iki sorun vardı:

- `finish()` arka plandaki ses servisini (`AudioService`) durdurmuyordu. "Sadece ses"
  veya ekran kapanınca başlayan ses, geri/✕ ile çıkınca liste ekranında çalmaya devam
  edebiliyordu.
- Oynatıcı başka bir ekrandan (PiP, bildirim) açıldıysa geri tuşu her zaman listeye
  değil, yığının altındaki rastgele ekrana dönüyordu.

**Düzeltme:** `onBackPressed()` artık ana sayfa düğmesiyle aynı işi yapıyor:
`goHome()` → sesi durdur, `MainActivity`'yi öne getir, oynatıcıyı kapat.
Üst bardaki `✕` de `finish()` yerine `goHome()` çağırıyor.

**✕ düğmesi kaldırılmadı:** Yatay tam ekranda sistem gezinme çubuğu gizlendiği
(`goImmersive`) için ekranda görünen tek kapatma yolu uygulamanın kendi `✕` düğmesi.
Geri hareketi hâlâ çalışıyor; ✕ zorunlu değil, yedek.

---

## 2. "Kapama tuşu bazen görünmüyor" — üç ayrı sebep bulundu

### a) ✕ yalnız üst barın içindeydi
`hideBars()` üst barı `INVISIBLE` yapınca içindeki `✕` de kayboluyordu. Barı gizleyen
üç yol var:
- yatayda 4 saniye sonra otomatik gizleme (`scheduleHide`),
- videoya dokununca aç/kapa (`toggleBars`),
- dokunma kilidi.

Kullanıcı ekrana dokunana kadar kapatma düğmesi ortada olmuyordu.

**Düzeltme:** Sağ üstte, üst bardan bağımsız, yarı saydam yuvarlak bir `✕` eklendi.
Üst bar açıkken gizlenir (çift ✕ olmaz); bar gizlenince görünür. Kilitliyken ve PiP'de
gizli kalır. Konumu: üstten 8dp, sağdan 10dp, 44×44dp.

### b) Hata ekranı düğmelerin dokunuşunu yutuyordu
`errorView` tam ekran (`MATCH_PARENT`) ve üst/alt bardan **sonra** ekleniyordu.
Kanal açılamayınca hata yazısı görünüyor, üst bar arkada kalıyordu: `✕` ve `🏠`
görünüyor ama basınca kanal yeniden deneniyordu (dokunuş hata ekranına gidiyordu).

**Düzeltme:** `top`, `bottom`, `muteBtn` ve yeni `✕` hata ekranının önüne alındı
(`bringToFront`). Hata ekranındayken de kapatma/ana sayfa çalışıyor.

### c) Reklam açılırken arka planda eski kanalın sesi başlıyordu
Tam ekran reklam kendi Activity'sini öne getirdiği için `onPause` çalışıyor ve
"ekran kapandı, sesi sürdür" yolu devreye giriyordu: reklamın altından eski kanalın
sesi duyuluyordu. `onPause` artık `AdManager.isShowingFullScreen()` iken ses servisini
başlatmıyor. Cihazda reklam açıkken `dumpsys activity services` ile `AudioService`'in
**çalışmadığı** doğrulandı.

---

## 3. Bu turda bulunan, değiştirilmeyen notlar

| # | Yer | Bulgu | Öneri |
|---|-----|-------|-------|
| 1 | `MainActivity` | Geri tuşu ana ekrandan doğrudan uygulamayı kapatıyor; onay yok. | "Çıkmak için tekrar bas" veya çıkış onayı düşünülebilir. |
| 2 | `MainActivity` radyo şeridi | Şeridin herhangi bir yerine dokunmak radyoyu kapatıyor (metne dokunmak dahil). | Yalnız "⏹ Kapat" düğmesi kapatsın; şerit radyo ekranını açsın. |
| 3 | `RadioPlayerActivity` | `anim` runnable 150 ms'de bir çalışıyor ve `onPause`'da durmuyor; ekran kapalıyken de dönüyor. | `onPause`'da durdur, `onResume`'da başlat (pil). |
| 4 | `PlayerActivity` | Dokunma kilidi açıkken donanım geri tuşu yine çıkıyor. | Kilitliyken geri tuşu da yutulsun (yanlış dokunuş koruması). |
| 5 | `PlayerActivity` | Hata ekranındaki metinlerin bir kısmı (`📶 İnternet geri geldi`, `✅ Bağlantı iyi`) doğrudan Türkçe. | `I18n` tablosuna taşınmalı (kapsam denetimi 302 anahtar bildiriyor). |
| 6 | `RadioPlayerActivity` | "🏠 Ana" `MainActivity`'yi açıyor; `CLEAR_TOP` ile radyo ekranı kapanıyor, radyo sesi devam ediyor. | Davranış doğru; "Çık" düğmesi sesi de durduruyor. |

---

## 4. Doğrulama (gerçek telefon, 2506BPN68G)

| Adım | Sonuç |
|------|-------|
| `adb install -r -d CanliTV.apk` | Success · 4.477.471 bayt · imza `f3996c67…b8d5` |
| Kanal aç (3sat) | Oynatıcı açıldı, üst barda `✕` görünüyor |
| Videoya dokun (barlar gizlendi) | Sağ üstte 44dp `✕` göründü — `bounds=(1105,178,1248,321)`, ekran görüntüsü `_tmp/shots/p-kapat3-kucuk.png` |
| Gizli `✕`'e bas | `topResumedActivity=MainActivity` |
| Kanalı aç → geri tuşu | `PlayerActivity` → `MainActivity`, `AudioService` çalışmıyor |
| Tam ekran reklam açıkken | `AudioService` yok (eski kanal sesi başlamıyor) |
| `bash tools/check-all.sh --skip-build` | `SONUC: TEMIZ (10.10)` · 429 dosya · 7866 sınıf · +1128 bayt |

**Doğrulanamayanlar:**
- Yatay modda 4 saniyelik otomatik gizleme sonrası ✕: aynı `hideBars()` yolu portre
  dokunuşuyla doğrulandı; cihazın otomatik döndürme ayarına dokunulmadı.
- Hata ekranında ✕/🏠 dokunuşu: kod sırası düzeltildi, ölü kanal denk getirilemedi.
  Hata ekranı görülen bir kanalda bir kez denenmeli.

---

## 5. Değişen dosyalar

- `src/com/cengiz/canlitv/PlayerActivity.java`
  - `onBackPressed()` → `goHome()`
  - üst bar `✕` → `goHome()`
  - yeni `closeFloat` (bar gizlenince görünen ✕), `showBars/hideBars` güncellendi
  - `bringToFront()` ile hata ekranı düzeltmesi
  - `onPause`: tam ekran reklamda arka plan sesi başlatılmıyor
