#!/bin/sh
# part.sh START END NAME : draws one stretch of the film (3D, then titles) in the work folder. Whole seconds only.
E=/home/user/kids-shorts/episodes/2027-01-03-where-did-dinosaurs-go; W3D=${W3D:-1440} H3D=${H3D:-810} node /home/user/kids-shorts/tools/render3d.js $E video l_$3.mp4 $2 $1 > l_$3.log 2>&1 && python3 render.py part $1 $2 l_$3.mp4 f_$3.mp4 && echo ok > f_$3.ok
