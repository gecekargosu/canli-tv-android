# Reklam eşleşme oranını yükseltme planı (%26 → hedef %55-70)

Tarih: 30.11.2026 · Durum: kod tarafı yapıldı, konsol adımları bekliyor

---

## 1. Teşhis: sorun "az kullanıcı" değil

AdMob panelindeki sayılar: **7,25 B istek → 1,31 B gösterim → eşleşme %26,34**,
eBGPM ₺15,43.

Yani isteklerin dörtte üçüne reklam bulunamıyor. Bunun üç sebebi var ve ikisi
kodla ilgili değil:

| # | Sebep | Etki | Kim çözer |
|---|---|---|---|
| 1 | **"Sınırlı reklam sunumu"** (Ads.java yorumunda da yazılı: hesap/uygulama incelemede) | Çok yüksek | Sen (AdMob konsolu) |
| 2 | **Yalnız tek ağ (AdMob)** — mediation ağı yok | Yüksek | Birlikte (hesap + kod) |
| 3 | **Tek reklam birimi** + sadece banner/geçiş/ödüllü | Orta | ✅ Kod yapıldı (v10.11) |

Sınırlı reklam sunumu kalkmadan hiçbir kod değişikliği %26'yı %60 yapmaz.
Sıralama bu yüzden: **önce 1, sonra 2, sonra 3.**

---

## 2. Konsolda yapılacaklar (30 dakika, sırayla)

### 2.1 app-ads.txt doğru adreste mi?
- Dosya bizde var ve içeriği doğru: `google.com, pub-7629051535337276, DIRECT, f08c47fec0942fa0`
- **Kural:** dosya, Play Console'da "Geliştirici web sitesi" olarak yazılı alan adının
  **kökünde** olmalı: `https://<alan-adı>/app-ads.txt`
- Şu an yayında olduğu söylenen adres: `https://umay-multi-tv-gq3zer.freebuff.site/app-ads.txt`
  → Play Console'daki geliştirici sitesi bu alan adı **değilse AdMob dosyayı bulamaz.**
- Kontrol: tarayıcıda adresi aç, tek satır görünmeli. Sonra AdMob →
  Uygulamalar → UMAY Multi TV → **app-ads.txt** sekmesinde "doğrulandı" yazmalı.
  Doğrulama 24 saate kadar sürer.

### 2.2 Uygulamayı Play mağaza kaydına bağla
- AdMob → Uygulamalar → UMAY Multi TV → **Uygulama ayarları** → "Play Store'da
  yayında" + paket adı + mağaza bağlantısı.
- "Sınırlı reklam sunumu" uyarısının kalkması için gereken adım bu. Bağlandıktan
  sonra 24-48 saat bekle.

### 2.3 Politika kontrolü (reddedilme sebepleri)
- Geçiş reklamı **kanal değişiminde** ve kullanıcı videoyu başlatmadan önce
  çıkmamalı (şu an 3 zap + 180 sn sınırı var, uygun).
- Reklamın üstüne tıklamaya zorlayan ok/yazı olmamalı.
- Ödüllü reklam vaadi net olmalı ("15 dakika reklamsız").
- `MAX_AD_CONTENT_RATING_PG` ayarı doğru; G'ye çekme (doluluk düşer).

---

## 3. Kod tarafında yapılan (v10.11) — mediation-lite

`Ads.java` artık **her format için birim listesi** tutuyor:

```java
private static final String[] BANNER_UNITS_REAL = {
        "ca-app-pub-7629051535337276/6107956695",
        // yeni birim buraya
};
```

`AdManager` bir birim NO_FILL dönerse:
1. Aynı saniyede **sıradaki birimi** dener (15 sn beklemez),
2. Tüm birimler denendiyse üstel geri çekilmeye (15→30→60→90 sn) döner,
3. Aynı davranış geçiş ve ödüllü reklamda da geçerli (1,2 sn sonra sıradaki birim).

