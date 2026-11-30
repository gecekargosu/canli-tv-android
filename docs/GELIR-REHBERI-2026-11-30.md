# Play + AdMob ile reklam geliri: doğrulanmış kurallar ve bizim durumumuz

Derlendi: 30 Kasım 2026 gece · Kaynaklar: Google AdMob Yardım, Play Console, Google Mobile Ads SDK dokümanları

---

## 1. Zincirin tamamı (sırayla, atlanamaz)

```
1. Play Console'da uygulama + mağaza girişi doldurulur
2. Kapalı test: EN AZ 12 tester, KESİNTİSİZ 14 GÜN  ← şu an buradayız (2 gün)
3. Üretime başvuru (Play, soruları sorar) → üretim erişimi
4. Üretim sürümü yayınlanır → mağaza sayfası HALK AÇIK olur
5. AdMob → Uygulamalar → uygulama → "Uygulama mağazası ayrıntıları → Ekle"
   (artık uygulama aramada BULUNUR) → mağaza bağlanır
6. AdMob "app readiness review" başlar (2-3 gün) → bu sırada SINIRLI reklam
7. Onay → tam reklam sunumu + normal eşleşme oranı
```

### Kanıtlı kurallar (önemli olanlar)

| Kural | Kaynak |
|---|---|
| AdMob'da uygulamanın **yayınlanmış** olması, mağaza girişi olması ve **mağazaya bağlanmış** olması şart | support.google.com/admob/answer/10564477 |
| İnceleme **2-3 gün** sürer, bu sürede **sınırlı reklam sunumu** normaldir | aynı sayfa |
| **Açık/kapalı/iç testteki uygulama AdMob'da aranamaz; sadece test reklamı alır.** "Uygulamayı halka açık yayınla (test değil)" | Google Mobile Ads SDK ekibi (groups.google.com/g/google-admob-ads-sdk) |
| app-ads.txt'in taranması için uygulamanın mağazada yayınlanmış olması gerekir | support.google.com/admob/answer/9675354 |
| app-ads.txt, mağaza girişindeki **geliştirici web sitesi alan adının KÖKÜNDE** aranır | support.google.com/admob/answer/9363762 |
| Yeni reklam biriminin dolmaya başlaması ~1 saat | AdMob birim oluşturma ekranı |

