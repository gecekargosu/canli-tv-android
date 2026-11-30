# AdMob — Tam Tarama ve Yapılacaklar (2/3)

Tarama tarihi: **30 Kasım 2026, Pazar** · Yayıncı: `pub-7629051535337276` (AdSense müşteri no: 725-759-4777)
Uygulama: **UMAY Multi TV**, `ca-app-pub-7629051535337276~5042287034` · Para birimi: **TRY ₺** · Saat dilimi: İstanbul

> Tüm sayılar panelden **okunduğu gibidir**, tahmin yok.

---

## A. ÖZET SAYILAR (30 Kas 2026 itibarıyla)

| Metrik | Değer |
|---|---|
| Bugün şimdiye kadar | **₺1,67** |
| Dün | **₺45,24** |
| Bu ay | **₺67,18** |
| Geçen ay | ₺0,00 |
| Son 7 gün istek | **8.094** |
| Son 7 gün gösterim | **1.415** |
| Eşleşme oranı | **%25,12** |
| eBGBM (eCPM) | **₺46,29** |
| Son 7 gün kazanç | **₺65,50** |
| Hesap durumu | **Onaylandı** ("reklam sunumunuz etkinleştirildi") |

**Yorum:** Gösterim/istek = **%17,5**. Yani atılan her 100 reklam isteğinden 82'si dolmuyor.
Bunun birinci sebebi aşağıdaki "Sınırlı reklam sunumu" durumu.

---

## B. BÖLÜM BÖLÜM DURUM

| # | Bölüm | Ne gördüm | Durum |
|---|---|---|---|
| 1 | **Ana sayfa** | Kurulum görevleri **3/4**. Kalan görev: **"Uygulama mağazasına bağlantı oluştur"** | ⚠️ Eksik |
| 2 | **Uygulamalar** | UMAY Multi TV · Onay durumu: **"İnceleme gerekli"** · Durum: **"Sınırlı reklam sunumu — Limiti kaldırmak için mağaza ekleyin"** · Mağaza: **— (yok)** · 7 etkin reklam birimi | ⛔ Ana darboğaz |
| 3 | **Reklam birimleri (7)** | `Liste alt banner` /6107956695 · `Banner - kanal listesi 2` /9261384013 · `Kanal gecis reklami` /6126022588 · `Gecis - kanal 2` /9015513998 · `Kesintisiz 60 dakika` (ödüllü) /4812940915 · `Native - kanal karti 1` /1654356731 · `Native - radyo karti 2` /8552479568. Hepsi: uyumlulaştırma grubu **0**, kampanya **0**; banner'larda frekans sınırı **yok** | Aktif |
| 4 | **Raporlar** | Kayıtlı rapor **yok** ("Buraya ilk gelen sizsiniz") | Boş |
| 5 | **Uyumlulaştırma** | Tek grup: **AdMob (varsayılan)**. Teklifli sistem kaynağı yok, şelale yok. 7 gün: 1,42 B gösterim / $1,29 | ⚠️ Tek ağ |
| 6 | **Kampanyalar** | "AdMob hesabınız Google Ads'e bağlı değil" | Boş (sorun değil) |
| 7 | **Politika merkezi** | "Politika ihlali sorunu yok" | ✅ Temiz |
| 8 | **Gizlilik ve mesajlaşma** | Avrupa tüzükleri: **1 etkin** (AB Rıza mesajı yayında) · ABD eyalet yönetmelikleri: **mesaj yok** · IDFA (iOS): N/A | ⚠️ ABD eksik |
| 9 | **Yayıncı verileri** | Birinci taraf kimlikler **açık**. Uygulama analizi bağlantısı (Firebase) **yok** | İyileştirilebilir |
| 10 | **Engelleme kontrolleri** | Sayfa varsayılan; reklam inceleme merkezi / kategoriler / reklam içerik derecelendirmesi seçenekleri burada | Kontrol edildi |
| 11 | **Ödemeler** | Ödeme hesabı: **AdSense (Türkiye)** bağlı | ✅ |
| 12 | **Ayarlar → Hesap** | Tutar eşiği bilgisi bu ekranda yok. sellers.json: **Gizli** · Gösterim düzeyinde gelir: **Kapalı** · Programatik sınırlı reklamlar: Açık · Tam IP paylaşımı: Kapalı | Bilgi |
| 13 | **Ayarlar → Test cihazları** | **Liste BOŞ** — kayıtlı test cihazı yok | ⚠️ Risk |
| 14 | **Labs** | Etkin deneme yok | — |
| 15 | **app-ads.txt** | Dosya canlıda: `https://umay-multi-tv-gq3zer.freebuff.site/app-ads.txt` → **HTTP 200**, 59 bayt, içerik `google.com, pub-7629051535337276, DIRECT, f08c47fec0942fa0`. Play mağaza ayarlarındaki web sitesi **aynı alan adı** | ✅ Doğru |
| 16 | **Değişiklik geçmişi** | Bu taramada açılmadı | — |

