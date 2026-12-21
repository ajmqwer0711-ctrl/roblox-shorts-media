#!/bin/bash
# Render every shot of a story.  Usage: pipeline/render.sh <story_dir> [res] [samples]
set -e
STORY=$(cd "$1" && pwd); RES=${2:-540}; SAMPLES=${3:-6}
PY=${BPY_PYTHON:-python3}
N=$(python3 -c "import json;print(len(json.load(open('$STORY/config.json'))['dur']))")
for ((s=0; s<N; s++)); do
  STORY_DIR=$STORY $PY "$STORY/shots.py" -- $s --res $RES --samples $SAMPLES 2>&1 | grep -E "^S[0-9]+ frame|Error|Traceback" | awk 'NR%24==0 || /Error|Traceback/'
done
echo RENDER_DONE
