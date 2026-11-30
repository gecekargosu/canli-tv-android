# UMAY Multi TV — Tüm İşlerin Birleşik Dökümü + Yeni İş Listesi

Tarih: **30 Kasım 2026** · Sürüm: **10.18 (127)** · Kapsam: 23–30 Kasım arasındaki
**31 dokümanın** tamamı tarandı, maddeler tek listede toplandı.

Bu dosya iki işi yapar:
1. Bugüne kadar konuştuğumuz/kaydettiğimiz **her işi** tek yerde gösterir (yapılmış olsa da).
2. Yapılmayanları **nedeniyle** birlikte listeler ve **önem sırasına göre yeni iş listesi** verir.

Kural: bir madde ancak **kodda + cihazda doğrulandıysa** ✅. Dışarıya bağlıysa ⛔,
senin işinse 👤, kısmen bitmişse ◐, bilinçli ertelendiyse 🕒 yazılır.

---

## 0. Bugün yapılanlar (v10.18 / 127) — kanıtlı

| Ne | Durum | Kanıt |
|---|---|---|
| AdMob'da **4 yeni reklam birimi** açıldı | ✅ | Radyo banner `4700844983` · Banner yedek 3 `6606108548` · Geçiş yedek 3 `2279850724` · Native yedek 3 `6081822375` (AdMob → Reklam birimleri: 7 → 11) |
| **Radyo sekmesine ayrı banner** | ✅ cihazda | `Ads.RADIO_BANNER_UNITS` + `AdManager.wrapRadio`; tanılama: `13:27:40 banner doldu · …/4700844983` |
| **Aynı formatta 3 yedek birim** koda bağlandı | ✅ cihazda | Tanılama: `banner: 3 · radyo: 2 · geçiş: 3 · ödüllü: 1 · native: 3` |
| **Reklam tanılama ekranı** (son 50 olay) | ✅ cihazda | Ayarlar → 🔧 Reklam tanılama; olay günlüğü + birim listeleri + Kopyala |
| **Native kart ×2** (8. ve 20. kanal) | ✅ kodda (v10.15) | `NATIVE_AT = {8, 20}`, `NativeCard.MAX_SLOTS = 2`; cihazda kart görüldü, ikinci yuvanın bind'i bugün ekranda yakalanamadı |
| **Ödüllü reklamı görünür yapmak** | ✅ zaten vardı | Üst bar 🎁 + her ekranda turuncu "▶ Reklam izle · 15 dk reklamsız" + radyoda 🎁 15 dk + Ayarlar satırı |
| Derleme + denetim | ✅ | BUILD SUCCESSFUL · `SONUC: TEMIZ (10.18)` · 4.480.891 bayt · 4.292 dosya/8.902.278 bayt · 7.872 sınıf · imza `f3996c67…` |
| Telefonda kurulum | ✅ | `versionCode 127`, reklamlar rıza sonrası isteniyor, gerçek birim doldu (6107956695) |

Yapılmayanlar (bilinçli): açılış reklamı, video üstü banner, yüksek sabit eCPM tabanı — **açılmadı**.

---

## 1. Kaynak envanteri — hangi dosyada ne vardı?

| Dosya | Tarih | İçerik | Madde |
|---|---|---|---|
| `MASTER-IS-LISTESI-2026-11-24.md` | 24 Kas | FAZ 0–7 master | M-01…M-99 |
| `ISLER-EK-2026-11-23.md` | 23–24 Kas | EK maddeler | M-69…M-99 |
| `is-listesi.md` | 23 Kas | İlk derli toplu liste | #1–#156 |
| `KONUSMA-ANALIZI-2026-11-23.md` | 23 Kas | Konuşmalardan çıkan unutulanlar | #107–#130 |
| `ISLER-PDF-RAPOR-970.md` / `ISLER-ANTIGRAVITY-990.md` | 25 Kas | Dış rapor maddeleri | PDF-01…, ANT-01… |
| `MASTER-PLUS-2026-11-25.md` | 25 Kas | İki rapor birleşti | MP-01…MP-89 |
| `IS-LISTESI-PLAY-KONTROL-2026-11-25.md` | 25 Kas | Play kontrolü → kod karşılaştırması | K-01…K-20 |
| `YENI-IS-LISTESI-2026-11-25.md` | 25 Kas | Claude/Antigravity kıyası | MP-90…MP-103 |
| `TEKNIK-BORC-2026-11-27.md` | 27 Kas | MainActivity bölme, D-pad | — |
| `HATA-ANALIZ-RAPORU-2026-11-27.md` | 27 Kas | B-01…B-15 | 15 |
| `HATA-TOPLAMA-2026-11-27.md` | 27 Kas | Hata günlüğü altyapısı | — |
| `HATA-RAPORU-2026-11-29-ULKE-LISTE.md` | 29 Kas | Ülke sırası hatası | — |
| `ANALIZ-2026-11-29-OYNATICI-KAPAT.md` | 29 Kas | Oynatıcı kapatma/geri + 6 not | — |
| `TEST-RAPORU-2026-11-28-EMULATOR.md` | 28 Kas | Emülatör testim | — |
| `DOGRULANACAKLAR.md` | 24–27 Kas | Cihaz/hesap doğrulamaları | D-01…, P-01…, K-01… |
| `IS-LISTESI-2026-11-30.md` | 30 Kas | Gelir öncelikli liste | A-01…T-06 |
| `PLAY-CONSOLE-TARAMA` / `ADMOB-TARAMA` / `REKLAM-IYILESTIRME` / `REKLAM-ESLESME-PLANI` | 30 Kas | Panel taraması + reklam planı | — |

