#!/usr/bin/env bash
# app-ads.txt canlı kontrolü (AdMob doğrulaması için).
# Kullanım:  bash tools/check-app-ads.sh [alanadi ...]
# Varsayılan: ngd.com.tr, turuncuzebra.com (www'lu ve www'suz, http + https)
set -u
BEKLENEN="google.com, pub-7629051535337276, DIRECT, f08c47fec0942fa0"
HOSTS=("$@")
if [ ${#HOSTS[@]} -eq 0 ]; then
  HOSTS=(ngd.com.tr turuncuzebra.com)
fi

hata=0
for h in "${HOSTS[@]}"; do
  for host in "$h" "www.$h"; do
    for sema in https http; do
      url="$sema://$host/app-ads.txt"
      govde=$(curl -sL --max-time 15 -w '\n%{http_code}' "$url" 2>/dev/null)
      kod=$(printf '%s' "$govde" | tail -n1)
      satir=$(printf '%s' "$govde" | sed '$d' | tr -d '\r' | grep -m1 'pub-7629051535337276' | sed 's/[[:space:]]*$//')
      if [ "$kod" = "200" ] && [ "$satir" = "$BEKLENEN" ]; then
        echo "OK    $url"
      elif [ "$kod" = "200" ] && [ -n "$satir" ]; then
        echo "FARKLI $url  -> '$satir' (beklenen satır birebir aynı olmalı)"
        hata=1
      else
        echo "YOK   $url  (HTTP $kod)"
        hata=1
      fi
    done
  done
done

echo
if [ "$hata" -eq 0 ]; then
  echo "SONUÇ: app-ads.txt tüm adreslerde doğru."
else
  echo "SONUÇ: eksik/yanlış adres var. Dosya hosting köküne (public_html) yüklenmeli."
fi
exit "$hata"
