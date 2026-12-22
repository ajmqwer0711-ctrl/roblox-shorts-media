#!/bin/bash
# Render several stories at once, 2 shots in parallel (resumable).  render_many.sh <story> [<story> ...]
PY=${BPY_PYTHON:-/home/user/roblox-shorts-media/.venv/bin/python}
set -o pipefail
for s in "$@"; do d=$(cd "$s" && pwd); n=$(python3 -c "import re;print(len(eval(re.search(r'^DUR = (\[.*?\])',open('$d/shots.py').read(),re.M).group(1))))"); for ((i=0;i<n;i++)); do echo "$d $i"; done; done |
xargs -P 2 -L 1 sh -c "STORY_DIR=\$0 nice -n 10 $PY \$0/shots.py -- \$1 --res 540 --samples 4 2>&1 | grep -E 'Error|Traceback|line [0-9]+'"
echo RENDER_DONE
