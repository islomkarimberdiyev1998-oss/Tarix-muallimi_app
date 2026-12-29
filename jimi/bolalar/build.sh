#!/bin/bash
# bash jimi/bolalar/build.sh <qism> [papka] → <papka>/<nom>.mp4 (40 s, 1080×1920; qismlar: qism.json; ~1 daqiqa)
set -e; D=$(cd "$(dirname "$0")"; pwd); export QISM=${1:-kim1}; O=${2:-$D/../../mita_out/bolalar}; T="$O/$QISM"; mkdir -p "$T"; rm -rf "$T/f"
N=$(python3 -c "import json;print(json.load(open('$D/qism.json'))['$QISM']['nom'])")
node "$D/render.js" "$T/f" & R=$!
[ -f "$T/outro.mp3" ] || python3 "$D/tts.py" "$T"
python3 "$D/audio.py" "$T" "$T/a.wav"; wait $R
ffmpeg -v error -y -framerate 30 -i "$T/f/f%04d.jpg" -i "$T/a.wav" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -t 40 "$O/$N.mp4"
rm -rf "$T/f"
