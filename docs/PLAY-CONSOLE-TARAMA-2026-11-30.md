# Play Console — Tam Tarama ve Yapılacaklar (1/3)

Tarama tarihi: **30 Kasım 2026, Pazar** · Uygulama: **UMAY Multi TV: Canlı TV Radyo** (`com.cengiz.canlitv`)
Geliştirici: Yabanarisi (kişisel hesap, `4769687295368897612`) · Uygulama kimliği: `4972706969921180568`

> Bu belge konsolda **okunan gerçek ekranlara** dayanır. Okunamayan/boş gelen ekranlar
> "veri yok" olarak işaretlendi, tahmin yazılmadı.

---

## A. BÖLÜM BÖLÜM DURUM

| # | Bölüm | Ne gördüm (30 Kas 2026) | Durum |
|---|---|---|---|
| 1 | **Kontrol paneli** | 12 test kullanıcısı **kesintisiz 2 gündür** kayıtlı. "Üretime başvur" düğmesi **pasif**. 3 görevden 2'si ✅ (kapalı test yayınlandı, 12 kullanıcı), 14 gün görevi ⏳ | Bekliyor (zaman) |
| 2 | **İstatistikler** | Son 28 gün yükleme: 26 Kas **10**, 27 Kas **12**, 28 Kas **14**. Ülke: Türkiye %92,86 · Fas %7,14 | Normal |
| 3 | **Yayın özeti** | "Yayınlanmamış değişiklik yok". Yönetilen yayınlama **kapalı** | Temiz |
| 4 | **Test etme ve yayınlama** | alpha kanalı: **125 (10.16)**, "9 saat önce" yayınlandı. Açık test / Dahili test / Dahili uygulama paylaşımı **başlatılmamış** (opsiyonel) | Aktif |
| 5 | **Uygulama içeriği** | "Tamamlanmayı bekleyen beyan yok" | Temiz (12/12) |
| 6 | **Mağaza girişi** | Son 28 gün: **15 ziyaretçi → 13 yükleme tıklaması**, tıklama oranı **%87** | İyi |
| 7 | **Mağaza ayarları** | Kategori **Eğlence**, e-posta `cengizkilic1980@gmail.com`, web sitesi `https://umay-multi-tv-gq3zer.freebuff.site`, harici pazarlama açık | Doğru |
| 8 | **Politika merkezi** | "Sorun bulunmadı" | Temiz |
| 9 | **Android vitals** | Kilitlenme/ANR oranı **veri yok** (tester sayısı eşiğin altında). Uygulama boyutu **veri yok** | Bilgi yok |
| 10 | **Ön lansman raporu** | İçerik boş (rapor üretilmemiş / eşik altı) | Boş |
| 11 | **Yorumlar ve puanlar** | **0 yorum, puan yok** (kapalı test, sayfa halka açık değil) | Normal |
| 12 | **Google Play ile korunanlar** | **14 korunan yükleme**, %100 Play üzerinden, "İyi koruma". Play Integrity API **entegre değil** | İyi |
| 13 | **Para kazanın → Faturalandırma** | Gerçek zamanlı geliştirici bildirimleri (Pub/Sub) **tanımlı değil**, RSA lisans anahtarı **var** | Bilgi |
| 14 | **Üretim kanalı** | Kilitli — "Kontrol Paneli'ne git" (üretim erişimi yok) | Kilitli |

---

## B. YAPILACAKLAR (tarihli)

### 1) 30 Kasım 2026 — bugün
- [ ] **12 test kullanıcısını sabit tut.** Kullanıcı çıkarsa "kesintisiz 14 gün" sayacı bozulabilir; panel
      "12 test kullanıcısı kesintisiz olarak X gündür kayıtlı" diyor, sayı 12'nin altına düşerse sayaç sıfırlanır.
- [ ] **10.16 (125) inceleme sonucunu bekle.** "Yayınlanmamış değişiklik yok" görünüyor; sürüm 9 saat önce
      yayınlandı. Onay gelmeden **10.17 (126) yükleme** — incelemeyi baştan başlatır.
- [ ] Telefonda 10.17 kurulu, mağaza sürümü 10.16 → fark normal, sorun değil.

### 2) 5–6 Aralık 2026 — ara kontrol
- [ ] Kontrol paneli: "kesintisiz kaç gün" yazısını oku (hedef: 8-9 gün).
- [ ] Sürüm 10.17'yi kapalı teste yükle (AAB): `cd CANLI-TV-APP && bash make-aab.sh` → Play → Kapalı test → Yeni sürüm.
      Not: 10.16 onaylandıktan sonra yapılır.
- [ ] Vitals'te kilitlenme/ANR verisi oluştu mu bak (veri gelmeye başlarsa ilk inceleme burada).

### 3) 11–12 Aralık 2026 — ASIL ADIM
- [ ] **"Üretime başvur"** düğmesi aktifleşince başvur. Panelin kendi metni: *"Başvuru sırasında kapalı testinizle
      ilgili bazı soruları yanıtlamanız istenir"* → soruları önceden oku ("Soruları önizleyin" bağlantısı).
- [ ] Başvuruda dürüst cevap: uygulama canlı TV/radyo, reklam gelirli, hedef kitle 13+/genel.

### 4) Üretim onayından sonra (tahmini 12–19 Aralık)
- [ ] Üretim sürümü oluştur (aynı AAB), ülke listesini seç, yayınla.
- [ ] Yayından sonra mağaza sayfası halka açılır → **aynı gün AdMob'da mağaza bağla** (bkz. 2. kayıt).
- [ ] İlk 3 gün yorum/puan takibi (halka açık olunca ilk yorumlar gelir).

### 5) Opsiyonel / düşük öncelik
- [ ] Play Integrity API (kötüye kullanım + sahte kurulum tespiti) — gelirle doğrudan ilgisi yok, sonra.
- [ ] Ön lansman raporu (isteğe bağlı: Play'in otomatik cihaz testi).
- [ ] Dahili uygulama paylaşımı (APK linki ile hızlı test) — gerek yok, adb ile kuruyoruz.

---

## C. RİSKLER / DİKKAT

1. **Tester sayısı düşerse 14 gün yeniden başlar.** En büyük risk bu; 12 kişiyi "kaldırmayın" diye uyar.
2. **10.16 incelemedeyken 10.17 yüklemek** incelemeyi iptal edip sıfırdan başlatır → zaman kaybı.
3. **0 yorum** normal ama üretimden sonra yorum isteme mekanizması yok; mağaza içi yorum istemi (In-App Review) ileride eklenebilir.
4. **Vitals'te veri yok** = "sorun yok" değil, "ölçüm için yeterli kullanıcı yok". Üretimden sonra ilk hafta izlenmeli.
