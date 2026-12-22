#!/bin/bash
# Render a story that has a plan.json, 2 shots in parallel, resumable.  render_plan.sh <story> [width, default 720] [samples, default 2]
# Measured on 4 cores at 720 wide: 2 samples 41 dB, 4 samples 43 dB against a clean picture (no visible difference), half the time.
PY=${BPY_PYTHON:-/home/user/roblox-shorts-media/.venv/bin/python}; export PYTHONHASHSEED=1
cd "$1" || exit 1; W=${2:-720}; N=${3:-2}
python3 -c "import json;d=json.load(open('plan.json'))['dur'];[print(i) for i in sorted(range(len(d)),key=lambda i:-d[i])]" |
STORY_DIR=$PWD xargs -P 2 -I{} sh -c "nice -n 10 $PY shots.py -- {} --res $W --samples $N 2>&1 | grep -E 'Error|Traceback|line [0-9]+'"
echo "RENDER_DONE $(find renders -name '*.png' | wc -l) frames"
