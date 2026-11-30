# UMAY Multi TV 10.07 (versionCode 116) — HAZIR, Play'e YÜKLENMEDİ

## Bu sürümde
- **Çeviri tamamlandı**: arayüz metinleri 8 dilde tam kapsam. Tablo 425 → **537 anahtar**.
  Sarmalanmamış görünür metin 126 → **7** (kalan 7 yalnız dinamik parça " + c.no + " ve marka adı).
  SettingsActivity diyalogları (kayıt yeri, hata kaydı, telif, abonelik, reklam testi,
  kendi yayın ekleme, veri limiti, tarama) `de(...)` üzerinden 8 dile bağlandı.
- **AdMob 24.4.0 → 25.5.0** (B-13). UMP 3.0.1 kaldı.
- **tools/check-all.sh**: tek komutta i18n tablo denetimi + kapsam + derleme + APK doğrulama.

## Doğrulama
- build: BUILD SUCCESSFUL (AdMob 25 ile uyumlu)
- APK 4.464.679 bayt · 429 dosya · 7860 sınıf · imza f3996c67…b8d5 · verify TEMİZ
- AAB 7.715.059 bayt
- Telefonda: kuruldu, açıldı, "SDK hazir" (Ads), FATAL/ANR yok
- i18n: 537 anahtar, bozuk 0, tekrar 0, yer tutucu uyumsuzluğu 0, satır sonu farkı 0

## Kalan işler
- Teknik borç: MainActivity bölme (1461 satır), RecyclerView, TV/D-pad odak desteği.
- B-14 tablet kapanması kök nedeni (kullanıcı günlüğü gerekli).
