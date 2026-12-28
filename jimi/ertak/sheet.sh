#!/bin/bash
# bash sheet.sh <W> <chiqish.jpg> t1 t2 ... – 12 ta kadr jamlanmasi (3x4), parallel
W=$1;O=$2;shift 2;D=$(dirname "$0");rm -f $W/t/*;A=("$@")
for j in 0 1 2 3;do python3 $D/anim.py $W $W/t $(IFS=,;echo "${A[*]:j*3:3}") & done;wait
python3 - $W/t $O "$@" <<'P'
import cv2,sys,numpy as np
T=[cv2.resize(cv2.imread(f'{sys.argv[1]}/{x}.jpg'),(640,360),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[i:i+3]) for i in range(0,12,3)]))
P
