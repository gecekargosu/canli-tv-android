import base64, io, os, re
from PIL import Image

DOCS = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(DOCS, "play-magaza-simulasyon.html")

def data_uri(path, max_w, quality=72):
    im = Image.open(path).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

src = open(HTML, encoding="utf-8").read()
mapping = {
    "sim-ikon.png": ("sim-ikon.png", 116),
    "sim-onecikan.png": ("sim-onecikan.png", 620),
    "sim-1.png": ("sim-1.png", 320),
    "sim-2.png": ("sim-2.png", 320),
    "sim-3.png": ("sim-3.png", 320),
    "sim-video.png": ("sim-video.png", 240),
}
for name, (file, w) in mapping.items():
    uri = data_uri(os.path.join(DOCS, file), w)
    src = src.replace('src="%s"' % name, 'src="%s"' % uri)

open(HTML, "w", encoding="utf-8").write(src)
print("gömülü görsel:", len(mapping), "| sayfa boyutu:", round(len(src) / 1024), "KB")
