# -*- coding: utf-8 -*-
"""UMAY Multi TV ikonu — sade, kucuk boyutta okunur retro TV.

Cikti:
  res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher.png
  res/drawable-{...}/ic_launcher_foreground.png  (adaptive, 108dp tuval)
  site/public/img/logo-512.png                   (Play magaza ikonu)
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SS = 3                       # supersample
BASE = 1024                  # tasarim birimi
ORANGE = (242, 113, 10)      # #F2710A
ORANGE_L = (255, 154, 60)    # #FF9A3C
ORANGE_D = (150, 66, 6)      # govde alt
INK = (11, 18, 32)           # #0B1220 ekran
BG_TOP = (24, 37, 58)
BG_BOT = (10, 17, 28)


def vgrad(size, top, bot):
    w, h = size
    img = Image.new("RGB", (1, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        d.point((0, y), tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return img.resize((w, h))


def rr(d, box, r, fill=None, outline=None, width=0):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def draw_mark(img, scale, cx, cy):
    """TV govdesini (ekran + anten + sinyal) cizer; mark merkezi (cx,cy)."""
    d = ImageDraw.Draw(img)
    u = scale                        # 1 birim = u piksel (tasarim 1024'e gore)

    def X(v):
        return cx + (v - 512) * u

    def Y(v):
        return cy + (v - 512) * u

    # --- anten ---
    for (x1, y1, x2, y2) in ((404, 352, 344, 190), (620, 352, 680, 190)):
        d.line((X(x1), Y(y1), X(x2), Y(y2)), fill=(236, 241, 248, 255),
               width=int(26 * u), joint="curve")
        r = 19 * u
        d.ellipse((X(x2) - r, Y(y2) - r, X(x2) + r, Y(y2) + r), fill=ORANGE_L + (255,))

    # --- sinyal yaylari (sag ust) ---
    for i, rad in enumerate((60, 102, 144)):
        box = (X(792) - rad * u, Y(292) - rad * u, X(792) + rad * u, Y(292) + rad * u)
        d.arc(box, start=-78, end=12, fill=(255, 186, 112, 245), width=int((18 - i * 3) * u))

    # --- govde ---
    body = (X(150), Y(330), X(874), Y(800))
    rr(d, body, int(88 * u), fill=ORANGE + (255,))
    # govde kenari (koyu zeminden ayrisma)
    rr(d, body, int(88 * u), outline=(120, 54, 6, 255), width=int(8 * u))


    # --- ekran ---
    scr = (X(186), Y(362), X(838), Y(636))
    rr(d, scr, int(40 * u), fill=INK + (255,))

    # sol pencere: yesil saha + top
    g = (X(206), Y(382), X(506), Y(616))
    rr(d, g, int(24 * u), fill=(47, 143, 78, 255))
    d.line((X(356), Y(382), X(356), Y(616)), fill=(255, 255, 255, 120), width=int(6 * u))
    r = 44 * u
    d.ellipse((X(356) - r, Y(499) - r, X(356) + r, Y(499) + r),
              outline=(255, 255, 255, 235), width=int(9 * u))

    # sag pencere: mavi + oynat ucgeni
    b = (X(524), Y(382), X(818), Y(616))
    rr(d, b, int(24 * u), fill=(27, 59, 102, 255))
    tri = [(X(645), Y(438)), (X(645), Y(560)), (X(740), Y(499))]
    d.polygon(tri, fill=(255, 255, 255, 255))

    # --- hoparlor izgarasi ---
    for i in range(3):
        y = Y(690 + i * 40)
        d.line((X(206), y, X(470), y), fill=ORANGE_D + (255,), width=int(22 * u))

    # --- ses dugmesi ---
    r = 58 * u
    d.ellipse((X(736) - r, Y(714) - r, X(736) + r, Y(714) + r), fill=(28, 15, 5, 255))
    r2 = 40 * u
    d.ellipse((X(736) - r2, Y(714) - r2, X(736) + r2, Y(714) + r2), fill=(255, 206, 150, 255))
    d.line((X(736), Y(714), X(736), Y(714 - 26)), fill=(60, 32, 8, 255), width=int(9 * u))


def legacy(size):
    """Yuvarlatilmis arka planli, tam kanvas ikon."""
    S = size * SS
    bg = vgrad((S, S), BG_TOP, BG_BOT).convert("RGBA")
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=int(S * 0.22), fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(bg, (0, 0), mask)
    # mark: kanvasin %86'si
    draw_mark(img, (S / BASE) * 0.86, S / 2, S / 2 + S * 0.01)
    return img.resize((size, size), Image.LANCZOS)


def foreground(size):
    """Adaptive icon on plani: 108dp tuval, mark guvenli %64 alanda."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw_mark(img, (S / BASE) * 0.60, S / 2, S / 2)
    return img.resize((size, size), Image.LANCZOS)


DENS = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}

if __name__ == "__main__":
    for name, k in DENS.items():
        p = os.path.join(ROOT, "res", "mipmap-" + name, "ic_launcher.png")
        legacy(int(48 * k)).save(p)
        print("ikon", p, os.path.getsize(p))
        fp = os.path.join(ROOT, "res", "drawable-" + name, "ic_launcher_foreground.png")
        foreground(int(108 * k)).save(fp)
        print("on plan", fp, os.path.getsize(fp))

    os.makedirs(os.path.join(ROOT, "site", "public", "img"), exist_ok=True)
    big = legacy(1024)
    big.save(os.path.join(ROOT, "site", "public", "img", "logo-512.png"))
    big.resize((512, 512), Image.LANCZOS).save(os.path.join(ROOT, "site", "public", "img", "logo-512.png"))
    big.save(os.path.join(ROOT, "_tmp", "logo-1024.png"))
    print("magaza ikonu 512 yazildi")
