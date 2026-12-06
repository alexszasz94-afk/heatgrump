#!/bin/bash
# final-v6 (720p) = v5 with: card scene 7.208-8.167 -> card.mp4 (CARD_IN..+0.959), closeup 10.208-11.208 -> closeup.mp4 2.7-3.7, rug 12.833-13.583 -> rug.mp4 (RUG_IN..+0.75)
cd "$(dirname "$0")"; CI=${CARD_IN:-1.0}; RI=${RUG_IN:-0.5}
ffmpeg -v error -y -i v5.mp4 -i closeup.mp4 -i card.mp4 -i rug.mp4 -i text-top.png -i text.png -i ../../inbox/ugg-ref/ref.mp4 -filter_complex "\
[0:v]split=5[s1][s2][s3][s4][s5];\
[s1]trim=0:5.65,setpts=PTS-STARTPTS,fps=30,format=yuv420p[a0];[a0][4]overlay=0:0[a];\
[s2]trim=5.65:7.208,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b1];\
[2:v]trim=$CI:$(echo "$CI+0.959"|bc),setpts=PTS-STARTPTS,fps=30,scale=720:1280,format=yuv420p[k];\
[s3]trim=8.167:10.208,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b2];\
[1:v]trim=2.7:3.7,setpts=PTS-STARTPTS,fps=30,scale=720:1280,format=yuv420p[c];\
[s4]trim=11.208:12.833,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b3];\
[3:v]trim=$RI:$(echo "$RI+0.75"|bc),setpts=PTS-STARTPTS,fps=30,scale=720:1280,format=yuv420p[r];\
[s5]trim=13.583:15.04,setpts=PTS-STARTPTS,fps=30,format=yuv420p[b4];\
[b1][k][b2][c][b3][r][b4]concat=n=7:v=1:a=0[b0];[b0][5]overlay=0:0[b];\
[a][b]concat=n=2:v=1:a=0[out]" -map "[out]" -map 6:a -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart final-v6.mp4
