#!/bin/bash
# bash jimi/bolalar/build.sh [papka] → <papka>/kim-yashiringan-1.mp4 (40 s, 1080×1920; ~1 daqiqa)
set -e; D=$(cd "$(dirname "$0")"; pwd); O=${1:-$D/../../mita_out/bolalar}; mkdir -p "$O/a"; rm -rf "$O/f"
node "$D/render.js" "$O/f" & R=$!
[ -f "$O/a/outro.mp3" ] || python3 "$D/tts.py" "$O/a"
python3 "$D/audio.py" "$O/a" "$O/a.wav"; wait $R
ffmpeg -v error -y -framerate 30 -i "$O/f/f%04d.jpg" -i "$O/a.wav" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -t 40 "$O/kim-yashiringan-1.mp4"
rm -rf "$O/f"
