#!/usr/bin/env bash
# UMAY Multi TV — tek komutta kalite kontrolü.
# Kullanım:  cd CANLI-TV-APP && bash tools/check-all.sh [--skip-build] [--allow-shrink]
#   --allow-shrink : bilinçli küçülme (kullanılmayan kütüphane kaldırıldı); gerekçesini
#                    commit/rapor notuna yazmadan kullanma.
set -u
cd "$(dirname "$0")/.." || exit 1
FAIL=0

echo "== 1/4 i18n tablo denetimi =="
PYTHONIOENCODING=utf-8 python _tmp/i18n-denetim.py || FAIL=1

echo "== 2/4 ceviri kapsami =="
PYTHONIOENCODING=utf-8 python tools/i18n-kapsam.py
KAPSAM=$?
echo "   (kapsam cikis kodu: $KAPSAM — 0 = sarmalanmamis metin yok)"

if [ "${1:-}" != "--skip-build" ]; then
  echo "== 3/4 derleme =="
  MSYS_NO_PATHCONV=1 bash build.sh 2>&1 | grep -E "error:|BUILD" | head -10 || FAIL=1
fi

echo "== 4/4 APK dogrulama =="
VER=$(grep -o "versionName '[^']*'" app/build.gradle | head -1 | cut -d"'" -f2)
PREV=$(ls -d releases/v* 2>/dev/null | sort -V | tail -1)
SHRINK=""
for a in "$@"; do [ "$a" = "--allow-shrink" ] && SHRINK="--allow-shrink"; done
if [ -f "$PREV/CanliTV.apk" ]; then
  PYTHONIOENCODING=utf-8 python tools/verify-apk.py CanliTV.apk --prev "$PREV/CanliTV.apk" --expect-version "$VER" $SHRINK || FAIL=1
else
  PYTHONIOENCODING=utf-8 python tools/verify-apk.py CanliTV.apk --expect-version "$VER" || FAIL=1
fi

echo
if [ "$FAIL" = "0" ]; then echo "SONUC: TEMIZ ($VER)"; else echo "SONUC: SORUN VAR ($VER)"; fi
exit "$FAIL"
