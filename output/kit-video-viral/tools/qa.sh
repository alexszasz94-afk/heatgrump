#!/bin/bash
# Verificare vizuala a unui video generat. Folosire: bash tools/qa.sh <video.mp4> [secunda_start] [durata]
# Face: foaie la 2 fps pe tot clipul + foaie la 6 fps pe o bucata (implicit 8.9 s, 2.3 s) pe jumatatea de jos (unde e produsul).
V="$1"; S="${2:-8.9}"; D="${3:-2.3}"; O="${V%.mp4}"
ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 "$V"
ffmpeg -v error -y -i "$V" -vf "fps=2,scale=300:-1,tile=9x3" -frames:v 1 "$O-qa.jpg"
ffmpeg -v error -y -ss "$S" -t "$D" -i "$V" -vf "fps=6,crop=1080:1080:0:700,scale=260:260,tile=7x2" -frames:v 1 "$O-qa-zoom.jpg"
echo "Uita-te la: $O-qa.jpg si $O-qa-zoom.jpg"
