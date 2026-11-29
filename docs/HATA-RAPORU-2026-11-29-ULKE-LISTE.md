# Ülke kanal listeleri karışıyor — kök neden ve düzeltme (29 Kasım 2026)

**Şikayet:** "ABD'ye baktım, sonra Almanya'ya baktım, kanallar aynı."
**Cihaz:** 2506BPN68G (Android 16, 1280×2772), UMAY Multi TV 10.10 (119).

---

## 1. Önce veri katmanı denetlendi — sunucu sağlam

`https://umay-multi-tv-gq3zer.freebuff.site/good/<cc>.json` (uygulamanın indirdiği liste):

| Ülke | Kanal | İlk 3 |
|---|---|---|
| ABD (us) | 290 | 30A Darcizzle Offshore · 30A Georgia Hollywood Review · 30A Golf Kingdom |
| Almanya (de) | 120 | 3sat · Adria Music Television · Adventure Earth |
| Fransa (fr) | 120 | 6ter · 13eme Rue · 20 Minutes TV |
| İngiltere (gb) | 115 | Aaj Tak · Aastha UK · Aastha International |
| Türkiye (tr) | 127 | TRT Haber · ATV · TRT 1 |
| Azerbaycan (az) | 3 | Ayaz TV · Kanal S · KN Music TV |

Adres kesişimi: **de–us 3/120-290, fr–us 1/120-290, gb–us 4/115-290.** Yani listeler ülkeye
göre gerçekten ayrı; sunucuda karışma yok.

## 2. Kök neden — liste sırası kaydı ülke ayrımı yapmıyordu

- `Prefs.setOrder(c, tab, urls)` sırayı **`"ord:" + sekme`** anahtarına yazıyordu (`ord:Tümü`).
  Ülke kodu anahtarda yok.
- `ChannelFilter.order()` bu kaydı her ülkede uyguluyor: kayıtta **olan** kanallar kayıttaki
  sırayla **en başa**, olmayanlar sona düşüyor.
- v10.05'ten beri `ChannelRepo.appendIntl()` her ülkenin listesine aynı 8 uluslararası kanalı
  ekliyor (TRT World, DW English, France 24 ×4, NASA TV, Red Bull TV). Bu 8 adres **her ülkede
  ortak** olduğu için, bir ülkede kaydedilmiş sıra diğer ülkede tam olarak bu kanalları tepeye
  çıkarıyordu.

Sonuç: Almanya listesinin başında `TRT World`, `DW English`, `France 24…` görünüyordu — yani
ABD'de görünenle aynı kanallar. "Önceden böyle değildi" demenin sebebi de bu: ortak paket
10.05'te eklendi, şikayet ondan sonra ortaya çıktı.

**İkinci belirti (aynı neden):** numaralar sırayla gitmiyordu. Ekranın ilk satırı `№119 TRT World`,
Türkiye'de ilk satır `№2 TV8` iken ikinci satır `№1 ATV` idi. Numaralar liste sırasına göre
veriliyor, görüntü ise `ord` sırasına göre diziliyordu.

## 3. Düzeltme (10.10 altında, sürüm numarası artırılmadı)

`Prefs.java`
- Sıra anahtarı ülke kodunu içeriyor: **`ord:<cc>:<sekme>`** (`ord:de:Tümü`).
- Yeni `migrateOrderPerCountry()`: eski ülke ayrımı olmayan `ord:...` kayıtları bir kez silinir
  (`ordCountryRev`). Böylece güncelleme sonrası eski kayıt kimsenin listesini bozmaz.
- `MainActivity.onCreate` içinde çağrılıyor (numara taşımasının yanında).

`CountryRepo.java`
- `niceGroup()`: sunucudan `"Undefined"` gelen grup etiketi artık **"Genel"**; `"General"` da
  "Genel" oluyor. (Almanya'da 31, Fransa'da 14 kanal ham "Undefined" etiketiyle görünüyordu.)

## 4. Cihazda doğrulama (gerçek telefon, adb + ekran)

| Adım | Sonuç |
|---|---|
| Güncelleme sonrası Türkiye | `1 ATV · 2 TV8 · 3 Show TV · 4 Kanal D · 5 TRT Haber` — numaralar sıralı, eski global sıra silinmiş |
| Almanya | `1 3sat · 2 Adria Music Television · 3 Adventure Earth · 4 Alex Berlin · 5 Allgau TV` (Almanca kanallar, sıralı) |
| ABD | `1 30A Darcizzle Offshore · 2 30A Georgia Hollywood Review · 3 30A Golf Kingdom …` |
| Almanya'da **Düzen → Alex Berlin'i en üste al** | Almanya: Alex Berlin ilk sırada |
| Aynı anda ABD'ye geç | ABD listesi **değişmedi**, hâlâ `1 30A Darcizzle Offshore` |
| Almanya'ya geri dön | Almanya kendi sırasını korudu (Alex Berlin üstte) |
| Test sırası geri alındı | Almanya yeniden `1 3sat …` |
| `bash tools/check-all.sh --skip-build` | `SONUC: TEMIZ (10.10)` · 429 dosya · 7866 sınıf · imza aynı |

## 5. Kalan notlar (düzeltilmedi, bilinçli)

- **Kanal numarası = kanalın kimliği.** Kullanıcı "Düzen" ile sırayı değiştirdiğinde numaralar
  yerinde kalır (kumandayla `No` girerek bulma bozulmasın diye). Bu yüzden elle sıralanmış bir
  listede ilk satır `№4` olabilir. İstersen "sıraya göre yeniden numarala" seçeneği eklenebilir.
- Sunucudan gelen bazı grup etiketleri hâlâ İngilizce (`Lifestyle`, `Entertainment;News`,
  `Outdoor`). Listeyi karıştırmıyor; istenirse `niceGroup` genişletilir.
- Her ülkenin sonunda duran 8 kanallık **"Uluslararası"** paketi tasarım gereği ortaktır
  (10.05 / Paket B). Ülke listesinin başında değil, en sonunda durur.
- Play'de 10.10 (119) incelemesi sürdüğü için sürüm numarası artırılmadı; düzeltme kaynakta ve
  bu APK'da. Yeni AAB, inceleme sonucu gelince 10.11/120 olarak paketlenmeli.
