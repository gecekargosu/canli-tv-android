# Reklam İyileştirme Analizi ve Fikirler (3/3)

Tarih: **30 Kasım 2026, Pazar** · Dayanak: AdMob paneli bugünkü tarama + `Ads.java` kod kontrolü
Karar verilecek soru: *"Reklam için eksik kalan bir şey var mı, şunu da yapsak harika olur dediğin ne?"*

---

## 1. TEŞHİS — para nerede kaçıyor?

Bugünkü panel: **8.094 istek → 1.415 gösterim (%17,5 doluluk)**, eşleşme **%25,12**, eBGBM **₺46,29**.

| Sebep | Kanıt (bugün) | Etki | Çözüm kimde |
|---|---|---|---|
| **1. Sınırlı reklam sunumu** | "Uygulamalar" ekranı: *İnceleme gerekli / Sınırlı reklam sunumu* | **Çok yüksek** | Play üretim yayını → AdMob'da mağaza bağlama |
| **2. Tek reklam ağı** | Uyumlulaştırma: yalnız "AdMob (varsayılan)" | **Yüksek** | Hesap (AppLovin/Pangle) + kod (SDK) |
| **3. App-ads.txt doğrulaması mağazaya bağlı** | Dosya canlı ve doğru (200), ama app-ads.txt yalnız **yayınlanmış** uygulamada taranır | Orta | Üretim yayını sonrası otomatik |
| **4. Native envanteri az** | 2 native birim var, kodda **1 kart** (8. sıradan sonra) | Orta-yüksek | Kod (v10.18) |
| **5. Ödüllü tek birim ve az görünür** | "Kesintisiz 60 dakika" var, kullanıcı kolay bulamıyor | Orta | Kod/UI |
| **6. Ölçüm eksik** | Kayıtlı rapor yok, Firebase Analytics bağlı değil | Düşük-orta | AdMob ayarı (5 dk) |

**Sıralama önemli:** 1 çözülmeden 2-6'nın etkisi sınırlı. Ama 2-6'yı şimdi hazırlarsak, 1 çözüldüğü gün hepsi birlikte çalışır.

---

## 2. EKSİKLER — "şu an olmayan ama olması gereken"

1. **Mağaza bağlantısı (AdMob)** — yok. Tek gerçek engel bu; çözümü de Play üretim yayını.
2. **Test cihazı kaydı** — yok. Kendi reklamına dokunma riski açık.
3. **ABD eyalet gizlilik mesajı** — yok.
4. **Reklam performansını düzenli izleme** — kayıtlı rapor yok, yani "dün mü iyiydi bu hafta mı" karşılaştırması yapamıyoruz.
5. **"No fill" teşhisi** — uygulama logunda `UmayAds` yazıyor ama panelde birim bazında hangi birimin boş döndüğünü göremiyoruz.
6. **Uyumlulaştırma** — hiç yok; tek ağın dolmadığı yerde alternatif yok.
7. **Reklam yerleşimi çeşitliliği** — liste dışında (radyo sekmesi, favoriler, arama sonucu) reklam alanı yok.

---

## 3. "ŞUNU DA YAPSAK HARİKA OLUR" — fikir listesi (etkiye göre)

### A. Kod gerektirmeyen, bugün/yarın yapılabilir
1. **AdMob'da 2-3 yedek birim daha açmak.** Kod zaten "birim boş dönerse sıradakini dene" mantığıyla yazıldı
   (`Ads.java` listeleri). Aynı formatta 2. ve 3. birim = aynı saniyede farklı talep havuzu.
2. **Haftalık "Reklam Etkinliği" raporu kaydetmek** — 7 günlük eşleşme/eBGBM trendini göreceğiz.
3. **ABD eyalet mesajı** — 5 dakika, ileride ABD trafiği gelirse hazır.
4. **Firebase Analytics bağlama** — hangi ekranın reklam geliri getirdiğini görmek için (kişiselleştirme bonusu).

### B. Küçük kod işi (10.18'e sığar)
5. **Native kartı 2'ye çıkarmak:** listede 8. sıradan sonra 1 kart var; 20. sıradan sonra ikinci kart.
   Native eBGBM banner'ın katı, kullanıcıyı rahatsız etmiyor.
6. **Ödüllü reklamı görünür yapmak:** şu an "reklamsız izle" gizli bir yerde. Ayarlar + liste başlığına küçük bir
   "⏱ 60 dk reklamsız" düğmesi → en yüksek eBGBM'li format, kullanıcı **kendi isteğiyle** izler (politika riski yok).
7. **Radyo sekmesine ayrı banner** (şu an sadece liste altı + kanal listesi var). Yeni birim açıp `Ads.java`'ya eklemek yeterli.
8. **Reklam yüklenemediğinde sessiz kalma:** `AdManager` içinde son 50 olayı tutan bir tampon + Ayarlar'da
   "Reklam tanılama" satırı (zaten `AdManager.report(...)` var, görünür yapılacak).

### C. Büyük iş, yüksek getiri (Aralık ortası)
9. **Uyumlulaştırma:** AppLovin veya Pangle + AdMob mediation grubu. Tek ağın dolmadığı yerde ikinci ağ devreye girer.
   Bedeli: SDK boyutu artar (~1-2 MB), gizlilik beyanı güncellenir, 1 sürüm testi.
10. **Ödüllü "2x" modeli:** "60 dk reklamsız"ı 20 dk'ya düşürüp tekrar izlemeyi artırmak — daha sık ödüllü gösterimi.

---

## 4. YAPILMAMASI GEREKENLER (hesap kapatma riski)

- Kendi reklamına tıklamak / "reklama tıkla kazan" demek.
- Video oynarken üstte banner (şu an yok, iyi).
- Uygulama açılışında tam ekran reklam (şu an kapalı, **açmayalım** — puan düşürür).
- Kanal geçişinde 3 zap/180 saniye sınırını kaldırmak.
- Sabit yüksek eCPM tabanı (floor) koymak — doluluğu düşürür; "Google optimized" doğru ayar.

---

## 5. ÖLÇÜM PLANI (ne zaman neye bakılır)

| Tarih | Bakılacak | Hedef |
|---|---|---|
| 5 Ara | Eşleşme oranı, gösterim | Değişim yok (beklenen: sınırlı sunum sürüyor) |
| Üretim + mağaza bağlama + 3 gün | Onay durumu, eşleşme oranı | Onay "Onaylandı", eşleşme belirgin artış |
| +1 hafta | eBGBM, gösterim/istek | eBGBM ₺46 üstü, doluluk %17,5 → yukarı |
| 10.18 sonrası | Uyumlulaştırma raporu | İkinci ağın doluluk katkısı görünür olmalı |

> Not: Sayısal hedefler bugünkü taban çizgisine göre yazıldı; kesin yüzde vaadi vermiyorum, 3-5 günlük veriyle
> yeniden bakacağız.
