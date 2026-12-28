#!/bin/bash
# bash render.sh <W> – 4 jarayonda to'liq video (ovozsiz) → <W>/v.mp4  (~7 daqiqa)
W=$1;D=$(cd "$(dirname "$0")";pwd);T=$(python3 -c "import json;print(json.load(open('$W/v/vaqt.json'))['total'])")
python3 - $T <<'P' > $W/ch.txt
import sys;t=float(sys.argv[1]);n=16;[print(i,round(t*i/n*25)/25,round(t*(i+1)/n*25)/25) for i in range(n)]
P
rm -f $W/part*.mp4
xargs -P4 -L1 sh -c 'python3 '$D'/anim.py '$W' '$W'/part$(printf %02d $0).mp4 $1 $2' < $W/ch.txt || exit 1
for f in $W/part*.mp4;do echo "file '$f'";done > $W/l.txt;ffmpeg -v error -y -f concat -safe 0 -i $W/l.txt -c copy $W/v.mp4 && echo TAYYOR