Toplam benzersiz madde: **~300**. Aşağıda hepsi kapatıldı/yapılmadı diye ayrıldı.

---

## 2. Tamamlananlar (özet — tekrar iş açmayalım)

**Güvenlik/uyum:** UMP rıza kapısı · gizlilik politikası gerçeğe çekildi · ipapi kaldırıldı ·
imza tek anahtar · cleartext kapalı · test modu release'te gizli · yaş beyanı 13+ ·
çocuk kanalları çıkarıldı · `app=` parametreli 6 kanal temizlendi · harici logolar kaldırıldı.

**Medya:** Tekli TV + radyo/arka plan + çoklu ekran **Media3 ExoPlayer** · hızlı zap yarışı ·
donma kontrolü · ekonomi modu gerçek ses tasarrufu · veri sayacı tüm modlarda · kayıt sağlamlaştırma.

**Liste/sunucu:** `Good` damgası · 3 seviyeli sağlık kontrolü · ülke sırası ülke başına (`ord:<cc>`) ·
`CountryRepo` sağlamlığı · ülke dizini + "yakında" · ülke/bayrak düzeltmeleri · RecyclerView geçişi.

**Reklam:** 11 birim · mediation-lite yedeği · native kart ×2 · ödüllü 15 dk · geçiş 3. zap/180 sn ·
ilk kanal reklamsız · banner kalıcı yuva + 5 dk/5 dk oynatıcı döngüsü · PG içerik sınıfı ·
UMP gizlilik tercihleri satırı · sayaç yalnız gerçek gösterimde · reklam isteği fırtınası kapandı.

**UX:** Üst bar 3 satır + odak (D-pad) · rakamla kanal açma · kapatma ✕ + geri tuşu · radyo tasarımı ·
8 dil arayüz · "bu kanal çalışmıyor" bildir · hata günlüğü + paylaş/kopyala · kapasite denetimi.

---

## 3. Yapılmayanlar — neden?

### 3a) ⛔ Dışa bağlı (koddan çözülemez)

| İş | Neden yapılmadı |
|---|---|
| AdMob → Play mağaza kaydını bağla (R-01) | Mağaza sayfası **404** (kapalı test). Üretim yayını olmadan AdMob uygulamayı bulamıyor. |
| "Sınırlı reklam sunumu"nu kaldır (A-05) | Aynı sebep; 24-48 saat inceleme sonrası kalkıyor. |
| Gerçek mediation (AppLovin/Pangle) — R-05 / M-47 | Ağ hesabı + SDK bağımlılığı yok. Kod tarafı hazır sayılır, hesap sende. |
| app-ads.txt'i turuncuzebra.com'a taşımak — A-07 / P-01 | Alan adı **park halinde**; hosting/DNS yok. ngd.com.tr köküne yazma denendi, panel izin vermedi. |
| Avukat görüşü (telif) — M-18 | Hukuki iş; ertelendi. |

### 3b) 👤 Sende olan işler

| İş | Durum |
|---|---|
| Üretime başvuru — A-08 | 12 tester **2 gün** kesintisiz; 14 gün **11-12 Aralık'ta** dolar. "Üretime başvur" şu an pasif. |
| Play ürünü: reklamsız abonelik (`umay_reklamsiz_aylik`, 20 ₺/ay) — M-48 / MP-99 | Kod + Billing hazır; **Play'de ürün tanımlı değil** → "satışta değil". |
| Yeni ekran görüntüsü seti + tanıtım videosu — M-51/M-52 | Eski görüntüler 9.87 listesini gösteriyor. |
| Data Safety / mağaza formları | 12 beyan tamam, bekleyen yok (30 Kas taraması). |
| Resend API anahtarı rotasyonu — M-01 / P-01 | Eski zip'te sızmıştı; iptal edildi mi bilinmiyor. |
| Keystore şifresi rotasyonu — M-07 / P-02 | `keystore.properties` depo dışında ✅; **rotasyon** yapılmadı. |
| AdSense ödeme eşiği | AdMob yalnız **"AdSense (Türkiye)"** bağlantısını gösteriyor; tutar `payments.google.com` iframe'inde, oturumdan okunamadı. |

