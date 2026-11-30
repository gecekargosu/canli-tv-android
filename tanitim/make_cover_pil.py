#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kapak (1080x1920) ve Play feature graphic (1024x500) - PIL ile."""
import os
import subprocess
import sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_ad as b  # noqa: E402


def frame_png(sec=1.2):
    out = os.path.join(b.OUT, "cover_src.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(sec),
                    "-i", os.path.join(b.VID, "list_clean.mp4"),
                    "-frames:v", "1", out], check=True)
    return Image.open(out).convert("RGB")


def screen_in_phone(shot, sw, sh):
    """Kayit goruntusunu telefon ekrani deligine sigdir."""
    w, h = shot.size
    crop = shot.crop((0, 200, w, min(h, 2380)))
    scale = max(sw / crop.width, sh / crop.height)
    r = crop.resize((int(crop.width * scale) + 1, int(crop.height * scale) + 1),
                    Image.LANCZOS)
    x = (r.width - sw) // 2
    y = 0
    return r.crop((x, y, x + sw, y + sh))


def build_cover():
    bg = Image.open(os.path.join(b.OUT, f"bg_{b.VW}x{b.VH}.png")).convert("RGBA")
    shot = frame_png()

    sw, sh = 470, 1018
    frame_path, _fx, _fy, bw, bh, pad = b.phone_frame(sw, sh,
                                                      os.path.join(b.OUT, "frame_c.png"))
    frame = Image.open(frame_path).convert("RGBA")
    fw = bw + pad * 2
    fx = (b.VW - fw) // 2
    fy = 560

    canvas = bg.copy()
    scr = screen_in_phone(shot, sw, sh).convert("RGBA")
    canvas.alpha_composite(scr, (fx + pad + 34, fy + pad + 34))
    canvas.alpha_composite(frame, (fx, fy))

    # yazilar
    t1 = b.text_png("UMAY MULTI TV", 88, 800, b.WHITE, os.path.join(b.OUT, "cv1.png"),
                    tracking=2)
    t2 = b.text_png("Televizyon ve radyo, tek uygulamada.", 38, 400, b.GREY,
                    os.path.join(b.OUT, "cv2.png"), maxw=900)
    a1 = Image.open(os.path.join(b.OUT, "cv1.png")).convert("RGBA")
    a2 = Image.open(os.path.join(b.OUT, "cv2.png")).convert("RGBA")
    canvas.alpha_composite(a1, ((b.VW - a1.width) // 2, 210))
    canvas.alpha_composite(a2, ((b.VW - a2.width) // 2, 330))

    out = os.path.join(b.FINAL, "UMAY_MULTI_TV_COVER.jpg")
    canvas.convert("RGB").save(out, quality=92)
    print("kapak:", out)


def build_feature():
    shot = frame_png(1.6)
    sw, sh = 176, 382
    frame_path, _fx, _fy, bw, bh, pad = b.phone_frame(sw, sh,
                                                      os.path.join(b.OUT, "frame_f.png"))
    frame = Image.open(frame_path).convert("RGBA")
    fw = bw + pad * 2

    base = Image.open(os.path.join(b.OUT, f"bg_{b.LW}x{b.LH}.png")).convert("RGBA")
    base = base.resize((1024, 576), Image.LANCZOS).crop((0, 38, 1024, 538))
    canvas = base.copy()
    scr = screen_in_phone(shot, sw, sh).convert("RGBA")
    fx, fy = 690, 40
    canvas.alpha_composite(scr, (fx + pad + 34, fy + pad + 34))
    canvas.alpha_composite(frame, (fx, fy))

    b.text_png("UMAY MULTI TV", 60, 800, b.WHITE, os.path.join(b.OUT, "fv1.png"), tracking=1)
    b.text_png("Televizyon ve radyo, tek uygulamada.", 27, 400, b.GREY,
               os.path.join(b.OUT, "fv2.png"), maxw=560)
    a1 = Image.open(os.path.join(b.OUT, "fv1.png")).convert("RGBA")
    a2 = Image.open(os.path.join(b.OUT, "fv2.png")).convert("RGBA")
    canvas.alpha_composite(a1, (56, 150))
    canvas.alpha_composite(a2, (58, 240))

    out = os.path.join(b.FINAL, "FEATURE_GRAPHIC_1024x500.jpg")
    canvas.convert("RGB").save(out, quality=92)
    print("feature:", out)


if __name__ == "__main__":
    build_cover()
    build_feature()
