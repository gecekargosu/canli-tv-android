#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UMAY MULTI TV - reklam filmleri uretimi.

Kaynak: gercek uygulama ekran kayitlari (_tmp/vid/*.mp4).
Uretir:
  out/UMAY_MULTI_TV_SOCIAL_68S.mp4   1080x1920, 68 sn
  out/UMAY_MULTI_TV_GOOGLE_PLAY.mp4  1920x1080, ~55 sn
  out/UMAY_MULTI_TV_SHORT_15S.mp4    1080x1920, 15 sn
  out/UMAY_MULTI_TV_COVER.jpg, out/FEATURE_GRAPHIC_1024x500.jpg
  out/SOCIAL_TR.srt, GOOGLE_PLAY_TR.srt, SHORT_TR.srt
"""
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(ROOT, "..", "_tmp", "vid")
OUT = os.path.join(ROOT, "work")
FINAL = os.path.join(ROOT, "UMAY_MULTI_TV_TANITIM_FINAL")
FONT = os.path.join(ROOT, "assets", "fonts", "Inter-var.ttf")

BG1 = (8, 19, 33)
BG2 = (16, 31, 51)
ORANGE = (255, 138, 36)
BLUE = (80, 184, 255)
WHITE = (255, 255, 255)
GREY = (197, 206, 218)

VW, VH = 1080, 1920
LW, LH = 1920, 1080


def run(args, quiet=True):
    p = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if p.returncode != 0:
        sys.stderr.write(" ".join(args)[:600] + "\n" + p.stderr[-1800:] + "\n")
        raise SystemExit(1)
    return p


def font(size, weight=400):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([14, weight])
    except Exception:
        try:
            f.set_variation_by_name({400: "Regular", 600: "SemiBold", 700: "Bold",
                                     800: "ExtraBold"}.get(weight, "Regular"))
        except Exception:
            pass
    return f


def text_png(text, size, weight, color, path, tracking=0, maxw=0):
    f = font(size, weight)
    pad = 12
    tmp = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(tmp)
    if tracking:
        w = int(sum(d.textlength(c, font=f) + tracking for c in text))
    else:
        w = int(d.textlength(text, font=f))
    lines = [text]
    if maxw and w > maxw:
        words, lines, cur = text.split(), [], ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        w = max(int(d.textlength(l, font=f)) for l in lines)
    hgt = int(size * 1.32) * len(lines)
    img = Image.new("RGBA", (w + pad * 2, hgt + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = pad
    for ln in lines:
        if tracking:
            x = pad
            for c in ln:
                d.text((x, y), c, font=f, fill=color)
                x += d.textlength(c, font=f) + tracking
        else:
            d.text((pad, y), ln, font=f, fill=color)
        y += int(size * 1.32)
    img.save(path)
    return img.size


def gradient(w, h):
    img = Image.new("RGB", (w, h), BG1)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        c = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img


def glow(img, center, radius, color, alpha):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([center[0] - radius, center[1] - radius,
               center[0] + radius, center[1] + radius],
              fill=color + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.55))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def backdrop(w, h, seed=0):
    img = gradient(w, h)
    img = glow(img, (int(w * 0.86), int(h * 0.16)), int(w * 0.55), ORANGE, 46)
    img = glow(img, (int(w * 0.08), int(h * 0.88)), int(w * 0.5), BLUE, 34)
    img = glow(img, (int(w * 0.5), int(h * 0.45)), int(w * 0.7), (10, 22, 38), 120)
    # ince diyagonal cizgiler (cok hafif)
    d = ImageDraw.Draw(img)
    for i in range(-h, w, 120):
        d.line([(i, 0), (i + h, h)], fill=(12, 26, 42), width=1)
    img.save(os.path.join(OUT, f"bg_{w}x{h}.png"))
    return os.path.join(OUT, f"bg_{w}x{h}.png")


def phone_frame(sw, sh, path):
    """Telefon govdesi + cerceve; ekran alani seffaf."""
    pad = 90
    bw, bh = sw + 2 * 34, sh + 2 * 34
    W, H = bw + pad * 2, bh + pad * 2
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # golge
    sh_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh_layer).rounded_rectangle(
        [pad + 16, pad + 44, pad + bw + 16, pad + bh + 60], 74, fill=(0, 0, 0, 150))
    img = Image.alpha_composite(img, sh_layer.filter(ImageFilter.GaussianBlur(34)))
    d = ImageDraw.Draw(img)
    # govde
    d.rounded_rectangle([pad, pad, pad + bw, pad + bh], 72, fill=(9, 12, 18, 255))
    d.rounded_rectangle([pad + 3, pad + 3, pad + bw - 3, pad + bh - 3], 70,
                        outline=(46, 58, 78, 255), width=3)
    # ekran deliği (seffaf)
    hole = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hole).rounded_rectangle(
        [pad + 34, pad + 34, pad + bw - 34, pad + bh - 34], 46, fill=255)
    alpha = img.split()[3]
    alpha = Image.composite(Image.new("L", (W, H), 0), alpha, hole)
    img.putalpha(alpha)
    # kenar dugmeleri (kamera deligi yok: uygulama basligi kesilmesin)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([pad - 9, pad + bh * 0.22, pad + 1, pad + bh * 0.30], 5,
                        fill=(24, 31, 43, 255))
    d.rounded_rectangle([pad + bw - 1, pad + bh * 0.20, pad + bw + 9, pad + bh * 0.27], 5,
                        fill=(24, 31, 43, 255))
    img.save(path)
    return path, pad + 34, pad + 34, bw, bh, pad


def srcco(name, start, dur):
    path = os.path.join(VID, name)
    return path if os.path.isabs(name) else path, start, dur


# ---------------- sahneler ----------------

def scene_vertical(spec, idx):
    """Tek sahne: telefon ya da tam ekran + baslik/altyazi + turuncu cizgi."""
    dur = spec["dur"]
    bg = os.path.join(OUT, f"bg_{VW}x{VH}.png")
    src = os.path.join(VID, spec["src"])
    start = spec["start"]
    out = os.path.join(OUT, f"v{idx:02d}.mp4")

    texts = []
    if spec.get("kicker"):
        p = os.path.join(OUT, f"v{idx}_k.png")
        text_png(spec["kicker"], 30, 700, ORANGE, p, tracking=7)
        texts.append(p)
    if spec.get("title"):
        p = os.path.join(OUT, f"v{idx}_t.png")
        text_png(spec["title"], 52 if len(spec["title"]) > 24 else 58, 800, WHITE, p, maxw=940)
        texts.append(p)
    if spec.get("sub"):
        p = os.path.join(OUT, f"v{idx}_s.png")
        text_png(spec["sub"], 34, 400, GREY, p, maxw=940)
        texts.append(p)

    phone = spec["kind"] == "phone"
    args = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", bg, "-i", src]
    if phone:
        sw, sh = 600, 1300
        frame, _fx, _fy, bw, bh, pad = phone_frame(sw, sh, os.path.join(OUT, "frame_v.png"))
        frame_w = bw + pad * 2
        frame_x = (VW - frame_w) // 2
        frame_y = 300
        sx, sy = frame_x + pad + 34, frame_y + pad + 34
        args += ["-i", frame]
        base = ([f"[1:v]trim=start={start}:duration={dur},setpts=PTS-STARTPTS,"
                 f"crop=1280:2180:0:200,"
                 f"scale={sw}:{sh}:force_original_aspect_ratio=increase,"
                 f"crop={sw}:{sh},setsar=1[s]",
                 f"[0:v]scale={VW}:{VH},fps=30,format=rgba[bg]",
                 f"[bg][s]overlay={sx}:{sy}:shortest=1[o1]",
                 f"[2:v]format=rgba[f]",
                 f"[o1][f]overlay={frame_x}:{frame_y}[base]"])
        first_text_in = 3
        scrim_h = 360
        y = 130
    else:
        base = ([f"[1:v]trim=start={start}:duration={dur},setpts=PTS-STARTPTS,"
                 f"crop=1280:2000:0:440,"
                 f"scale={VW}:{VH}:force_original_aspect_ratio=increase,"
                 f"crop={VW}:{VH},setsar=1[s]",
                 f"[0:v]scale={VW}:{VH},fps=30,format=rgba[bg]",
                 f"[bg][s]overlay=0:0:shortest=1[base]"])
        first_text_in = 2
        scrim_h = 440
        y = 78

    for t in texts:
        args += ["-loop", "1", "-i", t]
    n_text = len(texts)
    anull = first_text_in + n_text
    args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]

    steps = list(base)
    steps.append(f"[base]drawbox=x=0:y=0:w={VW}:h={scrim_h}:"
                 f"color=0x081321@0.90:t=fill[sc]")
    last = "sc"
    for j in range(n_text):
        src_idx = first_text_in + j
        tp = texts[j]
        w = Image.open(tp).width
        steps.append(f"[{src_idx}:v]format=rgba,"
                     f"fade=t=in:st=0.35:d=0.6:alpha=1,"
                     f"fade=t=out:st={max(dur - 0.7, 1.2):.2f}:d=0.55:alpha=1[a{j}]")
        steps.append(f"[{last}][a{j}]overlay={(VW - w) // 2}:{y}[b{j}]")
        last = f"b{j}"
        y += Image.open(tp).height - 10
    steps.append(f"[{last}]drawbox=x={(VW - 220) // 2}:y={y + 4}:w=220:h=4:"
                 f"color=0xFF8A24@0.95:t=fill,format=yuv420p[v]")

    args += ["-filter_complex", ";".join(steps), "-map", "[v]", "-map", f"{anull}:a",
             "-t", str(dur), "-r", "30", "-c:v", "libx264", "-preset", "medium",
             "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", out]
    run(args)
    return out


def xfade_chain(clips, out, fade=0.45, durs=None):
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for c in clips:
        args += ["-i", c]
    steps = []
    last = "0:v"
    off = 0.0
    for i in range(1, len(clips)):
        off += durs[i - 1] - fade
        steps.append(f"[{last}][{i}:v]xfade=transition=fade:duration={fade}:"
                     f"offset={off:.3f}[x{i}]")
        last = f"x{i}"
    steps.append(f"[{last}]format=yuv420p[v]")
    args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    args += ["-filter_complex", ";".join(steps), "-map", "[v]",
             "-map", f"{len(clips)}:a", "-shortest",
             "-c:v", "libx264", "-preset", "medium", "-crf", "19",
             "-c:a", "aac", "-b:a", "128k", out]
    run(args)
    return out



def soft_cut(clips, out, fade=0.35):
    """Her klibin basina/sonuna kisa karartma ekleyip birlestirir (xfade'den hizli)."""
    parts = []
    for i, c in enumerate(clips):
        d = dur_of(c)
        o = os.path.join(OUT, f"cut_{os.path.basename(c)}")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", c, "-vf",
             f"fade=t=in:st=0:d={fade},fade=t=out:st={max(d - fade, 0.1):.2f}:d={fade}",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
             "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "128k", o])
        parts.append(o)
    # Parcalari yeniden kodlayarak birlestir: -c copy, ayri kodlanmis
    # parcalarin B-frame sinirlarinda tek karelik siyah bozulma birakiyordu.
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for pth in parts:
        args += ["-i", pth]
    n = len(parts)
    fc = "".join(f"[{i}:v][{i}:a]" for i in range(n))
    fc += f"concat=n={n}:v=1:a=1[v][a]"
    args += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
             "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "128k", out]
    run(args)
    return out


def srt(entries, path):
    def ts(t):
        h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
        return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(entries, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")


def dur_of(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                      "-of", "csv=p=0", p]).stdout.strip())


SOCIAL = [
    dict(kind="phone", src="list_clean.mp4", start=0.6, dur=5.5,
         kicker="UMAY MULTI TV", title="TELEVİZYON VE RADYO,", sub="TEK UYGULAMADA."),
    dict(kind="full", src="list_clean.mp4", start=0.8, dur=9.5,
         kicker="CANLI TV", title="120 KANAL, TEK LİSTE", sub="Kanallarına kolayca ulaş."),
    dict(kind="full", src="seg2/s03.mp4", start=4.0, dur=8.5,
         kicker="KENDİ LİSTEN", title="KANALLARINI KENDİN YÖNET",
         sub="Sırala, gizle, favorine ekle."),
    dict(kind="card4", src="multi4.mp4", start=15.0, dur=3.0,
         kicker="", title="3", sub="KANAL, TEK EKRAN"),
    dict(kind="phone", src="multi4.mp4", start=15.5, dur=5.5,
         kicker="ÇOKLU EKRAN", title="HER PENCEREYE AYRI KANAL",
         sub="Pencereye dokun, kanalı seç."),
    dict(kind="phone", src="seg2/s05.mp4", start=11.0, dur=9.5,
         kicker="KAYIT", title="CANLI YAYIN VE KAYIT", sub="İzlerken kaydet, sonra aç."),
    dict(kind="phone", src="seg2/s09.mp4", start=0.6, dur=8.5,
         kicker="RADYO", title="RADYO DENEYİMİ", sub="Ekolayzır ile sesini kişiselleştir."),
    dict(kind="full", src="seg2p/s10.mp4", start=3.5, dur=9.5,
         kicker="EKONOMİ MODU", title="İNTERNETİNİ VERİMLİ KULLAN",
         sub="Düşük kalite, günlük kullanım sayacı."),
    dict(kind="phone", src="seg2p/s12.mp4", start=1.2, dur=5.5,
         kicker="TERCİHLER", title="ÜLKE VE DİL", sub="56 ülke, 4 arayüz dili."),
    dict(kind="phone", src="list_clean.mp4", start=2.0, dur=6.0,
         kicker="UMAY MULTI TV", title="EĞLENCE, SENİN KONTROLÜNDE.",
         sub="Kapalı teste katıl · Google Play"),
]


def build_social():
    clips = []
    for i, sp in enumerate(SOCIAL):
        if sp["kind"] == "card4":
            clips.append(card4(i))
        else:
            clips.append(scene_vertical(sp, i))
    durs = [dur_of(c) for c in clips]
    out = os.path.join(OUT, "social_raw.mp4")
    xfade_chain(clips, out, 0.45, durs)
    return out, durs


def card4(idx):
    bg = os.path.join(OUT, f"bg_{VW}x{VH}.png")
    out = os.path.join(OUT, f"v{idx:02d}.mp4")
    big = os.path.join(OUT, "big4.png")
    sub = os.path.join(OUT, "big4sub.png")
    text_png("3", 520, 800, ORANGE, big)
    text_png("KANAL, TEK EKRAN", 62, 800, WHITE, sub, tracking=4)
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", bg, "-i", big, "-i", sub,
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex",
         f"[0:v]scale={VW}:{VH},fps=30[bg];"
         f"[1:v]format=rgba,fade=t=in:st=0.05:d=0.35:alpha=1,"
         f"scale=iw*1.06:ih*1.06[o1];"
         f"[bg][o1]overlay=(W-w)/2:520[o2];"
         f"[2:v]format=rgba,fade=t=in:st=0.45:d=0.5:alpha=1[o3];"
         f"[o2][o3]overlay=(W-w)/2:1120,format=yuv420p[v]",
         "-map", "[v]", "-map", "3:a", "-t", "3.0", "-c:v", "libx264", "-preset", "medium",
         "-crf", "19", "-r", "30", "-c:a", "aac", "-b:a", "128k", out])
    return out


def build_play():
    """Yatay 1920x1080: bulanik zemin + ortada dikey ekran karti + solda yazi."""
    scenes = [
        ("list_clean.mp4", 0.8, 4.0, "UMAY MULTI TV", "Canlı TV ve radyo, tek uygulamada."),
        ("list_clean.mp4", 1.2, 8.0, "CANLI TV", "120 kanal, tek listede."),
        ("multi4.mp4", 15.0, 8.0, "3 KANAL, TEK EKRAN", "Her pencereye ayrı kanal."),
        ("seg2/s05.mp4", 11.0, 10.0, "YAYIN VE KAYIT", "İzlerken kaydet."),
        ("de_radio_clean.mp4", 0.5, 6.0, "RADYO VE SES AYARLARI", "SWR3 · Almanya"),
        ("us_radio.mp4", 0.3, 6.0, "DÜNYA RADYOLARI", "ABD, Almanya · 56 ülke"),
        ("seg2p/s10.mp4", 0.6, 8.0, "KULLANIMINI KİŞİSELLEŞTİR", "Ekonomi modu, veri sayacı."),
        ("seg2p/s12.mp4", 0.6, 5.0, "UMAY MULTI TV", "Eğlence, senin kontrolünde."),
    ]
    clips, durs = [], []
    for i, (src, start, d, title, sub) in enumerate(scenes):
        kp = os.path.join(OUT, f"p{i}_k.png")
        tpx = os.path.join(OUT, f"p{i}_t.png")
        spx = os.path.join(OUT, f"p{i}_s.png")
        text_png("UMAY MULTI TV", 26, 700, ORANGE, kp, tracking=8)
        text_png(title, 62, 800, WHITE, tpx, maxw=820)
        text_png(sub, 34, 400, GREY, spx, maxw=820)
        # 1080p yatay tuvalde telefon govdesi (pad dahil) 980 px'i gecmemeli.
        sc_w, sc_h = 340, 732
        frame, fox, foy, bw, bh, pad = phone_frame(sc_w, sc_h, os.path.join(OUT, "frame_l.png"))
        px = LW - (bw + pad * 2) - 70
        py = (LH - (bh + pad * 2)) // 2
        sx, sy = px + pad + 34, py + pad + 34
        out = os.path.join(OUT, f"p{i:02d}.mp4")
        run(["ffmpeg", "-y", "-loglevel", "error",
             "-loop", "1", "-i", os.path.join(OUT, f"bg_{LW}x{LH}.png"),
             "-i", os.path.join(VID, src), "-i", frame,
             "-loop", "1", "-i", kp, "-loop", "1", "-i", tpx, "-loop", "1", "-i", spx,
             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
             "-filter_complex",
             f"[1:v]trim=start={start}:duration={d},setpts=PTS-STARTPTS,"
             f"crop=iw:ih-240:0:100,"
             f"scale={sc_w}:{sc_h}:force_original_aspect_ratio=increase,"
             f"crop={sc_w}:{sc_h},setsar=1[s];"
             f"[0:v]scale={LW}:{LH},fps=30[bg];"
             f"[bg][s]overlay={sx}:{sy}:shortest=1[o1];"
             f"[2:v]format=rgba[f];[o1][f]overlay={px}:{py}[o2];"
             f"[3:v]format=rgba,fade=t=in:st=0.3:d=0.6:alpha=1[a1];"
             f"[4:v]format=rgba,fade=t=in:st=0.5:d=0.6:alpha=1[a2];"
             f"[5:v]format=rgba,fade=t=in:st=0.8:d=0.6:alpha=1[a3];"
             f"[o2][a1]overlay=110:296[o3];[o3][a2]overlay=110:362[o4];"
             f"[o4][a3]overlay=110:596,drawbox=x=110:y=346:w=150:h=4:"
             f"color=0xFF8A24@1:t=fill,format=yuv420p[v]",
             "-map", "[v]", "-map", "6:a", "-t", str(d),
             "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", "30",
             "-c:a", "aac", "-b:a", "128k", out])
        clips.append(out)
        durs.append(dur_of(out))
    out = os.path.join(OUT, "play_raw.mp4")
    soft_cut(clips, out, 0.35)
    return out, durs


def build_short():
    scenes = [
        ("list_clean.mp4", 0.6, 3.0, "UMAY MULTI TV", "Televizyon ve radyo, tek uygulamada."),
        ("list_clean.mp4", 1.2, 3.0, "CANLI TV", ""),
        ("multi4.mp4", 15.5, 3.0, "3 KANAL, TEK EKRAN", ""),
        ("seg2/s09.mp4", 0.6, 3.0, "RADYO • KAYIT • AKILLI AYARLAR", ""),
        ("list_clean.mp4", 2.0, 3.0, "UMAY MULTI TV",
         "KAPALI TESTE KATIL"),
    ]
    clips, durs = [], []
    for i, (src, start, d, title, sub) in enumerate(scenes):
        tpx = os.path.join(OUT, f"s{i}_t.png")
        spx = os.path.join(OUT, f"s{i}_s.png")
        sized = 52 if len(title) < 26 else 40
        text_png(title, sized, 800, WHITE, tpx, maxw=900)
        has_sub = bool(sub)
        if has_sub:
            text_png(sub, 34, 600, ORANGE if "KATIL" in sub else GREY, spx, maxw=900)
        out = os.path.join(OUT, f"s{i:02d}.mp4")
        args = ["ffmpeg", "-y", "-loglevel", "error",
                "-loop", "1", "-i", os.path.join(OUT, f"bg_{VW}x{VH}.png"),
                "-i", os.path.join(VID, src), "-loop", "1", "-i", tpx]
        if has_sub:
            args += ["-loop", "1", "-i", spx]
        n_in = sum(1 for a in args if a == "-i")
        args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        ai = n_in
        fc = (f"[1:v]trim=start={start}:duration={d},setpts=PTS-STARTPTS,"
              f"scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH},setsar=1[s];"
              f"[0:v]scale={VW}:{VH},fps=30[bg];[bg][s]overlay=0:0:shortest=1[o1];"
              f"[o1]drawbox=x=0:y=1240:w={VW}:h=560:color=0x081321@0.86:t=fill[o2];"
              f"[2:v]format=rgba,fade=t=in:st=0.15:d=0.5:alpha=1[a1];"
              f"[o2][a1]overlay=(W-w)/2:1330[o3]")
        last = "o3"
        if has_sub:
            fc += (f";[3:v]format=rgba,fade=t=in:st=0.45:d=0.5:alpha=1[a2];"
                   f"[{last}][a2]overlay=(W-w)/2:1470[o4]")
            last = "o4"
        fc += f";[{last}]format=yuv420p[v]"
        args += ["-filter_complex", fc, "-map", "[v]", "-map", f"{ai}:a", "-t", str(d),
                 "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", "30",
                 "-c:a", "aac", "-b:a", "128k", out]
        run(args)
        clips.append(out)
        durs.append(dur_of(out))
    out = os.path.join(OUT, "short_raw.mp4")
    soft_cut(clips, out, 0.3)
    return out, durs


def make_cover():
    """1080x1920 kapak + 1024x500 feature graphic."""
    bg = os.path.join(OUT, f"bg_{VW}x{VH}.png")
    frame, fox, foy, bw, bh, pad = phone_frame(470, 1018, os.path.join(OUT, "frame_c.png"))
    px = (VW - (bw + pad * 2)) // 2
    t1 = os.path.join(OUT, "c1.png"); t2 = os.path.join(OUT, "c2.png")
    text_png("UMAY MULTI TV", 86, 800, WHITE, t1, tracking=2)
    text_png("Televizyon ve radyo, tek uygulamada.", 40, 400, GREY, t2, maxw=900)
    out = os.path.join(FINAL, "UMAY_MULTI_TV_COVER.jpg")
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", bg,
         "-ss", "1.2", "-i", os.path.join(VID, "list_clean.mp4"),
         "-i", frame, "-i", t1, "-i", t2,
         "-filter_complex",
         f"[1:v]trim=duration=1,scale=470:1018:force_original_aspect_ratio=increase,"
         f"crop=470:1018,setsar=1[s];[0:v]scale={VW}:{VH}[bg];"
         f"[bg][s]overlay={px + pad + 34}:{600 + pad + 34}[o1];[2:v]format=rgba[f];"
         f"[o1][f]overlay={px}:600[o2];"
         f"[3:v]format=rgba[a];[o2][a]overlay=(W-w)/2:230[o3];"
         f"[4:v]format=rgba[b];[o3][b]overlay=(W-w)/2:330,format=yuv420p[o4];"
         f"[o4]drawbox=x={(VW - 200) // 2}:y=430:w=200:h=4:color=0xFF8A24@1:t=fill,"
         f"format=yuv420p[v]",
         "-map", "[v]", "-frames:v", "1", "-q:v", "2", out])

    # feature graphic 1024x500
    bg2 = os.path.join(OUT, f"bg_{LW}x{LH}.png")
    ft1 = os.path.join(OUT, "f1.png"); ft2 = os.path.join(OUT, "f2.png")
    text_png("UMAY MULTI TV", 64, 800, WHITE, ft1, tracking=1)
    text_png("Televizyon ve radyo, tek uygulamada.", 30, 400, GREY, ft2, maxw=560)
    out2 = os.path.join(FINAL, "FEATURE_GRAPHIC_1024x500.jpg")
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", bg2,
         "-ss", "1.0", "-i", os.path.join(VID, "list_clean.mp4"),
         "-i", ft1, "-i", ft2,
         "-filter_complex",
         f"[1:v]trim=duration=1,scale=-2:440,crop=200:440:0:0,setsar=1[s];"
         f"[0:v]scale={LW}:{LH},crop=1024:500[bg];"
         f"[bg][s]overlay=800:30[o1];[2:v]format=rgba[a];[o1][a]overlay=60:120[o2];"
         f"[3:v]format=rgba[b];[o2][b]overlay=62:220,format=yuv420p[o3];"
         f"[o3]drawbox=x=62:y=200:w=150:h=4:color=0xFF8A24@1:t=fill,"
         f"scale=1024:500,format=yuv420p[v]",
         "-map", "[v]", "-frames:v", "1", "-q:v", "2", out2])


VOICE = """UMAY MULTI TV — SESLENDİRME METNİ (yaklaşık 68 sn)

1.  (0:00) Televizyon ve radyo deneyimi, tek bir uygulamada.
2.  (0:05) Canlı televizyon kanallarına ulaş; izleme deneyimini kendi tercihlerinle şekillendir.
3.  (0:14) Kanal listeni düzenle, tercihlerini belirle.
4.  (0:22) Üç kanalı aynı ekranda takip et.
5.  (0:25) Her pencereye ayrı kanal seç; çoklu ekran deneyimini keşfet.
6.  (0:32) Canlı yayın oynatıcını kullan, desteklenen kayıt özellikleriyle içeriklerini yönet.
7.  (0:41) Radyo dinle; ekolayzır ayarlarıyla ses deneyimini kişiselleştir.
8.  (0:49) Veri tasarrufu ve kullanım seçenekleriyle deneyimini ihtiyaçlarına göre düzenle.
9.  (0:57) Ülke ve dil tercihlerini belirle.
10. (1:02) UMAY Multi TV. Eğlence, senin kontrolünde.

Ton: tok, sakin, güven veren; abartılı spikerlik yok. Hız: orta.
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(FINAL, exist_ok=True)
    if not os.path.exists(os.path.join(OUT, f"bg_{VW}x{VH}.png")):
        backdrop(VW, VH)
    if not os.path.exists(os.path.join(OUT, f"bg_{LW}x{LH}.png")):
        backdrop(LW, LH)

    social, sd = build_social()
    play, pd = build_play()
    short, shd = build_short()

    run(["ffmpeg", "-y", "-loglevel", "error", "-i", social, "-c", "copy",
         os.path.join(FINAL, "UMAY_MULTI_TV_SOCIAL_68S.mp4")])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", play, "-c", "copy",
         os.path.join(FINAL, "UMAY_MULTI_TV_GOOGLE_PLAY.mp4")])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", short, "-c", "copy",
         os.path.join(FINAL, "UMAY_MULTI_TV_SHORT_15S.mp4")])

    make_cover()

    # altyazilar (sahne baslangiclarina gore, xfade payi dusulerek)
    def starts(durs, fade):
        t, acc = [], 0.0
        for d in durs:
            t.append(acc)
            acc += d - fade
        return t

    st = starts(sd, 0.45)
    lines = [s["kick"] if "kick" in s else "" for s in SOCIAL]
    srt([(st[0], st[0] + 4.2, "Televizyon ve radyo deneyimi, tek bir uygulamada."),
         (st[1], st[1] + 8.2, "Canlı televizyon kanallarına ulaş."),
         (st[2], st[2] + 7.2, "Kanal listeni düzenle, tercihlerini belirle."),
         (st[3], st[3] + 2.4, "Üç kanal, tek ekran."),
         (st[4], st[4] + 4.7, "Her pencereye ayrı kanal seç."),
         (st[5], st[5] + 8.2, "Canlı yayını izle, desteklenen yayınları kaydet."),
         (st[6], st[6] + 7.2, "Radyo dinle, ekolayzırla sesini ayarla."),
         (st[7], st[7] + 7.2, "Veri tasarrufu ve kullanım seçenekleri."),
         (st[8], st[8] + 4.4, "Ülke ve dil tercihleri."),
         (st[9], st[9] + 5.4, "UMAY Multi TV. Eğlence, senin kontrolünde.")],
        os.path.join(FINAL, "SOCIAL_TR.srt"))

    ps = starts(pd, 0.4)
    srt([(ps[0], ps[0] + 3.4, "UMAY Multi TV."),
         (ps[1], ps[1] + 7.4, "Canlı TV, 120 kanal tek listede."),
         (ps[2], ps[2] + 7.4, "3 kanal, tek ekran."),
         (ps[3], ps[3] + 9.2, "Yayın ve kayıt."),
         (ps[4], ps[4] + 5.4, "Radyo ve ses ayarları."),
         (ps[5], ps[5] + 5.4, "Dünya radyoları: ABD, Almanya."),
         (ps[6], ps[6] + 7.2, "Kullanımını kişiselleştir."),
         (ps[7], ps[7] + 4.4, "Eğlence, senin kontrolünde.")],
        os.path.join(FINAL, "GOOGLE_PLAY_TR.srt"))

    ss = starts(shd, 0.3)
    srt([(ss[0], ss[0] + 2.6, "UMAY Multi TV. Televizyon ve radyo, tek uygulamada."),
         (ss[1], ss[1] + 2.6, "Canlı TV."),
         (ss[2], ss[2] + 2.6, "3 kanal, tek ekran."),
         (ss[3], ss[3] + 2.6, "Radyo, kayıt, akıllı ayarlar."),
         (ss[4], ss[4] + 2.6, "Kapalı teste katıl.")],
        os.path.join(FINAL, "SHORT_TR.srt"))

    with open(os.path.join(FINAL, "VOICEOVER_SCRIPT.txt"), "w", encoding="utf-8") as f:
        f.write(VOICE)

    for p in ["UMAY_MULTI_TV_SOCIAL_68S.mp4", "UMAY_MULTI_TV_GOOGLE_PLAY.mp4",
              "UMAY_MULTI_TV_SHORT_15S.mp4"]:
        fp = os.path.join(FINAL, p)
        print(p, round(dur_of(fp), 2), "sn",
              round(os.path.getsize(fp) / 1048576, 1), "MB")


if __name__ == "__main__":
    main()