### 3c) 🕒 Bilinçli ertelenen / vazgeçilen

| İş | Neden |
|---|---|
| App Open reklamı (M-46) | **Yapmıyoruz** (kullanıcı kararı + puan riski). |
| Video üstü banner, izlerken tam ekran | **Yapmıyoruz** — mağaza metni "oynatma reklamla kesilmez" diyor. |
| Sabit yüksek eCPM tabanı | **Yapmıyoruz** — doluluğu düşürür, Google optimize doğru ayar. |
| 2. zap'a düşürmek | **Yapmıyoruz** — politika/puan riski. |
| Radyo geçiş reklamı | M-70 ile kaldırıldı; yerine radyo banner + 40 dk ödüllü teklifi kondu. |
| TV leanback / Android TV bildirimi | Play dağıtımını değiştirir; ayrı karar (D-pad desteği zaten var). |

### 3d) 🧩 Yapılmadı — sırada (teknik)

| İş | Neden / engel |
|---|---|
| EPG (program rehberi) — M-57 / U-03 | Kaynak yok; kanal başına rehber verisi toplanmalı. |
| Hatırlatıcı, widget, Chromecast — M-56 / U-04/U-05 | Yeni ekran/servis işi; yayın sonrası. |
| Kendi M3U/URL ekleme (TV ayağı) — U-06 / M-17 | Radyoda var, TV'de yok; oynatıcı modeli değişiyor. |
| Çocuk modu + ebeveyn kilidi — U-07 / M-68 | Yaş beyanı 13+ yapıldı, mod yazılmadı. |
| Kalan ~303 çeviri anahtarı + Arapça RTL — M-34 / U-08 / B-09 | `check-all` 303 sarmalanmamış anahtar sayıyor; Settings diyalogları ağırlıklı. |
| Kaynak sağlık taraması + tüm kanallara yedek — MP-57 / MP-58 / M-30/M-31 | Yedek yalnız pinli 5 kanal + ilk 20'de; sunucu cron'u yok. |
| In-App Review, Analytics/Firebase, ASO — M-54/M-55/M-53 | Yeni bağımlılık + mağaza metni işi. |
| PROJECT_STATE.md, Gradle wrapper, GitHub Actions, JUnit — M-61…M-64 | Mühendislik hijyeni; sürüm çıkarmayı hızlandırır ama kullanıcıya görünmez. |
| Tablet/yatay düzen, Android 15/16 kenar durumları — M-36 / K-18 | Cihaz matrisi gerekiyor; tablet kapanması (B-14) hâlâ kök nedensiz. |
| Erişilebilirlik (TalkBack, 48dp, yazı ölçeği) — M-38 | Kısmi (48dp yapıldı); TalkBack taranmadı. |
| Dışa/içe aktarma (favoriler+ayarlar) — M-59 | Küçük ama istenmedi. |
| /indir sayfası sürümü — K-06 / MP-103 | Site 9.82'de kalmış; yayın onayı bekliyor. |
| AdMob değişiklik geçmişi, vitals, ön lansman | Bugün bakıldı: değişiklik geçmişi **10 kayıt** (23 Kas), vitals **veri yok** (eşik altı), ön lansman raporu yok. |

---

## 4. YENİ İŞ LİSTESİ — önem sırasına göre

### P0 — Bu hafta (gelir + yayın hazırlığı)

| # | İş | Kim | Ne zaman | Not |
|---|---|---|---|---|
| 1 | 10.16 (125) **onaylandı**; 10.17/10.18 AAB'sini kapalı teste yükle (`bash make-aab.sh`) | Ben + sen | Bugün/yarın | 10.16 artık "Etkin · son sürüm 125" |
| 2 | Test cihazı ekle (AdMob → Ayarlar → Test cihazları: `Z5R87DU8V4LBSOVG`) | Sen | Bugün | Geçersiz trafik riski kapanır |
| 3 | UMP "İzin vermeyin" ülke kapsamı: **Diğer tüm bölgeler** açık olsun | Sen | Bugün | 3 tık: Gizlilik → Avrupa tüzükleri → Kullanıcı seçimleri |
| 4 | 12 testerı **11 Aralık'a kadar** kesintisiz tut | Sen | 1–10 Ara | Sayaç sıfırlanırsa 14 gün baştan |
| 5 | 11–12 Aralık: **"Üretime başvur"** | Sen | 11–12 Ara | Soruları önceden oku |
| 6 | Üretim yayını sonrası AdMob → **Mağaza ekle** → 2-3 gün inceleme | Sen | Yayın +1 gün | Sınırlı sunum kalkar, doluluk artar |
| 7 | Haftalık reklam raporu kaydet (7 gün: istek/gösterim/eşleşme/eBGBM) | Sen | Her pazartesi | Trend takibi |

