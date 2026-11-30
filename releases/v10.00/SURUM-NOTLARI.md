# v10.00 (versionCode 109) — oynatıcıda kalıcı banner + ayrı "reklamsız" şeridi

Tarih: 2026-11-27 · Durum: **yayınlanmadı** (cihaz testi yapıldı, Play'e yükleme yok)

## Ne değişti

- **Oynatıcı (tek kanal):** turuncu "▶ Reklam izle · 15 dk reklamsız" şeridi artık
  banner'ın **üstünde** ayrı bir ince şerit. Eskiden reklam dolmadığında şerit banner'ın
  YERİNE geçiyordu; izleyici hiç banner görmüyordu. Artık ikisi ayrı: şerit hep duruyor,
  altında 56dp'lik banner alanı hep ayrılmış.
- **Çoklu ekran:** alt tarafta veri şeridinin altına aynı ince şerit + banner eklendi.
- **Liste/radyo/ayarlar:** değişmedi (şerit yalnız izleme yüzeylerinde).
- Banner yüklenemezse alan boş kalmıyor, koyu arka plan + şerit görünür durumda kalıyor;
  düzen zıplamıyor (kullanıcı şikayeti: "kayma").
- Sürüm: `versionName 10.00`, `versionCode 109`.

## Kod

- `src/com/cengiz/canlitv/AdManager.java`
  - `banner(activity)` → `banner(activity, withHouse)`; `withHouse=false` şeritsiz reklam alanı.
  - yeni `bannerWithStrip(activity)`: şerit + banner (oynatıcı).
  - yeni `adFreeStrip(activity)` + `stripText(...)`: 30 sn'de bir kalan dakikayı tazeler.
  - `wrap(..., withStrip)`: çoklu ekran için şeritli sarmalayıcı.
- `src/com/cengiz/canlitv/PlayerActivity.java`: `AdManager.bannerWithStrip(this)`
- `src/com/cengiz/canlitv/MultiActivity.java`: `AdManager.wrap(this, root, null, Prefs.showUsage(this), true)`
- `app/build.gradle`: 10.00 / 109

## Doğrulama (cihazda, ekran görüntüsüyle)

- Telefon (MIUI 2506BPN68G, 1280x2772): oynatıcıda **şerit + gerçek banner** (hepsiburada)
  aynı anda göründü; çoklu ekranda da şerit + banner göründü.
- Tablet (25040RP0AG, 1600x1600 landscape): ATV 720p oynarken şerit + banner göründü.
- 60 sn kesintisiz TV izleme: `behind live window`, `PlaybackException`, decoder yeniden
  başlatma hatası **yok** (logcat temiz). Radyo 40 sn: "Bağlantı iyi · çalıyor", yeniden
  bağlanma hatası yok.
- Kapasite denetimi: sınıf +3, dosya +0, boyut +320 bayt · imza `f3996c67…` (upload key) ·
  `tools/verify-apk.py` TEMİZ.

## Yapılmayanlar (bilerek)

- Play'e/AAB'ye yükleme yok, GitHub release yok, site `/indir` güncellenmedi.
- Şelale/mediation kurulmadı (adaptör olmadan faydası yok — ayrı iş).
