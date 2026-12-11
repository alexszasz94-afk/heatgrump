#!/bin/bash
# $1 = mode: notext | text4k ; builds per video
set -e
B=/home/user/heatgrump/output/buck-brew-cupholder
cut(){ # video inputs filter
 local out=$1; shift; ffmpeg -loglevel error -y "$@" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -an "$out"; }
# video1
cut $B/final4k/v1-notext.mp4 -i $B/video1/v1-raw.mp4 -filter_complex "[0:v]trim=1.0:2.70,setpts=PTS-STARTPTS[a];[0:v]trim=2.90:4.60,setpts=PTS-STARTPTS[b];[0:v]trim=5.20:6.60,setpts=PTS-STARTPTS[c];[0:v]trim=7.70:8.60,setpts=PTS-STARTPTS[d];[0:v]trim=9.20:10.60,setpts=PTS-STARTPTS[e];[0:v]trim=11.40:14.70,setpts=PTS-STARTPTS[f];[a][b][c][d][e][f]concat=n=6:v=1:a=0,setsar=1,fps=24" 
cut $B/final4k/v2-notext.mp4 -i $B/video2/v1-raw.mp4 -i $B/video2/final-v2.mp4 -filter_complex "[0:v]trim=4.10:6.40,setpts=PTS-STARTPTS[a];[0:v]trim=6.60:8.80,setpts=PTS-STARTPTS[b];[0:v]trim=9.00:10.60,setpts=PTS-STARTPTS[c];[1:v]trim=0.0:4.2,setpts=PTS-STARTPTS[d];[a][b][c][d]concat=n=4:v=1:a=0,setsar=1,fps=24"
cut $B/final4k/v3-notext.mp4 -i $B/video3/v1-raw.mp4 -filter_complex "[0:v]trim=0.0:4.0,setpts=PTS-STARTPTS[a];[0:v]trim=5.30:6.60,setpts=PTS-STARTPTS[b];[0:v]trim=7.40:8.10,setpts=PTS-STARTPTS[c];[0:v]trim=8.60:9.80,setpts=PTS-STARTPTS[d];[0:v]trim=9.90:11.40,setpts=PTS-STARTPTS[e];[0:v]trim=12.20:14.60,setpts=PTS-STARTPTS[f];[a][b][c][d][e][f]concat=n=6:v=1:a=0,setsar=1,fps=24"
