# UMAY Multi TV 10.25 (134)

## Ne değişti
- **Dikeyde 3 ekran alt alta tam genişlik, yatayda 4 ekran (2x2).**
  Telefon ve tablet aynı kural: dikey 3, yatay 4. Cihazı çevirince düzen kendini
  yeniden kurar (dikeyde "4" düğmesi gizlenir).
- Tablet dikeydeki 2x2 + sağdaki "1-2-3 ekran" ses paneli **kaldırıldı**; videolar
  artık ekranı tam kullanıyor (menü ekrana dokununca çıkıyor).
- Yeni kurulumda yatay başlarsan doğrudan 4 pencere açılır.
- `_build/check_rotate.py` + `_build/ui.py` (bayat uiautomator dump düzeltmesi):
  dikey/yatay doğrulaması cihazda çalıştırılabilir.

## Doğrulama
- Telefon (Z5R87DU8V4LBSOVG) dikey: 3 pencere · yatay: 4 pencere (2x2) — ekran görüntüsüyle.
- Tablet (can7irbyrcztp7pb) dikey: 3 pencere (2x2 + ses paneli) · yatay: 4 pencere.
- `verify-apk.py`: 4.491.514 bayt · 426 dosya · 7350 sınıf (-1: kaldırılan panel metodu) · ✅ temiz