---

## C. YAPILACAKLAR (tarihli)

### 1) 30 Kasım 2026 — bugün (10 dakika, sıfır risk)
- [ ] **Test cihazı ekle** (kendi telefonun): AdMob → Ayarlar → **Test cihazları** → ekle.
      Sebep: kendi telefonunda gerçek reklam görüp yanlışlıkla dokunmak **geçersiz trafik** sayılır; hesap uyarısı alabilirsin.
      (Kodda hata ayıklama modunda Google test birimleri var, ama mağaza sürümünü kurduğunda gerçek birimler çalışır.)
- [ ] **"İzin vermeyin" ülke düzeltmesi** (önceki turdan açık kalan iş):
      Gizlilik ve mesajlaşma → Avrupa tüzükleri → **Yönet** → mesaj adı → Kullanıcı seçimleri → *İzin vermeyin* → **Seç** →
      "Diğer tüm bölgeler" anahtarı → Onayla → sağ üst **Yayınla (güncelle)**.
- [ ] **Ödeme eşiğini kontrol et:** AdMob → Ödemeler → AdSense paneline git, ödeme eşiği ve ödeme profili tam mı bak.
      (Toplam kazanç ₺67; eşik dolmadan ödeme yapılmaz — eşik tutarı AdSense panelinde yazar, buradan okunamadı.)

### 2) 1–2 Aralık 2026
- [ ] **ABD eyalet gizlilik mesajı oluştur:** Gizlilik ve mesajlaşma → ABD eyalet yönetmelikleri → **Oluştur**.
      ABD trafiği şu an çok düşük; yine de 5 dakikalık iş, ileride ABD trafiği gelirse gelir kaybını önler.

### 3) 5–6 Aralık 2026
- [ ] **Haftalık rapor kaydet:** Raporlar → "Reklam Etkinliği" → tarih aralığı son 7 gün → **Bu raporu kaydet**.
      Her hafta aynı raporu açıp eşleşme oranını karşılaştıracağız.
- [ ] **Firebase Analytics bağla** (varsa/ kurulacaksa): Yayıncı verileri → "Uygulama analizi bağlantısı".
      Kullanıcı davranışı + birinci taraf kimlik zenginleştirme → kişiselleştirme ve eBGBM artışı.
- [ ] **sellers.json'u herkese açık yap** (opsiyonel): Ayarlar → Hesap → Satıcı bilgileri → herkese açık.
      Şeffaflık, bazı alıcıların tercih ettiği ayar; gelir etkisi küçük.

### 4) Üretim yayınından SONRA (tahmini 12–19 Aralık) — EN BÜYÜK ADIM
- [ ] **Uygulamayı mağazaya bağla:** Uygulamalar → UMAY Multi TV → **Mağaza ekle** → Play mağaza bağlantısı.
      **Neden beklemek zorundayız:** Play sayfası şu an **404** (kapalı test, halka açık değil) — kontrol edildi.
      AdMob, mağazada yayınlanmamış uygulamayı bağlayamıyor/doğrulayamıyor.
      Bağlandıktan sonra AdMob incelemesi **2–3 gün** → **"Sınırlı reklam sunumu" kalkar** → eşleşme oranı yükselir.
- [ ] Bağlantıdan 48 saat sonra kontrol: Uygulamalar ekranında onay durumu "Onaylandı" olmalı.

### 5) Sürüm işi gerektirenler (10.18, Aralık ortası)
- [ ] **Uyumlulaştırma (mediation):** AppLovin / Pangle / Unity LevelPlay'den 1-2 ağ + AdMob mediation grubu + SDK adaptörü.
      Bu, koddaki tek büyük gelir kaldıracı (tek ağ → 3 ağ).
- [ ] **Native kart sayısını artır** (en yüksek eBGBM'li format, şu an 1 kart).
- [ ] **Ödüllü reklamı görünür yap:** "60 dakika reklamsız" düğmesi listeye/ayarlara; ödüllü en yüksek eBGBM.

---

## D. NOTLAR / RİSKLER

1. **"Sınırlı reklam sunumu" kalkmadan** yapılan hiçbir ayar eşleşmeyi %25'ten %50'ye çıkarmaz. Sıra: mağaza bağla → bekle.
2. AdMob'un kendi metni: *"Reklam yayınlamaya başlamadan önce uygulamaların onaylanması gerekir."*
3. **Kendi reklamına tıklama** en sık hesap kapatma sebebi. Test cihazı kaydı bunu engeller.
4. Ödeme: kazanç ₺67; AdSense eşiği dolmadan ödeme yok. Eşik ve banka bilgisi AdSense panelinde — oradan doğrulanmalı.
