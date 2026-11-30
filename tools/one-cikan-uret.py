# -*- coding: utf-8 -*-
"""Play Store öne çıkan görsel (1024x500) — güncel sayılarla.
Kullanım: python tools/one-cikan-uret.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON = os.path.join(ROOT, "docs", "play", "ikon-512.png")
OUT = os.path.join(ROOT, "docs", "play", "one-cikan-1024x500.png")
W, H = 1024, 500

FONT_DIR = "C:/Windows/Fonts"
def font(name, size, bold=False):
    cands = [os.path.join(FONT_DIR, n) for n in
             ([name + "bd.ttf", name + "b.ttf", "segoeuib.ttf"] if bold
              else [name + ".ttf", name + "bd.ttf", "segoeui.ttf"])]
    for c in cands:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

# arka plan: koyu lacivert -> siyah degrade + hafif turuncu ışık
img = Image.new("RGB", (W, H), (9, 14, 21))
px = img.load()
for y in range(H):
    for x in range(W):
        t = (x / W) * 0.6 + (y / H) * 0.4
        r = int(11 + 10 * t); g = int(17 + 8 * t); b = int(26 + 12 * t)
        # sağ üstte turuncu hale
        d = ((x - 880) ** 2 + (y - 60) ** 2) ** 0.5
        if d < 320:
            f = (1 - d / 320) ** 2 * 0.55
            r = int(r + 90 * f); g = int(g + 34 * f); b = int(b + 6 * f)
        px[x, y] = (r, g, b)

d = ImageDraw.Draw(img, "RGBA")

# ikon
if os.path.exists(ICON):
    ic = Image.open(ICON).convert("RGBA")
    ic = ic.resize((150, 150), Image.LANCZOS)
    mask = Image.new("L", (150, 150), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 149, 149], radius=34, fill=255)
    img.paste(ic, (64, 60), mask)

# başlık
d.text((240, 58), "UMAY Multi TV", font=font("segoeuib", 54, True), fill=(255, 255, 255))
d.text((242, 128), "Canlı TV ve radyo, tek uygulamada",
       font=font("segoeui", 25), fill=(176, 190, 205))

# turuncu ayraç
d.rounded_rectangle([242, 176, 330, 182], radius=3, fill=(255, 122, 24))

# sayı kutuları
chips = [("120", "kanal"), ("31", "radyo"), ("55", "ülke"), ("8", "dil")]
x = 64
y = 214
for big, small in chips:
    w = 150 if len(big) < 3 else 168
    d.rounded_rectangle([x, y, x + w, y + 84], radius=18,
                        fill=(255, 122, 24, 28), outline=(255, 140, 60, 120), width=2)
    d.text((x + 20, y + 12), big, font=font("segoeuib", 34, True), fill=(255, 160, 90))
    d.text((x + 20 + d.textlength(big, font=font("segoeuib", 34, True)) + 8, y + 30),
           small, font=font("segoeui", 22), fill=(226, 234, 244))
    x += w + 16

# alt satır
d.text((64, 330), "Kumanda gibi numaralı kanal  ·  Favoriler  ·  3'lü ekran  ·  Uyku zamanlayıcısı",
       font=font("segoeui", 22), fill=(198, 210, 222))
d.text((64, 372), "Ücretsiz  ·  Hesap gerekmez  ·  Türkiye listesi gömülü",
       font=font("segoeui", 20), fill=(150, 164, 178))

# alt ince çizgi + marka
d.rounded_rectangle([64, 430, 960, 433], radius=2, fill=(38, 48, 60))
d.text((64, 446), "UMAY  ·  Canlı TV & Radyo", font=font("segoeui", 17), fill=(120, 134, 148))

img.save(OUT, "PNG", optimize=True)
print("yazildi:", OUT, img.size)
