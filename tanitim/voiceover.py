"""UMAY Multi TV tanitim videolarina Turkce kadin seslendirme ekler.

- edge-tts (tr-TR-EmelNeural) ile her sahne icin ses uretir
- orijinal muzigi kisarak (0.16) seslendirmeyi sahnelerin baslangicina hizalar
- her video icin TR ve EN .srt altyazi dosyalarini yazar

Kullanim:  python voiceover.py
"""
import asyncio
import os
import subprocess
import sys

import edge_tts

BASE = os.path.dirname(os.path.abspath(__file__))
FINAL = os.path.join(BASE, "UMAY_MULTI_TV_TANITIM_FINAL")
WORK = os.path.join(BASE, "work", "vo")
OUT = os.path.join(FINAL, "sesli")
VOICE = "tr-TR-EmelNeural"
BG_VOLUME = 0.16

VIDEOS = {
    "UMAY_MULTI_TV_GOOGLE_PLAY": [
        (0.0, 3.4, "UMAY Multi TV."),
        (3.6, 11.0, "Canlı televizyon: yüz yirmi kanal, tek bir listede."),
        (11.2, 18.6, "Üç kanalı aynı ekranda izleyin, her pencereye ayrı kanal seçin."),
        (18.8, 28.0, "Canlı yayını izleyin, desteklenen yayınları kaydedin."),
        (28.4, 33.8, "Radyo dinleyin, ekolayzırla sesi kendinize göre ayarlayın."),
        (34.0, 39.4, "Dünya radyoları: Amerika'dan Almanya'ya, tek dokunuşla."),
        (39.6, 46.8, "Kullanımınızı kişiselleştirin: veri tasarrufu ve kalite seçenekleri."),
        (47.2, 51.6, "UMAY Multi TV. Eğlence, sizin kontrolünüzde."),
    ],
    "UMAY_MULTI_TV_SHORT_15S": [
        (0.0, 2.6, "UMAY Multi TV."),
        (2.7, 5.3, "Televizyon ve radyo, tek uygulamada."),
        (5.4, 8.0, "Canlı TV, üç kanal tek ekran."),
        (8.1, 10.7, "Radyo, kayıt ve akıllı ayarlar."),
        (10.8, 13.4, "Kapalı teste katılın."),
    ],
    "UMAY_MULTI_TV_SOCIAL_68S": [
        (0.0, 4.2, "Televizyon ve radyo deneyimi, tek bir uygulamada."),
        (5.05, 13.25, "Canlı televizyon kanallarına ulaşın; izleme deneyiminizi kendi tercihlerinizle şekillendirin."),
        (14.1, 21.3, "Kanal listenizi düzenleyin, tercihlerinizi belirleyin."),
        (22.15, 24.55, "Üç kanal, tek ekran."),
        (24.7, 29.4, "Her pencereye ayrı kanal seçin."),
        (29.75, 37.95, "Canlı yayını izleyin; desteklenen yayınları kaydedin."),
        (38.8, 46.0, "Radyo dinleyin, ekolayzırla sesi kendinize göre ayarlayın."),
        (46.85, 54.05, "Veri tasarrufu ve kullanım seçenekleriyle deneyiminizi düzenleyin."),
        (55.9, 60.3, "Ülke ve dil tercihlerinizi belirleyin."),
        (60.95, 66.35, "UMAY Multi TV. Eğlence, sizin kontrolünüzde."),
    ],
}

