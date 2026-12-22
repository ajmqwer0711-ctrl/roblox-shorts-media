#!/bin/bash
# Movement sheet: motion.sh <story> <sheet name> <frames per shot> <shot> ...   (JOBS = how many at the same time, default 3)
cd "$(dirname "$0")" || exit 1; D=$1; O=$2; N=$3; shift 3; export PYTHONHASHSEED=1; PY=${BPY_PYTHON:-/home/user/roblox-shorts-media/.venv/bin/python}
printf '%s\n' "$@" | xargs -P ${JOBS:-3} -I{} sh -c "nice -n 5 $PY motion.py $D {} $N 2>&1 | grep -E 'Error|line [0-9]+'"
for s in "$@"; do for k in $(seq -f %02g 0 $((N-1))); do echo "file '$(realpath $D)/stills/M${s}_$k.png'"; done; done > $D/stills/$O.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i $D/stills/$O.txt -vf "scale=200:-1,tile=${N}x$#" -frames:v 1 $D/stills/$O.jpg; echo "$# shots -> $D/stills/$O.jpg"
