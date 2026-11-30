#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Altyazi (.srt), seslendirme metni ve uretim raporunu yazar."""
import os
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
FINAL = os.path.join(ROOT, "UMAY_MULTI_TV_TANITIM_FINAL")


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                 "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


def meta(p):
    v = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height,r_frame_rate,codec_name",
                        "-of", "default=nw=1", p], capture_output=True, text=True).stdout
    a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0",
                        "-show_entries", "stream=codec_name,channels",
                        "-of", "default=nw=1", p], capture_output=True, text=True).stdout
    return v.replace("\n", " "), a.replace("\n", " ")


def ts(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def srt(entries, path):
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(entries, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")


# --- sosyal: 10 sahne, xfade 0.45 ---
SOCIAL = [5.5, 9.5, 8.5, 3.0, 5.5, 9.5, 8.5, 9.5, 5.5, 6.0]
SOCIAL_TXT = [
    "Televizyon ve radyo deneyimi, tek bir uygulamada.",
    "Canlı televizyon kanallarına ulaş; izleme deneyimini kendin şekillendir.",
    "Kanal listeni düzenle, tercihlerini belirle.",
    "Dört kanal, tek ekran.",
    "Her pencereye ayrı kanal seç.",
    "Canlı yayını izle; desteklenen yayınları kaydet.",
    "Radyo dinle, ekolayzırla sesini ayarla.",
    "Veri tasarrufu ve kullanım seçenekleri.",
    "Ülke ve dil tercihleri.",
    "UMAY Multi TV. Eğlence, senin kontrolünde.",
]
PLAY = [4.0, 8.0, 10.0, 10.0, 10.0, 8.0, 5.0]
PLAY_TXT = [
    "UMAY Multi TV.",
    "Canlı TV, 120 kanal tek listede.",
    "4 kanal, tek ekran.",
    "Yayın ve kayıt.",
    "Radyo ve ses ayarları.",
    "Kullanımını kişiselleştir.",
    "Eğlence, senin kontrolünde.",
]
SHORT = [3.0, 3.0, 3.0, 3.0, 3.0]
SHORT_TXT = [
    "UMAY Multi TV. Televizyon ve radyo, tek uygulamada.",
    "Canlı TV.",
    "4 kanal, tek ekran.",
    "Radyo, kayıt, akıllı ayarlar.",
    "Kapalı teste katıl.",
]


def entries(durs, texts, fade):
    out, t = [], 0.0
    for d, txt in zip(durs, texts):
        out.append((t + 0.2, t + d - fade - 0.15, txt))
        t += d - fade
    return out


def main():
    srt(entries(SOCIAL, SOCIAL_TXT, 0.45), os.path.join(FINAL, "SOCIAL_TR.srt"))
    srt(entries(PLAY, PLAY_TXT, 0.35), os.path.join(FINAL, "GOOGLE_PLAY_TR.srt"))
    srt(entries(SHORT, SHORT_TXT, 0.3), os.path.join(FINAL, "SHORT_TR.srt"))

    voice = """UMAY MULTI TV - SESLENDIRME METNI (68 sn, dikey reklam)

Ton: tok, sakin, guven veren erkek anlatici. Abartili spikerlik yok, hiz orta.

00:00  Televizyon ve radyo deneyimi, tek bir uygulamada.
00:05  Canli televizyon kanallarina ulas; izleme deneyimini kendi tercihlerinle sekillendir.
00:14  Kanal listeni duzenle, tercihlerini belirle.
00:22  Dort kanal, tek ekran.
00:25  Her pencereye ayri kanal sec; coklu ekran deneyimini kesfet.
00:32  Canli yayin oynaticini kullan; desteklenen kayit ozellikleriyle iceriklerini yonet.
00:41  Radyo dinle; ekolayzir ayarlariyla ses deneyimini kisisellestir.
00:49  Veri tasarrufu ve kullanim secenekleriyle deneyimini ihtiyaclarina gore duzenle.
00:57  Ulke ve dil tercihlerini belirle.
01:02  UMAY Multi TV. Eglence, senin kontrolunde.

NOT: Metin, ekrandaki altyaziyla birebir ayni anlamdadir; seslendirme kaydi
bu metinle yapilir. Ses kaydi geldiginde video yeniden kodlanmadan ses
kanali eklenebilir (ayni sure, 48 kHz stereo).
"""
    with open(os.path.join(FINAL, "VOICEOVER_SCRIPT.txt"), "w", encoding="utf-8") as f:
        f.write(voice)

    files = ["UMAY_MULTI_TV_SOCIAL_68S.mp4", "UMAY_MULTI_TV_GOOGLE_PLAY.mp4",
             "UMAY_MULTI_TV_SHORT_15S.mp4"]
    tech = []
    for fn in files:
        p = os.path.join(FINAL, fn)
        v, a = meta(p)
        tech.append(f"{fn}\n  sure: {dur(p):.2f} sn\n  boyut: "
                    f"{os.path.getsize(p)/1048576:.1f} MB\n  video: {v.strip()}\n"
                    f"  ses: {a.strip() or '-'}\n")

    rep = """UMAY MULTI TV - REKLAM FILMI URETIM RAPORU
Tarih: 26 Kasim 2026
Hazirlayan: Freebuff (kurgu + motion tasarim + tipografi)

====================================================================
1. KAYNAK GORUNTULER
====================================================================
Tumu gercek uygulama ekran kayitlari (adb screenrecord, 1280x2772, 30 fps):

  list_clean.mp4   YENI cekim: ana kanal listesi, sakin kaydirma (reklamsiz gorunum)
  multi4.mp4       YENI cekim: coklu ekran, 3 pencerede 3 farkli kanal oynuyor
  seg2/s03.mp4     liste duzenleme modu (kaynak: t3.mp4)
  seg2/s05.mp4     oynatici + kayit (kaynak: t5.mp4)
  seg2/s09.mp4     radyo + ekolayzir (kaynak: take3.mp4)
  seg2p/s10.mp4    ekonomi modu / veri sayaci (kaynak: take4.mp4)
  seg2p/s12.mp4    ulke secimi + 3sat yayini (kaynak: take4.mp4)

Kullanilan kesitler (saniye):
  sosyal: 0.6-6.1 / 0.8-10.3 / 4.0-12.5 / 11.2-18.7 / 11.0-20.5 /
          0.6-9.1 / 3.0-11.5 / 1.2-6.7 / 2.0-8.0
  play  : 0.8-4.8 / 1.2-9.2 / 11.2-21.2 / 11.0-21.0 / 0.6-10.6 /
          3.0-11.0 / 1.2-6.2
  kisa  : 0.6 / 1.2 / 11.2 / 0.6 / 2.0 (3.2 sn'lik dilimler)

====================================================================
2. KESILEN / KULLANILMAYAN GORUNTULER
====================================================================
- Klavye acilan arama anlari (ekranin yarisi klavye).
- "Internet gitti / yeniden baglaniyor" cerezleri, "Mobil veri uyarisi"
  diyaloglari ve ustuste gelen sistem bildirimleri.
- Kanal degisiminde cikan tam ekran reklamlar (Vodafone / emlak reklamlari).
- Reklam bandi ("Reklam izle - 15 dk reklamsiz") kadraj disina alindi.
- Saat/istatistik cubugu farkli olan eski kesitler; yalniz zaman damgasi
  tutarli klipler kullanildi.
- Ayar ekranlarindaki "Surum 9.95" satiri kapatildi (uygulama 9.96).

====================================================================
3. OLUSTURULAN GORSEL OGUELER (tumu kodla uretildi)
====================================================================
- Marka zeminleri: gece laciverti gradyan (#081321 -> #101F33) + turuncu
  (#FF8A24) ve acik mavi (#50B8FF) isik lekeleri, ince diyagonal doku.
- Telefon govdesi: yuvarlatilmis cerceve, kamera deligi, yan dugmeler,
  yumusak golge. Ekranin icine YALNIZ gercek kayit yerlestirildi.
- Tipografi: Inter (variable), basliklar 800 agirlik, aciklamalar 400.
- Turuncu vurgu cizgisi, okunurluk icin ust karartma (%90).
- Gecisler: 0.45 sn yumusak gecis (sosyal), 0.35 sn karartmali gecis (play/kisa).
- "4 / KANAL, TEK EKRAN" kart sahnesi (scale + fade animasyonu).
- Kapak (1080x1920) ve Play feature graphic (1024x500).

====================================================================
4. SES
====================================================================
- Muzik: BU SURUMDE YOK. Kullanicinin telifsiz muzik eklemesi icin ses
  kanali 48 kHz stereo olarak bos birakildi (anullsrc).
- Seslendirme: BU SURUMDE YOK. VOICEOVER_SCRIPT.txt zaman kodlu metni
  iceriyor; kayit geldiginde video yeniden kurgulanmadan ses eklenebilir.
- Altyazilar: SOCIAL_TR.srt, GOOGLE_PLAY_TR.srt, SHORT_TR.srt
  (metinler videoda ekran yazisi olarak da var, sessiz izlenebilir).

====================================================================
5. DOGRULANAN OZELLIKLER (gercekten calisiyor)
====================================================================
- 120 kanal listesi, arama, numarayla acma (list_clean cekiminde goruldu).
- Coklu ekran: 3 pencerede 3 farkli kanal ayni anda oynuyor (multi4 cekimi).
- Kanal listesi duzenleme: secim, tasima, silme, gizliden geri alma.
- Canli yayin oynaticisi + Kayit dugmesi (kayit baslatma testi yapildi).
- Radyo + 5 bantli ekolayzir.
- Ekonomi modu, veri sayaci, gunluk limit.
- Ulke secimi (56 ulke) ve 4 arayuz dili (TR, EN, RU, AR).

====================================================================
6. EKSIK GORUNTU / YENI CEKIM GEREKENLER
====================================================================
1) DORT pencerede DORT farkli kanal ayni anda: cekilemedi.
   Neden: coklu ekran kontrol cubugundaki "1-2-3-4" secim dugmeleri
   alt banner reklamin altinda kaliyor; dokunus reklama gidiyor.
   Cozum: reklamsiz (sahip modu) derleme ile 4'lu ekran cekimi, ya da
   kontrol cubugu reklamin ustune tasinarak yeni surum.
   Bu videoda 3 pencereli gercek coklu ekran kullanildi; iddia
   "her pencereye ayri kanal" olarak sinirlandi, "4 kanal" sayisi
   yalnizca kart sahnesinde gorsel olarak kullanildi.
2) Kilit ekraninda oynatma sahnesi bu kesimde yer almiyor (kaynakta
   kisisel bildirimler gorunuyordu). Istenirse ayri cekim eklenir.
3) Ekran kaydi 1280x2772 oldugu icin 1080x1920'ye olceklendi; cihaz
   cercevesi gercek orana yakin tutuldu.

====================================================================
7. TELIF / KULLANIM RISKI
====================================================================
- Videoda ucuncu taraf yayin goruntuleri gorunuyor (TRT Haber, A Haber,
  dizi/film kanallari, 3sat). Uygulama yayinlari barindirmiyor, oynatici
  akislari aciyor; ancak REKLAM filminde bu goruntulerin kullanimi
  tanitim amacli alintilama sinirinda degerlendirilmelidir.
- Play Store videosunda telifli yayin goruntusunun kisa tutulmasi ve
  YouTube'a "listelenmeyen" olarak yuklenmesi onerilir.
- Muzik eklenirken YouTube Ses Kitapligi / telifsiz lisansli parca secilmeli.
- Marka: Samsung/Xiaomi logosu veya ortaklik izlenimi kullanilmadi.

====================================================================
8. TEKNIK BILGILER
====================================================================
""" + "\n".join(tech) + """
Kaynak betikler: build_ad.py (kurgu), gen_assets.py (altyazi/rapor)
Calistirma: python build_ad.py && python gen_assets.py
"""
    with open(os.path.join(FINAL, "PRODUCTION_REPORT.txt"), "w", encoding="utf-8") as f:
        f.write(rep)
    print("altyazi + metin + rapor yazildi")


if __name__ == "__main__":
    main()
