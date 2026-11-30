# -*- coding: utf-8 -*-
"""Play (AAB) manifesti: REQUEST_INSTALL_PACKAGES iznini ve FileProvider'ı çıkarır.

Play politikası: Play'den dağıtılan bir uygulama kendi APK'sını kuramaz. Bu yüzden
AAB'de izin bulunmaz; uygulama bu durumda "Güncelleme" düğmesinde Play sayfasını açar.
Doğrudan indirilen APK (build.sh) izni taşımaya devam eder.
"""
import io
import re
import sys

path = sys.argv[1]
s = io.open(path, encoding="utf-8").read()

out = []
skip_provider = False
for line in s.splitlines(True):
    if "REQUEST_INSTALL_PACKAGES" in line:
        continue                      # izin satırı
    if "v10.31: uygulama içi güncelleme (Ayarlar → Güncelleme denetle)" in line:
        continue
    if "<provider" in line:
        skip_provider = True          # FileProvider bloğu başladı
    if skip_provider:
        if "</provider>" in line:
            skip_provider = False
        continue
    out.append(line)

res = "".join(out)
res = re.sub(r"\n\s*<!-- v10\.31: güncelleme APK'sını kurulum ekranına vermek için içerik sağlayıcı\. -->\n", "\n", res)
io.open(path, "w", encoding="utf-8", newline="\n").write(res)

ok = "REQUEST_INSTALL_PACKAGES" not in res and "<provider" not in res
print("play-manifest-filter: izin/provier cikarildi" if ok else "play-manifest-filter: HATA - blok kaldi")
sys.exit(0 if ok else 1)
