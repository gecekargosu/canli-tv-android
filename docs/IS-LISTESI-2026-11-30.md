# UMAY Multi TV — İş listesi (gelir öncelikli)

Tarih: 30 Kasım 2026 · Durum: **v10.21 (kod 130)** · Önceki listeler: `is-listesi.md`,
`MASTER-IS-LISTESI-2026-11-24.md`, `REKLAM-ESLESME-PLANI.md`

Kural: bir madde ancak **kodda/cihazda doğrulandıysa** ✅ olur. Dışarıya (Google,
AdMob konsolu, alan adı, hosting) bağlı olanlar ⛔, kısmen bitenler ◐ yazılır.

---

## 0.1 — En güncel durum: v10.21 turu (30 Kasım 2026 akşamı)

Aşağıdaki 1–6 numaralı bölümler 30 Kasım **sabahı** durumudur. O günden sonra
yapılanlar ve kalanlar burada:

| # | İş | Durum | Kanıt |
|---|---|---|---|
| N-1 | **Ülke listesinde İsrail → Filistin** | ✅ | `Countries.LIST`'te `ps / Filistin / Palestine`; `il` satırı yok. Eski `il` seçimi `Prefs.country()` içinde otomatik `ps`'e taşınır |
| N-2 | **Filistin kanalları (önemliler başta, çalışır)** | ✅ | 13 kanal: Filistin TV, Filistin Mubasher, Filistin Bugün, Ma'an TV, Al Najah, Musawa, Wattan, Qudsuna, Falastini, Rajeen, Al Madina, Kur'an Radyo Nablus, Radio Albalad. 21 adres tek tek segment seviyesinde test edildi: 3'ü 403/404 (Kolalnas, Nablus, Palestine Edu). Listeye **13'ü** alındı; Al-Aqsa bağlantılı Seraj, etiketiyle uyuşmayan Fajer TV ve yalnız HTTP (cleartext) yayın yapan Ajyal/Watar alınmadı (uygulama HTTPS dışına izin vermiyor). Cihazda: Ülke → **Filistin 13 kanal · hazır**, Filistin TV **oynadı**, 3'lü ekranda 3 kanal aynı anda oynadı |
| N-3 | **Filistin listesi gömülü** | ✅ | `assets/ps.m3u` (+ `site/public/good/ps.json`, `index.json`'a `ps`, `il.json` silindi). İnternet olmadan da liste dolar |
| N-4 | **Çoklu ekranda ölçek bozulması** | ✅ | Kök neden: `MultiActivity.Slot` ham `SurfaceView` kullanıyordu; ExoPlayer görüntüyü yüzeye **gerdiriyordu**. Artık `AspectRatioFrameLayout` (16:9, ortalı) + `onVideoSizeChanged`. Cihazda 1 pencere ve 3 pencere 16:9 doğrulandı |
| N-5 | **Liste otomatik yenileme (15 dk)** | ✅ | `ListRefresh.java`; `MainActivity.onResume` → internet varsa indirir, listeyi tazeler. TR gömülü olduğu için indirmez |
| N-6 | **Mağaza açıklamasında "farkımız"** | ✅ metin hazır | `docs/play/magaza-kaydi.md` → "NEDEN UMAY MULTI TV?" bölümü (abonelik yok, hesap yok, 1–4 pencere, PiP, arka plan sesi, veri tasarrufu, 8 dil) |
| N-7 | **AAB / Play yükleme** | ⏸️ kullanıcı kararı | "Tüm güncellemeler bitene kadar Play'e yükleme yapılmayacak." Yerelde APK 10.21 hazır; AAB bu turda üretilmedi |
| N-8 | **EPG (şimdi/sırada)** | ⛔ veri kaynağı yok | Program akışı verisi olmadan "şimdi/sırada" yazmak uydurma olur. Kendi JSON formatı + n8n üretimi planı duruyor; yayıncı akışı/XMLTV kaynağı bulunana kadar yapılmıyor |
| N-9 | **Siteye ps.json/ps listesi** | ✅ | `sites_deploy` (production) yapıldı: `.../good/ps.json` → **200 application/json**, `index.json` içinde `ps` var, `il.json` → **404** |
| N-10 | **Açık test başlatma** | ⛔ **şu an mümkün değil** | Google: "Open testing becomes available after you gain production access." Yeni kişisel hesapta önce 12 tester × 14 gün kapalı test → üretim erişimi başvurusu. Onaydan sonra açık test Play'de görünür, linke tıklayan herkes katılır |
| N-11 | **Dahili uygulama paylaşımı** | ◐ teknik olarak yapılabilir | Mağaza kaydı, herkese açık arama, yorum ve gelir **yok**; yalnız linkle kurulum. Arkadaşlar canlı reklam birimlerine tıklarsa **geçersiz trafik** riski → paylaşım APK'sı test reklamıyla üretilmeli |
| N-12 | **Reklam geliri ne zaman başlar** | ⛔ üretim öncesi yok | AdMob: uygulama **yayında + desteklenen mağazaya bağlı** olmalı ve "app readiness" incelemesinden geçmeli. Test moduna alınan sürümler **demonetize** (gelir yok) |
| N-13 | **ASO (arama kelimeleri)** | ✅ metin hazır, etiketler Console'da seçildi (N-14) | Play'de serbest anahtar kelime alanı **yok**; başlık (30) + kısa açıklama (80) + uzun açıklama (4.000) + **5 etiket** + 8 dilli kayıt indekslenir. 8 dilde başlık/kısa açıklama `docs/play/magaza-kaydi.md` bölüm 3b'de |

| N-14 | **Play Console etiketleri** | ✅ | "Etiketleri yönet" açıldı: **hiç etiket seçili değildi (0/5)**. Serbest metin yok, 171 hazır Türkçe etiketten seçiliyor. **Canlı televizyon · TV · Radyo · Video akışı · Spor** işaretlenip *Uygula*'ya basıldı; sayfada artık `Canlı televizyon, Radyo, Spor, TV, Video akışı` yazıyor |
| N-15 | **GitHub'a son hâl** | ✅ | `3a018a1` → `main` push edildi (44 dosya, 0,6 MB; APK/zip'ler .gitignore gereği dışında). `gh release create v10.21` + `CanliTV.apk` eki; indirme linki 200 / 4.322.030 bayt |
| N-16 | **Sitede indirme linki** | ✅ | `/indir` artık **v10.21** APK'sına gidiyor (eskiden v9.93'tü); production'a deploy edildi (`deploy-apk-1021-20261130-b2`), sayfa 200, bağlantı doğrulandı |
| N-17 | **İkon araştırması + yeni tasarım** | ✅ tasarlandı, uygulanmadı | "canlı tv" ilk 10 sonucun ikonları incelendi: 7/10 koyu zemin, tek vurgu rengi, kelime markası ("TV", "NOW", "AZ"), antenli TV veya play üçgeni. Yeni ikon `docs/play/ikon-yeni-512.png` + `ikon-yeni-1024.png`; uygulama ikonu değiştirilmedi |
| N-18 | **Kalite sinyalleri (Google'ın baktığı ölçümler)** | ✅ | targetSdk **36**, minSdk 26, `usesCleartextTraffic=false`, `allowBackup=false`, 9 izin (hepsi işlevsel), APK **4,32 MB** / 417 dosya / 7.350 sınıf / 1 dex, soğuk açılış **151–199 ms** (Play'in "yavaş açılış" eşiği 5 s) |
| N-19 | **Cihazda ülke testi (TR/ABD/DE/RU/CH/IE)** | ✅ | TR 120, ABD 263, Almanya 113, Rusya 112, İsviçre 55, İrlanda 7 kanal. Her ülkeden bir kanal açıldı: ABD 30A Darcizzle, DE 3sat, RU 3ABN Russia, CH 3sat → görüntü 16:9, ortalı, `ExoPlaybackException` yok. Rusya/İsviçre indirilince listenin başındaki "hazır" grubuna taşındı |

