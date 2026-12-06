#!/bin/bash
# $1 = store clip (0-5.65 s), out = final-v4.mp4 ; rest from v4.mp4
cd "$(dirname "$0")"
ffmpeg -v error -y -i "$1" -i v4.mp4 -i text-top.png -i text.png -i ../../inbox/ugg-ref/ref.mp4 -filter_complex "[0:v]trim=0:5.65,setpts=PTS-STARTPTS,fps=30,scale=720:1280,format=yuv420p[a0];[a0][2]overlay=0:0[a];[1:v]trim=5.65:15.04,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b0];[b0][3]overlay=0:0[b];[a][b]concat=n=2:v=1:a=0[out]" -map "[out]" -map 4:a -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart final-v4.mp4
