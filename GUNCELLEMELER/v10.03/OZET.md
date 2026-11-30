# v10.03 — özet

**Ne değişti:** Dış incelemede doğrulanan 3 bulgunun düzeltmesi. Yeni özellik yok.

1. **Banner istekleri ekran durumuna bağlandı.** Ekran arkaya gidince bekleyen yeniden deneme iptal edilir, internet yoksa istek gönderilmez (ağ gelince tek deneme). Önceden sınırsız deneme arka planda da sürüyordu.
2. **Radyolar HTTPS'e taşındı.** 6 istasyon (Virgin, Süper FM, Metro, Joy, Show Radyo, Damarın Merkezi) geçerli sertifikayla https veriyor; `backup_radio.json` da güncellendi. Gereksiz 3 cleartext istisnası kaldırıldı. Radyo 7, NTV Radyo ve 2 TV kaynağı TLS sunmadığı için HTTP'de kaldı.
3. **Kanal listesi eşleşmesi.** `good_tr.json` ile `channels.m3u` arasındaki 14 URL farkı artık kanal **adıyla** eşleştirilerek kapatılıyor; bu kanallar listenin sonuna düşmüyor.

**Sürüm:** 10.03 (112) · 3.891.866 bayt · sınıf 7042 · imza `f3996c67…`
**Denetim:** `verify-apk.py` TEMİZ · iki cihaza kuruldu (telefon + tablet)
**Doğrulama:** HOME ile arkaya alınıp 45 sn beklendi → 0 banner isteği; geri dönüşte banner yüklendi (ekranda AdMob WebView göründü).
**Yüklenmedi:** Play / GitHub / site. APK: `CANLI-TV-APP/releases/v10.03/CanliTV.apk`
