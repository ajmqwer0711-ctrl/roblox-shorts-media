#!/bin/bash
# Quick stills of a long story, added to what is already there.  stills2.sh <story> <sheet name> "<shot> <t>" ...
cd "$1" || exit 1; sheet=$2; shift 2; mkdir -p stills; export PYTHONHASHSEED=1; PY=${BPY_PYTHON:-/home/user/roblox-shorts-media/.venv/bin/python}
printf '%s\n' "$@" | STORY_DIR=$PWD xargs -P ${JOBS:-4} -L 1 sh -c "$PY shots.py -- \$0 --still \$1 --res ${RES:-270} --samples 4 2>&1 | grep -E 'Error|line [0-9]+' "
for a in "$@"; do set -- $a; f=$(printf 'stills/S%s_%.1f.png' "$1" "$2"); [ -f "$f" ] && echo "file '$PWD/$f'"; done > stills/$sheet.txt
n=$(wc -l < stills/$sheet.txt); ffmpeg -loglevel error -y -f concat -safe 0 -i stills/$sheet.txt -vf "scale=${RES:-270}:-1,tile=${COLS:-6}x$(((n+${COLS:-6}-1)/${COLS:-6}))" -frames:v 1 stills/$sheet.jpg; echo "$n stills -> stills/$sheet.jpg"
