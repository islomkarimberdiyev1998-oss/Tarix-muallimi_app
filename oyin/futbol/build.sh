#!/bin/bash
# APK yig‘ish: apt install aapt apksigner zipalign dalvik-exchange android-sdk-platform-23
# Imzo kaliti repoga qo‘shilmaydi: KEYSTORE va KEYPASS o‘zgaruvchilari bilan bering.
set -e
cd "$(dirname "$0")"
: "${KEYSTORE:?KEYSTORE kerak}" "${KEYPASS:?KEYPASS kerak}"
JAR=/usr/lib/android-sdk/platforms/android-23/android.jar
OUT=$(mktemp -d)
javac -nowarn -source 8 -target 8 -bootclasspath "$JAR" -d "$OUT/cls" src/uz/tarixmuallim/futbol/*.java
dalvik-exchange --dex --output="$OUT/classes.dex" "$OUT/cls"
aapt package -f -M AndroidManifest.xml -S res -A assets -I "$JAR" -F "$OUT/a.apk"
(cd "$OUT" && aapt add a.apk classes.dex >/dev/null)
zipalign -f 4 "$OUT/a.apk" "$OUT/b.apk"
mkdir -p ../../mita_out/oyin
apksigner sign --ks "$KEYSTORE" --ks-pass env:KEYPASS --out ../../mita_out/oyin/tarix-futbol.apk "$OUT/b.apk"
rm -rf "$OUT"
