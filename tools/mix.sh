#!/bin/sh
# Usage: mix.sh video_no_audio.mp4 music.wav voice.wav out.mp4
# Ducks the music under the voice, then muxes without re-encoding video.
set -e
ffmpeg -y -loglevel error -i "$2" -i "$3" -filter_complex \
"[1:a]aresample=44100,highpass=f=70,bass=g=2.5:f=220,treble=g=-2:f=7000,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,aecho=0.85:0.6:28|47:0.12|0.08,volume=1.6,asplit=2[vo][vosc];\
[0:a]volume=0.55[mus];[mus][vosc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[duck];\
[duck][vo]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[out]" -map "[out]" -ac 1 mix_tmp.wav
ffmpeg -y -loglevel error -i "$1" -i mix_tmp.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$4"
rm mix_tmp.wav
