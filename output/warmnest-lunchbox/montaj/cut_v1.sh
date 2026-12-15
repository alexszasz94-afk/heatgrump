#!/bin/bash
# cut_v1.sh IN OUT : păstrează 0–4,5 s (hook până la 1 s după ce camera ajunge pe raft) + 7,0 s–final (showcase)
ffmpeg -loglevel error -y -i "$1" -filter_complex "[0:v]trim=0:4.5,setpts=PTS-STARTPTS[a];[0:a]atrim=0:4.5,asetpts=PTS-STARTPTS[aa];[0:v]trim=start=7.0,setpts=PTS-STARTPTS[b];[0:a]atrim=start=7.0,asetpts=PTS-STARTPTS[ba];[a][aa][b][ba]concat=n=2:v=1:a=1[v][au]" -map "[v]" -map "[au]" -c:v libx264 -crf 14 -preset medium -c:a aac -b:a 192k "$2"