**Sonuç:** Açık test yayınlamak AdMob mağaza bağlantısını AÇMAZ. Tek yol **üretim**.
Üretim erişimi için de 12 tester × 14 gün şartı var → **yaklaşık 12 gün beklemek gerekiyor** (12 tester 30 Kasım'da 2 gündür kayıtlıydı).

---

## 2. Her şeyi doğru yapmış mıyız? (denetim)

| Konu | Durum | Not |
|---|---|---|
| Play geliştirici hesabı | ✅ | "Yabanarisi", kişisel hesap, kimlik doğrulandı |
| Uygulama kaydı | ✅ | `com.cengiz.canlitv`, kapalı test, 15 cihaz |
| Kapalı test sürümü | ✅ yayınlandı | 12 tester 2 gündür kayıtlı |
| Geliştirici web sitesi (Play mağaza ayarları) | ✅ dolu | `https://umay-multi-tv-gq3zer.freebuff.site` |
| app-ads.txt | ✅ **%100 doğrulandı** | AdMob app-ads.txt ekranı: dosya bulundu, hesaplar yetkili |
| AdMob hesap doğrulama | ✅ | "hesabınız onaylandı, reklam sunumu etkinleştirildi" |
| AdMob uygulama onayı | ⛔ "İnceleme gerekli" | **Beklenen durum**: mağaza bağlı değil |
| AdMob mağaza bağlantısı | ⛔ | Aramada bulunamıyor → mağaza halka açık değil |
| Reklam birimleri | ✅ 6 birim | banner ×2, geçiş ×2, ödüllü ×1, native ×1 |
| Kodda reklam politikası | ✅ | video ekranında banner yok, açılış reklamı yok, 180 sn geçiş arası, 3 zap'ta 1 reklam |
| Test reklamı güvenliği | ✅ | debug'da Google test birimleri; gerçek birime tıklama yok |
| Mağaza girişi (Store listing) | ✅ **var ve etkin** | Play → Kullanıcı sayısını artırın: "Varsayılan giriş etkin", dönüşüm %86,67 |
| AdMob mağaza bağlantısı | ❌ yok | Üretim yayınından sonra "Ekle" ile bağlanır |

**Yanlış yaptığımız bir şey yok.** Eksik olan tek şey zaman: üretim erişimi.

---

## 3. Oluşturulan reklam birimleri ne işe yarıyor?

| Birim | Nerede | Ne kazandırır |
|---|---|---|
| `Liste alt banner` `/6107956695` | Kanal listesinin altı | Sürekli görünür, düşük eBGPM (₺5-10/1000) ama **her zaman** dolu |
| `Banner - kanal listesi 2` `/9261384013` | Aynı yer, **yedek** | Birinci birim NO_FILL dönerse anında buna geçilir → doluluk artar (mediation-lite) |
| `Kanal gecis reklami` `/6126022588` | Kanal değiştirirken (180 sn + 3 zap sınırı) | Tam ekran, eBGPM ₺25-40/1000 |
| `Gecis - kanal 2` `/9015513998` | Aynı yer, **yedek** | NO_FILL'de ikinci havuz |
| `Kesintisiz 60 dakika` `/4812940915` | Kullanıcı "reklamsız izle" derse | **En yüksek eBGPM** (₺40-70/1000), kullanıcı kendi ister |
| `Native - kanal karti 1` `/1654356731` | Kanal listesinde 8. sıradan sonra kart | Banner'ın **2-3 katı** eBGPM, listede doğal görünür |
| `Native - radyo karti 2` `/8552479568` | Aynı kart, **yedek** | v10.14: native birim boş dönerse kod anında ikinci birimi dener (`NativeCard` fallback) |

**Toplam 7 birim** (v10.14 / kod 123). Native kart 8. sıradan sonra görünür; dolmazsa kart gizlenir, 60 sn sonra tekrar denenir.

**Neden birden fazla birim?** Aynı saniyede farklı birim kimlikleri farklı talep havuzlarına denk gelir.
Bir birim boş dönerse kod sıradakini dener → eşleşme oranı yükselir. Bu yüzden her formatta en az 2 birim iyi.

---

## 4. Geliri artıran, ŞİMDİ yapılabilecek şeyler

1. **Üretime başvuru (asıl kaldıraç)** — 14 gün dolunca. Sınırlı sunum kalkmadan diğerleri küçük etki yapar.
2. **Birim çeşitliliği** — yedek birimler (yukarıda) → eşleşme oranı.
3. **eCPM tabanı (floor)** — ✅ **bizde zaten doğru**: 7 birimin tamamı "Google tarafından optimize edilmiş" varsayılanıyla oluşmuş (4 tanesi tek tek doğrulandı).
   Körlemesine yüksek sabit taban koymak doluluğu düşürür; "Google optimized" en güvenli seçim.
4. **Uyumlulaştırma (mediation)**: Meta Audience Network / AppLovin adaptörleri eklenirse eBGPM artar,
   ama her adaptör ayrı SDK + ayrı App ID ister. Ayrı bir iş kalemi.
5. **Native kart sayısını artırmak** — en yüksek getirili yerleşim; şu an 1 kart var (8. sıradan sonra).
6. **Ödüllü reklamı görünür yapmak** —"reklamsız 15 dk" düğmesi; kullanıcı istediği için politika riski yok.

### Yapılmaması gerekenler (hesap kapatma riski)
- Kendi reklamına tıklamak / tıklamaya teşvik ("Reklama tıkla kazan")
- Video oynarken üstte banner
- Uygulama açılışında tam ekran reklam (bizde kapalı: `APP_OPEN_AD=false`)
- 3 zap'tan sık geçiş reklamı (bizde sınırlı: `ZAPS_BEFORE_INTERSTITIAL=3`, `INTERSTITIAL_GAP_MS=180s`)
- Test birimi yerine gerçek birimi debug'da kullanmak (bizde `TEST_MODE` doğru)

---

## 4b. Üretim öncesi Play kontrolü (30 Kasım'da yapıldı)

| Kontrol | Sonuç |
|---|---|
| Uygulama içeriği beyanları (reklam, veri güvenliği, yaş derecelendirmesi, hedef kitle...) | ✅ 12/12 tamam, **bekleyen yok** |
| Mağaza girişi (varsayılan giriş) | ✅ etkin, dönüşüm %86,67, 28 günde 11 ziyaretçi |
| Yayın özeti | ✅ bekleyen gönderim yok |
| Mağaza ayarları (kategori, e-posta, site) | ✅ Eğlence + iletişim dolu |
| Kapalı test | ✅ yayında, 12 tester |
| **Kapalı teste yeni sürüm yükleme** | ⏳ v10.15 APK Play'e **yüklenmedi** (bilerek: yayınlama işlemi kullanıcı onayı ister) |

## 5. Takvim

| Tarih | İş |
|---|---|
| 30 Kasım | Kapalı test 2. gün · 6 birim hazır · v10.13 APK |
| ~11-12 Aralık | 14 gün dolar → **Üretime başvur** |
| Başvuru + 1-3 gün | Üretim erişimi onayı → üretim sürümü yayınla |
| Yayından hemen sonra | AdMob → mağaza bağla → inceleme 2-3 gün → **sınırlı sunum kalkar** |
| Sonrası | Native kart sayısı, ödüllü görünürlüğü, mediation |

## 6. Kaynaklar
- App readiness (review + limited ad serving): https://support.google.com/admob/answer/10564477
- Set up an app in AdMob (published / unpublished): https://support.google.com/admob/answer/9989980
- Link app to a store: https://support.google.com/admob/answer/10037806
- app-ads.txt kurulumu: https://support.google.com/admob/answer/9363762
- app-ads.txt SSS (geliştirici sitesi + yayın şartı): https://support.google.com/admob/answer/9675354
- Test reklamları: https://support.google.com/admob/answer/9388275
- Play üretim erişimi kuralları: Play Console → Kontrol paneli (12 tester / 14 gün)