| N-20 | **Spor her ülkede** | ✅ | 55 ülke listesi tarandı: **24 ülkede hiç spor kanalı yoktu** (ae, al, az, bd, dk, dz, ee, eg, fi, gr, hr, id, ie, jp, kr, kz, lb, ng, ph, ps, qa, sa, ua, vn). Önce ülkenin kendi iptv-org listesindeki spor adayları gerçek oynatma zinciriyle denendi; açılan yoksa **FIFA+, Red Bull TV, Sport1 (DE), Trace Sport Stars** paketi eklendi (dördü de probe'dan geçti). `_build/spor-ekle.py` + `_build/spor-paket2.py`; son tarama: **SPORSUZ ÜLKE: yok**. Uygulama tarafında değişiklik gerekmedi: liste 15 dakikada bir otomatik tazeleniyor (`ListRefresh`), grup adı `Spor` olarak eşleniyor |
| N-21 | **Play etiketleri canlı doğrulama** | ✅ | Console → Mağaza ayarları → Etiketler satırı: `Canlı televizyon, Radyo, Spor, TV, Video akışı`. "Etiketleri yönet" diyaloğunda 5 satır **seçili** göründü; diyalog metni: "…**5 etiket** ekleyin". Yani **6-7 etiket mümkün değil, üst sınır 5**; mevcut 5'li set alternatif aramaları da kapsıyor |
| N-22 | **Site gerçek tanıtım sayfası** | ✅ | `site/public/index.html` gizlilik metninden tam tanıtım sayfasına çevrildi: hero + indirme, 5 rakam şeridi, 12 özellik kartı, çoklu ekran bölümü, 6 gerçek ekran görüntüsü galerisi (`site/public/ekran/*.jpg`), "Spor her ülkede" bölümü, kurulum adımları, 6 SSS, YouTube + Instagram bağlantıları, alt bilgi. Production deploy: `deploy-site-spor-20261130-a3` → **succeeded**; `/` 200, `/ekran/*.jpg` 200 |
| N-23 | **İkon: 8 aday tasarım** | ✅ tasarlandı, uygulanmadı | `docs/play/ikon-aday/aday-1…8.png` (1024²). Ortak dil: lacivert zemin + neon cyan/turuncu, TV gövdesine **gömülü radyo** (ayar düğmesi/ızgara), 3 ekran (çoklu ekran vurgusu). 2 ve 4 numaralı adaylarda 3 ekran + radyo birlikte; 7 sade ve 48 px'te en okunaklısı |

| N-24 | **İkon uygulandı (v10.22)** | ✅ | Seçilen aday-2 (turuncu retro TV + 3 ekran + radyo paneli) işlendi: `_build/ikon-uret.py` → `res/mipmap-{mdpi..xxxhdpi}/ic_launcher.png` + `res/drawable-*/ic_launcher_foreground.png` (adaptive, %62 güvenli alan) + `res/values/colors.xml` (`#010920`). Vektör `ic_launcher_foreground.xml` kaldırıldı. `bash build.sh` → BUILD SUCCESSFUL, **4.512.830 bayt**, `verify-apk.py` → **TEMİZ (10.22 / 131)**, 426 dosya, 7.350 sınıf (kod kaybı yok). Telefona kuruldu, ana ekranda yeni ikon göründü |
| N-25 | **v10.22 yayını** | ✅ | `releases/v10.22/` (APK + AAB 7.577.449 bayt + sürüm notu), GitHub `v10.22` release (APK eki indirilebilir), site `/indir` v10.22'ye bağlandı |
| N-26 | **Site: İngilizce + düzeltmeler** | ✅ | `/en/` tam İngilizce sayfa (ayrı `site/public/en/index.html`), iki sayfada TR/EN geçişi, ortak `stil.css`. Uzayan/gerilmiş ekran görüntüleri kaldırıldı: "Dört kanal" ve "Spor" bölümleri artık **temsili CSS görselleri** (4 pencere + gerçek kanal adlarıyla liste); galeride yanıltıcı "çoklu ekran" görüntüsü çıkarıldı (o görüntü tek kanal oynatıcısıydı), yerine Almanya listesi. `/` 200, `/en/` 200, `/stil.css` 200 |

Denetim: `bash check-all.sh --skip-build --allow-shrink` → **SONUC: TEMIZ (10.21)**, APK 4.322.030 bayt, 7.350 sınıf, imza `f3996c67…`.

---

## 0. Sayaç

| Durum | Adet |
|---|---|
| ✅ Bitti (dosya/kod hazır) | 6 |
| ◐ Devam eden | 3 |
| ⛔ Dışarıya bağlı (senin hesabın/hosting) | 11 |
| ⏳ Sırada | 16 |

---

## 1. P0-A — ÖNCE BUNLAR (Play kaydı + alan adı)

30 Kasım akşamı canlı kontrol sonucu:

- `https://www.ngd.com.tr/` → **200 OK** (Cloudflare arkasında, PHP/CMS hosting).
- `https://www.ngd.com.tr/app-ads.txt` → **404** (dosya yok).
- `turuncuzebra.com` → **TURKTICARET.Net park sayfası**; 443 ve 21 portları kapalı.
  Hosting/DNS açılmadan oraya hiçbir dosya konulamaz.

**Sonuç:** Play'de "Geliştirici web sitesi" alanına şimdilik `https://www.ngd.com.tr`
yazılacak. AdMob app-ads.txt'i o alan adının kökünde arar; turuncuzebra.com açılınca
alan adı değiştirilip doğrulama yenilenir.

| # | İş | Durum | Kim |
|---|---|---|---|
| A-01 | **Play Console'da uygulama oluştur** (paket `com.cengiz.canlitv`, kapalı test yeterli). | ✅ yapıldı: uygulama var, **Kapalı test**, 15 cihaz, 12 tester 2 gündür kayıtlı, Play app id `4972706969921180568` | Sen |
| A-02 | **ngd.com.tr köküne app-ads.txt + sayfalar** | ⛔ **imkânsız çıktı**: panelin dosya yöneticisi yalnız `/dosyalar`'a yazıyor, `.txt` orada **403**, `.html` yüklemesi reddediliyor. Hosting desteği açmadan olmaz — **artık gerekli de değil** (A-03) | — |
| A-03 | **app-ads.txt doğrulaması** | ✅ Play'de geliştirici sitesi zaten `https://umay-multi-tv-gq3zer.freebuff.site` ve orada app-ads.txt **200 / text/plain**. AdMob app-ads.txt ekranı: **Sorguların %100'ü app-ads.txt buldu, hesaplar yetkili** | Doğrulandı |
| A-04 | Play Console → geliştirici sitesi / gizlilik URL'i | ✅ geliştirici sitesi alanı **dolu** (`freebuff.site`). Gizlilik URL'i mağaza girişinde ayrıca kontrol edilecek | Sen |
| A-05 | **AdMob → Uygulamalar → UMAY Multi TV → Uygulama ayarları → mağaza bağlantısı** | ⛔ **denedim, yapılamıyor**: "Ekle" → paket adı `com.cengiz.canlitv` ve Play URL'si ile arama → **"Uygulamanızı bulamıyor musunuz?"**. Sebep: Play mağaza sayfası halka açık değil (kapalı test, `play.google.com/...id=com.cengiz.canlitv` → 404). Play'de **açık test** ya da üretim yayını olmadan AdMob mağazayı göremiyor | Play'de açık test/üretim sonrası tekrar denenir |
| A-06 | **Reklam birimleri** | ✅ **7 birim (30 Kasım gece)**: banner `/6107956695` + `/9261384013` · geçiş `/6126022588` + `/9015513998` · ödüllü `/4812940915` · native `/1654356731` + `/8552479568`. **v10.14 (123)** APK çıktı, native fallback eklendi | Bitti |
| A-07 | **Mağaza/ngd işleri** | ⏸️ **ASKIDA** (kullanıcı kararı): ngd.com.tr bırakıldı, **turuncuzebra.com açılınca** oraya kurulacak. app-ads.txt zaten doğrulandığı için acil değil | Bekliyor |
| A-08 | **Üretime başvuru** | ⏳ 12 tester **14 gün** dolunca (30 Kasım'da 2. gündü) → **11-12 Aralık**. Üretime çıkınca AdMob mağaza bağlanır, sınırlı sunum kalkar | Takvim |
| A-09 | **Mağaza girişi (store listing)** | ✅ **VAR ve etkin** (Play → Kullanıcı sayısını artırın: "Varsayılan giriş etkin", dönüşüm %86,67, 23 cihaz gösterimi) | Bitti |
| A-10 | **Native kart ×2 (8. ve 20. kanal)** | ✅ v10.15: `ChannelAdapter` iki yuva, `NativeCard` yuva başına ayrı reklam nesnesi + fallback | Bitti |
| A-11 | **Radyoda "🎁 15 dk" düğmesi** | ✅ v10.15: `RadioActivity` başlığına eklendi (ödüllü reklam → 15 dk reklamsız) | Bitti |
| A-12 | **eCPM tabanı (Google optimized)** | ✅ **zaten istediğimiz ayarda** — 4 birim tek tek açılıp doğrulandı (`/edit` sayfası → Gelişmiş ayarlar): banner `6107956695`, ödüllü `4812940915`, native `1654356731`, geçiş `6126022588` → hepsi "eBGBM tabanı: **Google tarafından optimize edilmiş (Tüm fiyatlar)**". Değişiklik gerekmedi | Doğrulandı |
| A-13 | **Play "Uygulama içeriği" beyanları** | ✅ 12 beyan tamamlanmış, **bekleyen yok** (Uygulama içeriği → Tamamlanması gerekenler boş, Tamamlananlar 12 kayıt, 26 Kasım) | Bitti |
| A-14 | **Yayın özeti** | ✅ Temiz: bekleyen değişiklik/gönderim yok ("Yönetilen yayınlama devre dışı") | Bitti |
| A-15 | **Telefonda kullanıcı testi (v10.15)** | ✅ Kuruldu (Xiaomi 2506BPN68G), 10.15 doğrulandı. Banner, geçiş, ödüllü ("✅ Reklamsız · 15 dk" geldi), native kart (8. kanaldan sonra MediaMarkt) çalışıyor. Geri tuşu oynatıcıdan listeye dönüyor. **FATAL/ANR yok** | Bitti |
| A-16 | **Reklam içeriği derecelendirmesi** | ✅ AdMob → Engelleme kontrolleri → Reklam içeriği derecelendirmesi: **PG (Ebeveyn Rehberliği)** seçildi, "T ve MA engelleniyor" — kaydedildi (yenilemede doğrulandı). Yetişkin/dating tarzı reklamların önü kesildi | Bitti |
| A-17 | **Oynatıcı banner döngüsü (v10.16)** | ✅ Telefonda ölçüldü: 02:37:03 banner görünür → 02:42:29 (5 dk sonra) banner **gizli** (turuncu şerit kalıyor) → 02:47 sonrası tekrar görünür. Gizli dilimde yeni reklam isteği gönderilmiyor (`AdManager.setPlayerBannerHidden`) | Bitti |
| A-18 | **Play Store güncelleme (10.16 / 125)** | ✅ AAB (7,74 MB) kapalı test (alpha) kanalına yüklendi, "Yayınlamaya hazır" → Yayın özeti → **incelemeye gönderildi** (ön kontroller çalışıyor) | Bitti |
| A-19 | **UMP / GDPR onay mesajı** | ✅ **Yayınlandı** (30 Kasım 03:26): "UMAY Multi TV - AB Riza" · İngilizce + 1 dil · uygulama UMAY Multi TV · durum **Yayınlandı**. AdMob'un istediği gizlilik politikası URL'si `https://umay-multi-tv-gq3zer.freebuff.site/gizlilik-politikasi` olarak tanımlandı. ◐ Not: "İzin vermeyin" düğmesi yalnız **İngiltere + İsviçre** için açık (AEA ülkeleri için "Diğer tüm bölgeler" anahtarı kapalı) — mesaj düzenleyicisinden 3 tıkla tamamlanacak | Yayında (küçük rötuş kaldı) |
| A-20 | **Reklam iznini geri alma girişi (v10.17)** | ✅ Kod: `SettingsActivity` → GENEL → **🔒 Reklam gizlilik tercihleri** (`AdManager.hasPrivacyOptions` → `showPrivacyOptions`). Build: BUILD SUCCESSFUL, apk 4.480.011 bayt, `check-all.sh --skip-build` → **SONUC: TEMIZ (10.17)**. Telefonda kuruldu (`versionCode=126`, `versionName=10.17`), satır görünüyor, dokununca çökme yok (TR'de "Bu bölgede gerekli değil" davranışı). AAB üretilmedi/Play'e yüklenmedi (10.16 incelemesi iptal olmasın) | Bitti |
| A-06 | **AdMob'da 6 birim aç** (banner ×2, geçiş ×2, ödüllü ×1, native ×1) → kimlikleri gönder. Kart/form doldurma işi; hesap sahibi olmadan açılamaz. | ⛔ hesap işlemi | Sen |
| A-07 | Kimlikler gelince: `Ads.java` listelerine ekle, `NATIVE_UNITS_REAL` doldur (native kart kendiliğinden açılır), v10.13 APK (telefon + tablet) + `check-all.sh` | ⏳ A-06'ya bağlı | Ben |
| A-08 | turuncuzebra.com'a hosting/DNS alınınca siteyi + `app-ads.txt`'i oraya taşı, Play'deki alan adını güncelle (isteğe bağlı, acil değil) | ⏳ hosting yok | Sen + ben |

---

## 1b. P0-B — GELİR (A-05 sonrası ölçüm)

Reklam eşleşmesi %26,34 · eBGPM ₺15,43 · 7,25 B istek → 1,31 B gösterim.
Sıralama "en çok para / en az risk" göre. **Bu maddelerin çoğu A-05 (mağaza bağlama)
bitmeden etki göstermez** — kısıt kalkmadan istekler dolmuyor.

| # | İş | Durum | Kim |
|---|---|---|---|
| R-01 | **"Sınırlı reklam sunumu"nu kaldır**: AdMob → Uygulamalar → UMAY Multi TV → Uygulama ayarları → Play mağaza kaydını bağla (paket `com.cengiz.canlitv` + mağaza linki). Kaldırma 24-48 saat sürer. Kod bunu aşamaz. | ⛔ Play yayını şart | Sen |
| R-02 | **app-ads.txt doğru kökte**: canlı alan adı **ngd.com.tr** olduğu için dosya `https://www.ngd.com.tr/app-ads.txt` adresinde olacak (paket `ngd-yukle/`). `www`'suz adres 301 ile www'ya gidebilir, **404 olmamalı**. AdMob → app-ads.txt sekmesi "doğrulandı" demeli (24 saate kadar). | ◐ dosya hazır, A-02'de yüklenecek | Sen |
| R-03 | **Çok birim (mediation-lite)**: aynı formatta 2-3 birim daha aç → `Ads.java` listelerine ekle. Kod hazır (NO_FILL'de sıradaki birim anında denenir). | ◐ kimlik bekliyor | Sen + ben |
| R-04 | **Native kart altyapısı** (kanal listesinde 8. kanaldan sonra). Kod yazıldı (`NativeCard.java`), release'de **kapalı**; AdMob'da "Native" birimi açıp kimliği `Ads.NATIVE_UNITS_REAL` listesine ekleyince kendiliğinden açılır. Native eBGPM banner'ın 2-3 katı. | ◐ kimlik bekliyor | Sen + ben |
| R-05 | **Gerçek mediation** (AppLovin veya Pangle + AdMob mediation grubu). Doluluk %26 → %50+ bandına çıkaran asıl adım; ağ hesabı gerekiyor. | ⏳ hesap yok | Birlikte |
| R-06 | **Ödüllü reklamı daha çok göster**: ödüllü en yüksek eBGPM'li format. Şerit her ekranda var; sırada "ödül süresi bitince bir kez nazik teklif" var (zorlamasız). | ⏳ | Ben |
| R-07 | **Ölçüm**: AdMob → Reklam etkinliği'nde birim bazında doluluk; uygulama içi Ayarlar → reklam tanılama. 3 gün sonra eşleşme oranı yeniden okunur (hedef %40-55). | ⏳ 3 gün sonra | Sen |
| R-08 | **"Reklamsız / Pro" tek seferlik satın alma** (`Billing` altyapısı var). Play'de ürün oluşturulunca açılır; reklam gelirine ek ikinci kanal. | ⛔ Play ürünü | Sen |

**Kural (değişmedi):** video ekranında banner yok, izlerken tam ekran reklam yok,
açılış (app open) reklamı yok. Bunlar geliri biraz artırır ama puanı düşürür.

---

## 2. P1 — Play yayını (turuncuzebra.com oturunca)

| # | İş | Durum |
|---|---|---|
| P-01 | Site kökünde `app-ads.txt` + `gizlilik-politikasi.html` + `kullanim-kosullari.html` + `telif-bildirimi.html` yayında olsun (uygulama içi bağlantılar buralara bakıyor) | ⏳ |
| P-02 | Play Console: geliştirici web sitesi = `https://turuncuzebra.com`, e-posta = `info@turuncuzebra.com` | ⏳ |
| P-03 | Play mağaza kaydı: başlık ≤30 karakter, kısa açıklama ≤80, tam açıklama, 4-8 ekran görüntüsü, özellik grafiği 1024×500, ikon 512×512 | ⏳ |
| P-04 | Veri güvenliği formu (AD_ID, reklam, ağ trafiği, çökme günlüğü) + UMP rıza beyanı | ⏳ |
| P-05 | İmza: Play App Signing + yükleme anahtarı; halka açık APK bağlantısı Play'e geçince kaldırılır | ⏳ |
| P-06 | Kapalı test (12 tester / 14 gün) → üretim | ⏳ |
| P-07 | GitHub: depo herkese açık kalacaksa `keystore.properties`, `site/.secrets/*` git dışında olmalı (kontrol edildi: `keystore.properties` var, `.secrets` klasörü `.gitignore`'da mı → doğrulanacak) | ⏳ |

---

## 3. P2 — Ürün (kullanıcıyı elde tutma = dolaylı gelir)

| # | İş | Neden |
|---|---|---|
| U-01 | **Ölü kanal otomatik ayıklama** (haftalık sağlık taraması + `known-good` listesi zaten var; sıklığı cron'a bağla) | "Kanal açılmıyor" en çok şikâyet |
| U-02 | **ExoPlayer (Media3) geçişi** + tampon/kalite düşürme | Takılma şikâyeti; en büyük teknik iş |
| U-03 | **EPG** ("şu an ne var") | Kullanım süresini artırır |
| U-04 | **Hatırlatıcı** (program başlayınca bildirim) | Geri dönüş sebebi |
| U-05 | **Widget** (favori kanal tek dokunuş) | Açılış sayısı = gösterim |
| U-06 | **Kendi M3U/URL listesini ekleme** (TV ayağı; radyoda var) | Oynatıcı modeli, güçlü elde tutma |
| U-07 | **Çocuk modu** (yaş filtresi + kilit) | Aile kullanımı, Play'de "Çocuklara uygun" rozeti |
| U-08 | **302 çevrilmemiş metin** + Arapça RTL yerleşimi | Yabancı pazar |
| U-09 | **Ana ekranda "son izlenenler" şeridi** (zaten "Son" sekmesi var; ana ekrana taşınacak) | Tek dokunuşta devam |

---

## 4. P3 — Teknik borç / sağlamlık

| # | İş | Not |
|---|---|---|
| T-01 | `minifyEnabled true` + R8 kural kontrolü (release küçültme açık; native/ads sınıfları korunuyor mu test edilecek) | Yeni native kodu için risk |
| T-02 | İmza şifresi rotasyonu + şifrelerin depodan çıkarılması | Güvenlik |
| T-03 | WakeLock/WifiLock zaman aşımı, ses odağı kenar durumları | Pil |
| T-04 | `strings.xml` yerine mevcut `Lang.t` tablosunu tamamlama (302 eksik metin) | Yerelleştirme |
| T-05 | `check-all.sh` denetimine `NativeCard`/`Ads` native kuralları eklenecek | Süreklilik |
| T-06 | Yedekleme: favoriler/ayarlar dışa-içe aktarma | Kullanıcı isteği |

---

## 5. Yeni ürün fikirleri (ayrı oturum — gelir çeşitlendirme)

Bunlar UMAY Multi TV'ye eklenmeyecek; **turuncuzebra.com altında yeni uygulama**
olarak değerlendirilecek. Karar kriteri: "küçük geliştirici tek başına 2-3 haftada
çıkarabilir mi + günlük açılış alışkanlığı yaratır mı".

| # | Fikir | Neden bu |
|---|---|---|
| Y-01 | **Prompt stüdyosu** (yazdığın fikri Gemini/ChatGPT/Claude için hazır prompta çevirir; şablon + kredi limiti) | Senin kendi kullanımın; AI kredisi satın alma zorunluluğu yok, tamamen cihaz içi şablon motoruyla başlar |
| Y-02 | **Günlük AI destekli "takip listesi"** (alışkanlık + hatırlatıcı + haftalık özet) | Günlük açılış; reklam için ideal |
| Y-03 | **Sosyal medya içerik takvimi** (küçük işletme için 30 günlük plan + görsel şablon) | TR'de talep yüksek, rakip az |
| Y-04 | **Ses/görüntü araç kutusu** (video → altyazı, dikey kırpma) | Kısa video patlaması; ama cihaz performansı zorlayabilir |

Not: Play Store'da "hangi kulvarda ne kadar indirme var" araştırması bu maddelerin
**ilk adımı**; sayı uydurmadan, Play'in kendi kategori listelerinden bakılacak.

---

## 6. Bu oturumda yapılanlar (v10.12)

**Son tur (30 Kasım gece — Play/AdMob/panel canlı kontrol, kod değişmedi):**

| Ne | Sonuç |
|---|---|
| Play Console | Uygulama **yayında değil ama kayıtlı**: `com.cengiz.canlitv`, Kapalı test, 15 cihaz. Mağaza sayfası `play.google.com/...?id=com.cengiz.canlitv` → **404** (kapalı test, halka açık değil) |
| Play mağaza ayarları | Geliştirici web sitesi = `https://umay-multi-tv-gq3zer.freebuff.site`, e-posta = cengizkilic1980@gmail.com |
| AdMob app-ads.txt | **%100 doğrulandı** (dosya bulundu, hesaplar yetkili) |
| AdMob uygulama onayı | **İnceleme gerekli**; mağaza bağlantısı **boş** (—). Bu madde kapanmadan "sınırlı reklam sunumu" kalkmaz |
| ngd.com.tr paneli | Dosya yöneticisi köke yazamıyor; `.txt` → 403, `.html` → yükleme reddi. FTP (21) Cloudflare arkasında kapalı. Deneme dosyası silindi |
| AdMob reklam birimleri | **6 birim açıldı**: banner ×2, geçiş ×2, ödüllü ×1, native ×1. `Ads.java` güncellendi, native kart **artık açık** |
| APK v10.13 | `bash build.sh` → **BUILD SUCCESSFUL** (2 dk 14 sn), `check-all.sh --skip-build` → **SONUC: TEMIZ (10.13)**, 4.479.471 bayt, 7.869 sınıf |

**Önceki tur (dosya hazırlığı):**

| Ne | Nerede | Doğrulama |
|---|---|---|
| ngd.com.tr yükleme paketi (`app-ads.txt` + 3 politika sayfası + proje sayfası) | `WEB Sitesi Tasarım Çalışmaları/ngd-yukle/` | Canlı kontrol: dosyalar henüz **404** (yükleme sende) |
| UMAY Multi TV proje sayfası (tek dosya, dış bağımlılık yok) | `ngd-yukle/projeler/umay-multi-tv.html` | HTML tarayıcıda açılıyor; yayına yüklenmedi |
| turuncuzebra.com sürümü + "Projeler" kartı | `turuncuzebra/projeler/umay-multi-tv.html`, `turuncuzebra/index.html` | Alan adı park halinde, yayına alınamadı |
| app-ads.txt canlı doğrulama betiği | `CANLI-TV-APP/tools/check-app-ads.sh` | Çalıştırıldı: 8 adresin 8'i şu an **YOK** (beklenen) |

**Önceki tur:**

| Ne | Nerede | Doğrulama |
|---|---|---|
| app-ads.txt turuncuzebra kökü için hazır | `WEB Sitesi Tasarım Çalışmaları/turuncuzebra/app-ads.txt` | Dosya tek satır, `pub-7629051535337276` |
| Native kart altyapısı (release'de kapalı) | `NativeCard.java` + `Ads.NATIVE_UNITS*` + `MainActivity.ChannelAdapter` | Derleme geçti; kart release'de kimlik olmadığı için **görünmüyor** (tasarım gereği) |
| Sürüm | `app/build.gradle` → `10.12 / 121` | `check-all.sh` çıktısı |
| Bu iş listesi | `docs/IS-LISTESI-2026-11-30.md` | — |

---

## 7. Sıradaki oturumun ilk 3 adımı

1. **A-01 → A-02**: Play Console'da uygulamayı aç (kapalı test yeterli) ve `ngd-yukle/`
   paketini hosting köküne at. (Kod tarafı hazır; tek eksik bu iki hesap işlemi.)
2. **A-04 → A-05**: Play'de geliştirici sitesi + gizlilik URL'i, sonra AdMob'da mağaza
   kaydını bağla. 24-48 saat bekle — kısıt bu sürede kalkar.
3. **A-06 → A-07**: AdMob'da 6 birimi aç, kimlikleri gönder → `Ads.java` listelerine
   ekleyip v10.13 APK'yı çıkarırım (telefon + tablet), native kart o zaman görünür olur.

### Kısa cevaplar (tekrar sorma)

- **GitHub linki AdMob doğrulaması için işe yaramaz** — AdMob yalnızca Play/mağaza
  kaydına ve app-ads.txt'in kökte olduğu alan adına bakar. GitHub sadece geliştirici
  güveni için faydalı, kısıtı kaldırmaz.
- **Site aktif değilken yapmak sorunu çözmez**: app-ads.txt dosyası sunucudan okunur;
  park sayfası 404 verir, AdMob "doğrulanmadı" der. Bu yüzden şimdilik canlı olan
  ngd.com.tr kullanılıyor.
- **AdMob reklam birimlerini ben açamam** — birim kimliği senin AdMob hesabında
  üretiliyor. Kodda yerleri hazır; kimlik yapıştırılınca aktif oluyor.
- **Play kaydını ben yapamam** — 25 $, kimlik/telefon doğrulaması ve senin Google
  hesabın gerekiyor.

---

## 0.2 — v10.23 turu (30 Kasım 2026, akşam)

| # | İş | Durum | Kanıt |
|---|---|---|---|
| N-27 | **Çerçevesiz yeni ikon** | ✅ | `_build/ikon-uret2.py` sıfırdan çiziyor: eski ikondaki beyaz/dış kutu ve TV'nin iç siyah paneli kaldırıldı, TV tuvalin ~%88'ini kaplıyor (anten + 3 ekran + hoparlör ızgarası + ses düğmesi + sinyal yayları, yazı yok). Çıktılar: `docs/play/ikon-v2-1024.png`, `ikon-v2-512.png`, `ikon-v2-seffaf-1024.png`; masaüstüne `umay-ikon-1024.png`, `umay-ikon-512.png`, `umay-ikon-seffaf-1024.png` kopyalandı. `res/mipmap-*/ic_launcher.png`, `res/drawable-*/ic_launcher_foreground.png` (%74 güvenli alan), `colors.xml` #0E1728, site `ekran/ikon-{512,192,64}.png` aynı scriptten |
| N-28 | **10.23 derleme + iki cihaz** | ✅ | versionCode **132** / versionName **10.23**, APK 4.490.578 bayt, imza `f3996c67…` (aynı keystore). `adb install -r` → telefon (2506BPN68G / Z5R87DU8V4LBSOVG) ve tablet (25040RP0AG / can7irbyrcztp7pb): **Success**, `versionName=10.23`, MainActivity önde, `logcat -b crash` boş, FATAL EXCEPTION **0** |
| N-29 | **Site: çoklu ekran + radyo + ülke + iki telefon** | ✅ | Hero'da iki telefon: solda gerçek liste, sağda **çoklu ekran** (üstte TRT 1 maç "FB 1-0", ortada TV8 MasterChef, altta TRT Haber son dakika). Yeni bölümler: radyo (çalan yayın + animasyonlu ekolayzer + istasyon listesi), ülke şeridi (TR 120 / ABD 263 / DE 113 / RU 112 / Filistin 13 + 55 ülke), video bölümü, turuncu **projeler bandı** (Turuncu Zebra · NGD · UMAY Multi TV). Hareket: canlı noktası nabzı, ekolayzer, hover |
| N-30 | **Tanıtım videosu (gerçek cihaz kaydı)** | ✅ | `adb screenrecord` ile telefon (720×1560) ve tablet (1280×800) kaydı; ffmpeg ile kesme + xfade geçişler + sessiz AAC. **82 sn**, 5,3 MB: liste → numarayla kanal (Kanal 6 → TRT 1) → oynatıcı → çoklu ekran (tablet) → ülke seçimi → radyo → ayarlar. Site: `/video/tanitim.mp4`, afiş `/ekran/video-poster.jpg`; telefon çerçevesi içinde oynuyor, yanında **Türkçe açıklama listesi** (zaman damgalı). Videoda yazı yok |
| N-31 | **Çoklu ekran sağlık kontrolü** | ✅/not | Tablette 3 pencere aynı anda oynuyor ve ekran kaydında görünüyor. Telefonda da 3 ayrı video çözücü 25 fps çiziyor (`MediaCodec` logu mId 2/4/6), ancak **telefonun ekran kaydı 2 pencereyi siyah** veriyor (MIUI video katmanını yakalamıyor) → video bu yüzden tablette çekildi. Uygulama hatası yok |
| N-32 | **10.23 yayını** | ⏳ | `releases/v10.23/` (APK + AAB + notlar), GitHub `v10.23` release, site `/indir` bağlantısı ve sürüm yazısı güncellendi |
| N-33 | **Kalanlar** | ⏳ | (1) Play mağaza ikonu 512 yüklemesi — dosya hazır, Console'a kullanıcı yüklüyor · (2) mağaza ekran görüntüleri 10.23'ten yenilenecek · (3) 302 çeviri + Arapça RTL · (4) UMP AEA · (5) ölü kanal taraması cron · (6) üretim erişimi sonrası AAB yükleme |

---

## 0.3 — v10.24 turu (30 Kasım 2026, gece)

| # | İş | Durum | Kanıt |
|---|---|---|---|
| N-34 | **"Bize yaz" özelliği** | ✅ | `SettingsActivity` → 💬 **Bize yaz · istek & öneri** satırı. Diyalog: mesaj kutusu + "Gönder". Gönderim `ACTION_SENDTO mailto:cengizkilic1980@gmail.com`; uygulama yoksa `ACTION_SEND` seçici. Konu: "UMAY Multi TV · istek/öneri"; gövdeye **cihaz modeli + Android sürümü + uygulama sürümü** otomatik eklenir, kullanıcı mesajı üstte kalır. Ayarlar alt listesinde satır doğrulandı (`_tmp/ayarlar-alt.txt`) |
| N-35 | **10.24 derleme + iki cihaz** | ✅ | versionCode **133** / versionName **10.24**, APK **4.491.614 bayt**, iki cihaza `install -r` → Success |
| N-36 | **Reklamları kayıt için kapatma** | ✅ | Telefon: sahip modu (Ayarlar başlığına 5 dokunuş, nokta 744,360) → reklamlar kapalı. Tablet: "Reklam izle · 15 dk reklamsız" ödüllü reklam. Kayıtlarda telefon banner'sız |
| N-37 | **Tanıtım videoları (parçalı çekim + kurgu)** | ✅ (düzeltildi) | Telefon 720×1560 / tablet 1280×650 kaynak; her özellik ayrı klip (`_build/rec_parts.py`, `rec_tablet.py`) → `_build/build_video.py` (ffmpeg: fade, drawtext yazı, zoomlu kareler). Çıktı: `site/public/video/telefon-tanitim.mp4` (**113 sn**, 540×1170, 1,8 MB) + `tablet-tanitim.mp4` (8 sn, 1280×626, 536 KB) + posterler. Sahneler: liste, favori, düzen/taşı-sil, oynatıcı, çoklu ekran, radyo, ABD listesi, ayarlar (ekonomi + 400 MB limit), bize yaz, Play'de yıldız. **Düzeltme (19:30):** tablette 4 pencere gerçekten açıldı (⊞4 düğmesi; 4 farklı kanal: atv, TV8 Survivor, Show Haber, Haber Global) ve `screenrecord` ile 26 sn kaydedildi → `tablet-tanitim.mp4` 20 sn gerçek görüntü (eskiden tek kanallı 4 kişilik program karesiydi, yanıltıcıydı). Telefon 3 ekranı ekran kaydı siyah verdiği için **12 karelik canlı seri** + xfade ile kurgulandı (3 farklı kanal). |
| N-38 | **Site: telefon + tablet video bölümü** | ✅ | `#video` yenilendi: solda telefon çerçevesinde dikey video, sağda tablet çerçevesinde 4 ekran videosu, altında zaman damgalı "Telefonda ne var?" listesi. Hero: "aynı anda 4 ekran", v10.24 rozeti. Yeni kartlar: **Ekonomi modu**, **Bize yaz**, **Play'de yıldız**; "1–4 pencere" → "Telefonda 3, tablette 4 ekran". Yayın: preview + production deploy, `/video/*.mp4` → 200 `video/mp4` |
| N-39 | **10.24 yayını** | ✅ | GitHub `v10.24` release (APK 4.491.614 bayt), `worker.js` APK_URL + `/indir` "Sürüm 10.24", EN sayfası v10.24 |
| N-40 | **Kalanlar** | ⏳ | (1) Telefonun **yatay** görüntüsü kayda alınamadı: MIUI ekran kaydı video katmanını siyah veriyor, cihaz dikey kilitli → yatay sahne videoda yok · (2) Play mağaza ikonu/ekran görüntüleri · (3) AAB yükleme (üretim erişimi) · (4) tablette 4 pencere için internet şart: yayın yavaşsa hücreler siyah kalıyor (laptop proxy denemesi: `_build/proxy.py` + `adb reverse`, uygulama proxy'yi kullanmadı) |

## 0.4 — v10.25 turu (30 Kasım 2026, akşam)

| # | İş | Durum | Kanıt |
|---|---|---|---|
| N-41 | **Dikey/yatay ekran sayısı ayrıldı** | ✅ | `MultiActivity`: `landscape()` / `maxPanes()` (yatay 4, dikey 3), `setPaneCount` kırpma, `onConfigurationChanged` (yatay başlarsa 4'e, dikeye dönünce 3'e), dikeyde "⊞4" düğmesi gizli (`refreshPaneButtons`). Telefon Z5R87DU8V4LBSOVG: dikey **3** / yatay **4** (2x2) — `_tmp/rot-telefon-portre.png`, `_tmp/rot-telefon-yatay.png`. Tablet can7irbyrcztp7pb: dikey **3** (2x2 + ses paneli) / yatay **4** — `_tmp/tab-portre2.png`, `_tmp/rot-tablet-yatay.png` |
| N-42 | **Ana sayfa: gerçek cihaz görüntüleri** | ✅ | Hero yeniden: **1 tablet + 2 telefon** (`/ekran/tablet-4.jpg`, `/ekran/telefon-3.jpg`, `/ekran/liste.jpg`), yazılar ekranların **altına** taşındı (`hero-copy`). "Maç, yemek, haber" bölümündeki CSS sahte görünüm (`mock`) kaldırıldı → gerçek telefon görüntüsü (`real-dev`). Metinler dikey/yatay'a göre güncellendi: "Telefonda dikey 3, yatay 4; tablette dikey 3, yatay 4". |
| N-43 | **10.25 yayını** | ✅ | versionCode **134** / versionName **10.25**, `verify-apk` temiz (4.492.186 bayt · 426 dosya · 7351 sınıf), GitHub `v10.25` release, AAB 7.558.197 bayt → `releases/v10.25/app-release.aab`, `worker.js` APK_URL v10.25 + `/indir` "Sürüm 10.25" |
| N-44 | **Araç düzeltmesi** | ✅ | `_build/ui.py` `nodes()`: dump öncesi eski `/sdcard/ui.xml` siliniyor — dump başarısız olunca **bayat ekran** okunuyordu (tablette "▦ bulunamadı" yanlış alarmı). Yeni `_build/check_rotate.py` + `_build/peek.py`. |
| N-45 | **Kalanlar** | ⏳ | (1) Play mağaza ikonu (512) + ekran görüntüleri (2) AAB'yi Play Console'a yükleme + inceleme (bende Play kimliği yok) (3) Telefon yatay video sahnesi hâlâ yok (MIUI video katmanı siyah) |
| N-46 | **Tablet dikey yerleşimi elden geçti (kullanıcı geri bildirimi)** | ✅ | Eski: 2x2 ızgara + sağda "3 EKRAN · SES KONTROLÜ / 1-2-3 ekran" paneli — dikeyde yarısı boş görünüyordu. Yeni: **dikeyde 1-3 ekran alt alta tam genişlik**, yatayda yan yana; yatayda 4 → 2x2. Panel metodu tamamen kaldırıldı (dikeyde "⊞4" düğmesi de gizli). Kanıt: tablet `_tmp/tab-dikey-final.png` (3 kanal alt alta, tam genişlik) + `_tmp/tab-yatay-final2.png` (4 kanal 2x2, ⊞4 seçili); telefon `_tmp/ph-yatay2.png` (4 kanal 2x2). |
| N-47 | **Telefon yatay 4 ekranda anfi paneli** | ✅ | `AmpPanel.java`: LED VU metre (akan veri hızına göre), canlı KB/s yazısı, yuvarlak hoparlör düğmeleri (tek pencereyi dinle / tümünü sustur), ızgara, o an oynayan kanal listesi (dokun → o pencere sesli), "4 KANAL · CANLI". `MultiActivity` yalnızca **telefon + yatay + 4 ekran** durumunda kuruyor: kanallar `align(START/END)` ile kenarlara yaslanıyor, `fitAmp()` panel genişliğini `W - 2*(H/2*16/9)` ile hesaplayıp ekran ölçüsüne göre ölçekliyor (0/500/1400 ms'de 3 kez ölçüm). Kanıt: `_tmp/amp6.png` (2772×1280, panel ortada ~750 px, kanallar kenarda) |
| N-48 | **Yeni logo** | ✅ | `tools/make_icon.py` (PIL, 3× supersample): sade retro TV — yeşil saha penceresi + mavi yayın penceresi (▶), kalın anten + turuncu uçlar, sinyal yayları, hoparlör ızgarası, ses düğmesi. Tüm mipmap'ler (`48–192 px`), adaptive `ic_launcher_foreground` (108dp tuval, %60 güvenli alan), `site/public/ekran/ikon-{64,192,512}.png`, `site/public/img/logo-512.png`, `_tmp/logo-1024.png`. 48 px'te okunurluk kontrol edildi. |
| N-49 | **10.26 yayını** | ✅ | versionCode **135** / versionName **10.26**, `verify-apk` temiz (4.407.362 bayt · 426 dosya · 7356 sınıf), GitHub `v10.26` (APK + AAB 7.477.390 bayt), `releases/v10.26/`, `worker.js` APK_URL v10.26, sitede v10.26 rozeti |
