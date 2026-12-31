#!/bin/sh
# Builds ../humanoid-robot-scary.mp4. Needs tools/setup.sh and the Barlow Semi Condensed Bold font (Google Fonts, OFL). Usage: sh build.sh font.ttf
set -e
cd "$(dirname "$0")"; EP=$PWD; T=$EP/../../tools; W=${WORK:-$(mktemp -d)}
[ -f $W/voice.json ] || python3 $T/narrate.py lines.json $W/voice.wav 75 am_michael 1.05
D=$(python3 -c "import json,math;print(math.ceil(json.load(open('$W/voice.json'))[-1]['end']+2.2))"); Q=$(( (D + 3) / 4 ))
python3 prep.py $W/voice.json "$1"; python3 audio.py $W/voice.json $W/music.wav $D; P=""
for i in 0 1 2 3; do A=$(python3 -c "print($i*$Q)"); B=$(python3 -c "print(min($D,$i*$Q+$Q))"); W3D=1080 node $T/render3d.js $EP video $W/part$i.mp4 $B $A & P="$P $!"; done
for p in $P; do wait $p; done
printf "file 'part%s.mp4'\n" 0 1 2 3 > $W/parts.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i $W/parts.txt -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart $W/video.mp4
ffmpeg -y -loglevel error -i $W/voice.wav -t $D -ar 44100 $W/v.wav; cd $W; sh $T/mix.sh video.mp4 music.wav v.wav out.mp4; cp out.mp4 $EP/../humanoid-robot-scary.mp4; echo built