**Ne kazandırır:** aynı kullanıcıdan, aynı saniyede farklı talep havuzlarına istek.
Türkiye'de tek birimde doluluk %20 iken üç birimde %35-45 görülebiliyor
(AdMob birim bazında farklı reklamveren havuzları kullanır).

**Senin yapman gereken tek şey:** AdMob konsolunda aynı formatta 2-3 birim daha
açıp kimliklerini listeye eklemek. Kod tarafı hazır.

---

## 4. Sıradaki büyük kazanç: gerçek mediation

AdMob tek başına TR'de doluluk bırakıyor. Ücretsiz katılımı olan ağlar:

| Ağ | Not |
|---|---|
| **AppLovin** | TR trafiğinde güçlü, minimum gelir şartı yok |
| **Pangle (TikTok)** | TR'de agresif doluluk, genç kitle |
| **Unity LevelPlay** | Kurulumu en kolay mediation paketi |
| **Liftoff / Mintegral** | Oyun ağırlıklı ama banner'da da dolduruyor |

Kurulum sırası (birlikte yaparız):
1. Ağda hesap aç, uygulamayı ekle (paket adı + store linki).
2. AdMob → **Mediation** → yeni mediation grubu → reklam kaynağı olarak ağ eklentisini seç.
3. `app/build.gradle`'a adapter bağımlılığı ekle (örn. `com.applovin.mediation:...`).
4. Yeni sürümü yayınla, 3-5 gün veri topla, eBGPM'e göre sıralamayı ayarla.

Bu adım tek başına doluluğu %26 → %50+ bandına çekebilir; çünkü o anda AdMob
dolmazsa AppLovin/Pangle devreye girer.

---

## 5. Yerleşim (placement) tarafı — kullanıcıyı kaçırmadan gelir

| Yerleşim | Durum | Öneri |
|---|---|---|
| Kanal listesi altı banner | ✅ var | Kalsın (en az rahatsız eden) |
| Kanal listesinde **native** kart | ❌ yok | **En yüksek getirili adım**: 8. kanaldan sonra bir "önerilen" kartı. Native eBGPM banner'ın 2-3 katı |
| Kanal değişiminde geçiş | ✅ var (3 zap / 180 sn) | Kalsın; 2 zap'a düşürmek geliri artırır ama puanı düşürür |
| Video ekranı | ❌ yok (bilinçli) | Kalsın — kullanıcı burada kaçarsa her şey biter |
| Ödüllü ("15 dk reklamsız") | ✅ var | Kalsın, süreyi 20-30 dk'ya çıkarmak tekrar izlemeyi artırır |
| Açılış reklamı (app open) | ❌ kapalı | **Açma.** eBGPM yüksek ama uygulama "reklamla açılıyor" hissi verir, 1 yıldız yağar |

---

## 6. Doğrulama (değişiklikten 3 gün sonra)

AdMob → UMAY Multi TV → **Reklam etkinliği**:
- **Eşleşme oranı** %26 → hedef %50+
- **eBGPM** ₺15 → hedef ₺20+ (native + mediation ile)
- **Gösterim** 1,31 B → hedef 2 B (aynı kullanıcı, daha çok doldurma)

Uygulama içi kontrol: Ayarlar → (gizli) reklam tanılama ekranı `AdManager.report(...)`
hangi birimin neden dolmadığını yazar (`NO_FILL`, `NO_NETWORK`, `INTERNAL_ERROR`).

---

## 7. Özet — sıra

1. **Bugün:** app-ads.txt alan adını Play geliştirici sitesiyle eşleştir, AdMob'da
   uygulamayı Play kaydına bağla. (En büyük etki, sıfır kod.)
2. **Bu hafta:** AdMob'da 2-3 yeni birim aç → `Ads.java` listesine ekle (kod hazır).
3. **Sonraki hafta:** AppLovin veya Pangle hesabı + AdMob mediation grubu.
4. **Sonra:** kanal listesine native kart (en yüksek ek gelir).
