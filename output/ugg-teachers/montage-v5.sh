#!/bin/bash
# final-v5.mp4 = v5 0-10.208 + closeup.mp4 (1.0 s, from 0.8 s) + v5 11.208-15.04; text-top 0-5.65, text.png after; original audio
cd "$(dirname "$0")"
ffmpeg -v error -y -i v5.mp4 -i closeup.mp4 -i text-top.png -i text.png -i ../../inbox/ugg-ref/ref.mp4 -filter_complex "\
[0:v]split=3[s1][s2][s3];\
[s1]trim=0:5.65,setpts=PTS-STARTPTS,fps=30,format=yuv420p[a0];[a0][2]overlay=0:0[a];\
[s2]trim=5.65:10.208,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b1];\
[1:v]trim=0.8:1.8,setpts=PTS-STARTPTS,fps=30,scale=720:1280,format=yuv420p[c];\
[s3]trim=11.208:15.04,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b2];\
[b1][c][b2]concat=n=3:v=1:a=0[b0];[b0][3]overlay=0:0[b];\
[a][b]concat=n=2:v=1:a=0[out]" -map "[out]" -map 4:a -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart final-v5.mp4
