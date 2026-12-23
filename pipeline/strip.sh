#!/bin/bash
# strip.sh <out.jpg> <cols> <shot> ...   one row per shot: evenly spaced finished frames
O=$1; C=$2; shift 2; T=$(mktemp -d); i=0
for s in "$@"; do d=renders/S$s; n=$(ls $d | wc -l); python3 - "$d" "$n" "$C" > $T/l$i.txt <<'P'
import sys
d,n,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
import os
for k in range(c): print(f"file '{os.path.abspath(d)}/{min(n-1,round(k*(n-1)/(c-1))):05d}.png'\nduration 0.04")
P
nice ffmpeg -loglevel error -y -f concat -safe 0 -i $T/l$i.txt -vf "scale=216:-1,tile=${C}x1" -frames:v 1 $T/r$i.jpg; i=$((i+1)); done
if [ $i -gt 1 ]; then nice ffmpeg -loglevel error -y $(for k in $(seq 0 $((i-1))); do echo -i $T/r$k.jpg; done) -filter_complex vstack=$i $O; else cp $T/r0.jpg $O; fi
