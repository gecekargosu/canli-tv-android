# v10.01 (versionCode 110) — 27 Kasım 2026

## Ne düzeldi: alt reklam barı (kalıcı çözüm)

Kullanıcının gördüğü iki ayrı sorun vardı:

1. Bir ekranda **banner** vardı, "reklam izle" şeridi yoktu; başka ekranda **şerit** vardı, banner yoktu.
2. Aynı ekranda bir süre sonra ikisi de kaybolabiliyordu.

### Kök nedenler (kodda bulundu)

| # | Neden | Etkisi |
|---|---|---|
| 1 | `AdManager.banner()` içindeki kendi tanıtım barı (`houseBar`), banner ile **aynı yuvada** duruyordu: reklam dolunca `GONE`, dolmayınca `VISIBLE`. | Şerit ile banner birbirinin yerine geçiyordu — "biri var, diğeri yok". |
| 2 | Ana sayfa/ayarlar/radyo gibi ekranlarda şerit yalnızca banner dolmadığında çıkıyordu. | Reklam dolduğu an "15 dk reklamsız" düğmesi kayboluyordu. |
| 3 | Banner isteği `setContentView`'DEN ÖNCE yapılıyordu; pencereye bağlı olmayan görünüm için istek sessizce düşüyordu. | Ana sayfa dışındaki ekranlarda banner hiç yüklenmiyordu. |
| 4 | Banner yüklemesi **tek denemeydi**. AdMob `NO_FILL` döndüğünde (özellikle akşam saatlerinde sık) o ekran bir daha reklam almıyordu. | Aynı radyo ekranında 17:41'de banner varken 17:53'te yok. |

### Yapılanlar

- `AdManager.bottomBar()`: **tek** alt bar kurucusu. Sıra her zaman aynı —
  üstte turuncu `▶ Reklam izle · 15 dk reklamsız` / `✅ Reklamsız · N dk kaldı` şeridi,
  altında banner yuvası. Şerit ile banner artık **birbirinin yerine geçmez**.
- `wrap(...)` (ana sayfa, ayarlar, radyo, ülke, kayıtlar, durum, hakkında) ve
  `bannerWithStrip(...)` (TV oynatıcı, çoklu ekran) aynı `bottomBar()`'ı kullanır.
- Ölü `houseBar()` ve tıklama dinleyicisi kaldırıldı.
- Banner isteği, ekran pencereye eklenene kadar bekler (en fazla ~2 sn), sonra gider —
  istek artık sessizce düşmüyor.
- `NO_FILL` / hata durumunda **3 deneme**: hemen, +20 sn, +45 sn.
- Banner yuvası hiç çökmez: reklam yoksa yerinde sessiz `UMAY Multi TV · reklam alanı`
  yer tutucusu kalır. Böylece ekran yüksekliği zıplamaz, şerit yeri değişmez.
- Yükseklik ve inset davranışı korundu (56 dp alt sınır, gezinme çubuğu payı).

## Doğrulama (gerçek cihaz, adb ekran görüntüsü)

- Telefon `Z5R87DU8V4LBSOVG` (1280×2772) — ana sayfa: veri satırı → şerit → **gerçek banner** (hepsiburada).
- Telefon — radyo (TRT FM): ilk istek `NO_FILL` ("banner dolmadi (deneme 1)"), +20 sn denemede
  **banner geldi** (Asus TUF), şerit `✅ Reklamsız · 10 dk kaldı` üstte kaldı.
- Telefon — ayarlar: şerit + banner yuvası (o an doluluk yok → yer tutucu), düzen bozulmadı.
- Tablet `can7irbyrcztp7pb` (2560×1600) — ana sayfa: şerit + **gerçek banner** (IPTV Smart Player).
- Tablet — TV oynatıcı (ATV): video + altta şerit + banner yuvası, gezinme çubuğunun üstünde.

Log kanıtı: `banner dolmadi (deneme 1): No fill.` → sonrasında banner yüklendi (görüntü).

## Kapasite denetimi

`tools/verify-apk.py CanliTV.apk --prev releases/v10.00/CanliTV.apk --expect-version 10.01`

- 3.888.654 bayt (v10.00: 3.888.134 → +520)
- 393 dosya (değişmedi)
- sınıf 7036 (v10.00: 7037 → **-1**)
- imza `f3996c67…` (upload key, aynı)

Sınıf sayısındaki -1 **kod kaybı değil**: kaldırılan ölü `houseBar` ve onun anonim tıklama
dinleyicisi silindi, yerine yeni `bottomBar`/`loadBanner` eklendi. Araç bunu "düşüş" olarak
işaretlediği için burada gerekçesiyle kayda geçirildi.

## Kurulum / yayın durumu

- APK iki cihaza da `adb install -r -d` ile kuruldu (veri kaybı yok).
- Play'e, GitHub'a, siteye **yüklenmedi** (kullanıcı istemedi).

## Bilinen sınır

- Banner'ın **dolması** AdMob'un doluluk oranına bağlı; uygulama artık boş yuvayı
  gizlemiyor ve yeniden deniyor. Doluluk artırmak için gerçek mediation adaptörü
  (ör. AppLovin) gerekir; şu an uygulamada yalnız AdMob SDK var.
