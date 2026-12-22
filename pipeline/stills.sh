#!/bin/bash
# Contact sheet of quick stills.  stills.sh <story> "<shot> <t>" "<shot> <t>" ...
cd "$1" || exit 1; shift; rm -rf stills; PY=${BPY_PYTHON:-/home/user/roblox-shorts-media/.venv/bin/python}
printf '%s\n' "$@" | STORY_DIR=$PWD xargs -P 4 -L 1 sh -c "$PY shots.py -- \$0 --still \$1 --res 270 --samples 4 2>&1 | grep -E 'Error|line [0-9]+' "
ls stills | grep png | sort -t_ -k1.2,1n -k2,2n | sed "s|^|file '$PWD/stills/|;s|\$|'|" > stills.lst; mv stills.lst stills/list.txt
n=$(wc -l < stills/list.txt); ffmpeg -loglevel error -y -f concat -safe 0 -i stills/list.txt -vf "scale=216:-1,tile=8x$(((n+7)/8))" -frames:v 1 stills/sheet.jpg; echo "$n stills"