EN = {
    "UMAY Multi TV.": "UMAY Multi TV.",
    "Canlı televizyon: yüz yirmi kanal, tek bir listede.": "Live television: one hundred twenty channels in a single list.",
    "Üç kanalı aynı ekranda izleyin, her pencereye ayrı kanal seçin.": "Watch three channels on one screen and pick a different channel for each window.",
    "Canlı yayını izleyin, desteklenen yayınları kaydedin.": "Watch live broadcasts and record the streams that support it.",
    "Radyo dinleyin, ekolayzırla sesi kendinize göre ayarlayın.": "Listen to radio and fine tune the sound with the equalizer.",
    "Dünya radyoları: Amerika'dan Almanya'ya, tek dokunuşla.": "Radio stations from around the world, from the USA to Germany, with one tap.",
    "Kullanımınızı kişiselleştirin: veri tasarrufu ve kalite seçenekleri.": "Personalise your experience with data saver and quality options.",
    "UMAY Multi TV. Eğlence, sizin kontrolünüzde.": "UMAY Multi TV. Entertainment under your control.",
    "UMAY Multi TV. Televizyon ve radyo, tek uygulamada.": "UMAY Multi TV. Television and radio in one app.",
    "Canlı TV.": "Live TV.",
    "Televizyon ve radyo, tek uygulamada.": "Television and radio in a single app.",
    "Canlı TV, üç kanal tek ekran.": "Live TV, three channels on one screen.",
    "Üç kanal, tek ekran.": "Three channels, one screen.",
    "Radyo, kayıt ve akıllı ayarlar.": "Radio, recording and smart settings.",
    "Kapalı teste katılın.": "Join the closed test.",
    "Televizyon ve radyo deneyimi, tek bir uygulamada.": "Television and radio, in a single app.",
    "Canlı televizyon kanallarına ulaşın; izleme deneyiminizi kendi tercihlerinizle şekillendirin.": "Reach live TV channels and shape your viewing experience your own way.",
    "Kanal listenizi düzenleyin, tercihlerinizi belirleyin.": "Arrange your channel list and set your preferences.",
    "Her pencereye ayrı kanal seçin.": "Pick a separate channel for every window.",
    "Canlı yayını izleyin; desteklenen yayınları kaydedin.": "Watch live broadcasts and record the supported streams.",
    "Radyo dinleyin, ekolayzırla sesi kendinize göre ayarlayın.": "Listen to the radio and tune the sound with the equalizer.",
    "Veri tasarrufu ve kullanım seçenekleriyle deneyiminizi düzenleyin.": "Adjust the experience with data saver and usage options.",
    "Ülke ve dil tercihlerinizi belirleyin.": "Set your country and language preferences.",
}


def ffprobe_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", path],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


async def synth(text, path, rate="+0%"):
    await edge_tts.Communicate(text, VOICE, rate=rate).save(path)


def tts_segment(idx, text, window, work_dir):
    """Ses uret; pencereye sigmazsa hizi artirip tekrar dene."""
    path = os.path.join(work_dir, "seg%02d.mp3" % idx)
    asyncio.run(synth(text, path))
    dur = ffprobe_duration(path)
    if dur > window * 0.97:
        pct = int(round((dur / (window * 0.97) - 1) * 100)) + 3
        pct = min(pct, 55)
        asyncio.run(synth(text, path, rate="+%d%%" % pct))
        dur = ffprobe_duration(path)
    return path, dur


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)


def write_srt(path, cues):
    lines = []
    for i, (start, end, text) in enumerate(cues, 1):
        lines.append(str(i))
        lines.append("%s --> %s" % (srt_time(start), srt_time(end)))
        lines.append(text)
        lines.append("")
    with open(path, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write("\n".join(lines).replace("\n", "\r\n"))


def build(name, segments):
    video = os.path.join(FINAL, name + ".mp4")
    work_dir = os.path.join(WORK, name)
    os.makedirs(work_dir, exist_ok=True)
    total = ffprobe_duration(video)

    seg_files = []
    for i, (start, end, text) in enumerate(segments):
        path, dur = tts_segment(i, text, end - start, work_dir)
        seg_files.append((path, start, dur))
        print("  %-2d %5.1fs-%-5.1fs ses=%4.1fs  %s" % (i + 1, start, end, dur, text[:48]))

    # seslendirme sahneleri asarsa videoyu uzatmak yerine kirp
    inputs = ["-i", video]
    for path, _, _ in seg_files:
        inputs += ["-i", path]

    parts = ["[0:a]volume=%.2f[bg]" % BG_VOLUME]
    mix_inputs = ["[bg]"]
    for i, (_, start, _) in enumerate(seg_files):
        ms = int(round(start * 1000))
        parts.append("[%d:a]adelay=%d|%d,volume=2.0,apad=pad_dur=0.4[v%d]" % (i + 1, ms, ms, i))
        mix_inputs.append("[v%d]" % i)

    graph = ";".join(parts) + ";" + "".join(mix_inputs) + \
        "amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.92[aout]" % len(mix_inputs)

    out_path = os.path.join(OUT, name + "_SESLI.mp4")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", graph,
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-t", "%.3f" % total, "-movflags", "+faststart", out_path,
    ]
    subprocess.run(cmd, check=True)

    tr = [(s, e, t) for (s, e, t) in segments]
    en = [(s, e, EN[t]) for (s, e, t) in segments]
    write_srt(os.path.join(OUT, name + "_TR.srt"), tr)
    write_srt(os.path.join(OUT, name + "_EN.srt"), en)

    print("  -> %s  (%.1f sn, %.2f MB)" % (out_path, ffprobe_duration(out_path),
                                           os.path.getsize(out_path) / 1048576))


def main():
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for name, segments in VIDEOS.items():
        if only and only != name:
            continue
        print("[%s]" % name)
        build(name, segments)
    print("BITTI")


if __name__ == "__main__":
    sys.exit(main())
