#!/bin/sh
# Build one episode folder into videos/<folder>.mp4
# Usage: tools/build.sh episodes/2026-12-20-octopus
# The folder needs: render.py (SCENES ends at DURATION), lines.json, sfx.json, meta.json ({"duration": 35, "seed": 3, "voice": "af_heart"})
set -e
EP=$(cd "$1" && pwd); ROOT=$(cd "$(dirname "$0")/.." && pwd); NAME=$(basename "$EP")
DUR=$(python3 -c "import json;print(json.load(open('$EP/meta.json'))['duration'])")
SEED=$(python3 -c "import json;print(json.load(open('$EP/meta.json')).get('seed',3))")
VOICE=$(python3 -c "import json;print(json.load(open('$EP/meta.json')).get('voice','af_heart'))")
WORK=$(mktemp -d); cd "$WORK"
SPEED=$(python3 -c "import json;print(json.load(open('$EP/meta.json')).get('speed',0.95))")
python3 "$ROOT/tools/narrate.py" "$EP/lines.json" voice.wav "$DUR" "$VOICE" "$SPEED"
cp "$EP/render.py" . && sed -i "s#'../../tools'#'$ROOT/tools'#" render.py
if [ -f "$EP/scene3d.js" ]; then  # 3D episodes: drawn in 4 parts at the same time (update(t) depends only on t), then joined
  Q=$(python3 -c "print(int($DUR // 4))"); PIDS=""
  for I in 0 1 2 3; do A=$((I * Q)); B=$((A + Q)); [ $I = 3 ] && B=$DUR; node "$ROOT/tools/render3d.js" "$EP" video "part$I.mp4" "$B" "$A" & PIDS="$PIDS $!"; done
  for P in $PIDS; do wait "$P"; done
  printf "file 'part%s.mp4'\n" 0 1 2 3 > parts.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i parts.txt -c copy layer3d.mp4
fi
python3 render.py
python3 "$ROOT/tools/music.py" "$DUR" "$EP/sfx.json" music.wav "$SEED"
sh "$ROOT/tools/mix.sh" video.mp4 music.wav voice.wav "$ROOT/videos/$NAME.mp4"
echo "built videos/$NAME.mp4"