### P1 — Yayın sonrası ilk sürüm (10.19)

| # | İş | Neden |
|---|---|---|
| 8 | Radyo 25 istasyonu cihazda 10 dk dinleme testi (K-12) | "Radyo açılmıyor" şikâyeti tam kapanmadı |
| 9 | Kalan 303 çeviri anahtarı, önce Ayarlar diyalogları | Yabancı pazarda görünür kalite |
| 10 | Kaynak sağlık taraması + tüm kanallara yedek adres (MP-57/58) | "Kanal açılmıyor"un kök çözümü |
| 11 | Tablet/yatay düzen + Android 15/16 testi (M-36/K-18) | Tablet kapanması (B-14) hâlâ kök nedensiz |
| 12 | In-App Review + Firebase Analytics (rıza ile) | Puan + hangi ekranın para getirdiği |
| 13 | /indir sayfasını 10.18'e çek + site yayını | Şu an 9.82 gösteriyor |

### P2 — Gelir büyütme (hesap açılınca)

| # | İş | Neden |
|---|---|---|
| 14 | **Gerçek mediation** (AppLovin veya Pangle) | Tek ağın dolmadığı yerde ikinci ağ; %25 → %50+ hedefi |
| 15 | Play ürünü: reklamsız abonelik | İkinci gelir kanalı; kod hazır |
| 16 | AdMob'da 2. banner/native birimlerini ölç, düşük eBGBM'li olanı listeden çıkar | 11 birim var; hangisi kazandırıyor bakılacak |
| 17 | ABD eyalet gizlilik mesajı | 5 dakika, ileride ABD trafiği |

### P3 — Ürün/teknik borç (yayın oturunca)

| # | İş |
|---|---|
| 18 | EPG (şu an ne var) + hatırlatıcı |
| 19 | Widget / Chromecast / Android TV leanback kararı |
| 20 | TV'de kendi M3U ekleme |
| 21 | Çocuk modu + ebeveyn kilidi |
| 22 | PROJECT_STATE.md + Gradle wrapper + GitHub Actions + JUnit |
| 23 | Dışa/içe aktarma, TalkBack taraması, lint temizliği (B-11/B-12) |

---

## 5. Önerim — program tamam mı?

**Kod tarafı: evet, yayına hazır.** 10.18; reklam, radyo, çoklu ekran, hata günlüğü,
kapasite denetimi ve 11 reklam birimiyle "çalışan ürün" tanımını karşılıyor. Bugün
gerçek reklam doldu, radyo kendi biriminden doldu, tanılama ekranı çalıştı, çökme yok.

**Eksik olan üç şey kod değil:**
1. **Play üretim yayını** (11-12 Aralık) — tüm reklam gelirinin kilidi burada.
2. **AdMob mağaza bağlantısı** — yayından sonra 2-3 gün.
3. **İçerik/telif** — en büyük iş riski hâlâ hukuki, teknik değil.

Kodda kalan gerçek borç: **çeviri kapsamı (303 anahtar)**, **kaynak sağlık taraması**,
**tablet/yatay** ve **test altyapısı**. Bunlar yayını engellemiyor.

---

## 6. Sonraki oturum: A-Z hata analizi planı

1. **Statik:** `check-all.sh` + lint + `verify-apk.py` farkı; 303 anahtar ve 7 sabit metin.
2. **Yaşam döngüsü:** her ekran aç/kapa, döndürme, arka plan, PiP, reklam açıkken `AudioService`.
3. **Ağ:** uçak modu, 2G yavaş, DNS hatası, sunucu 403/404, canlı pencere hatası.
4. **Reklam:** her birim için no-fill/fallback, rıza reddi, test cihazı, ödüllü yarıda kapatma.
5. **Bellek/pil:** 30 dk izleme + 30 dk radyo, `dumpsys meminfo`, WakeLock/WifiLock.
6. **Erişilebilirlik:** TalkBack + yazı ölçeği %200 + D-pad.
7. **Çıktı:** her bulgu için tekrar üretim adımı + dosya/satır + düzeltme önerisi.
