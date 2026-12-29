#!/bin/bash
# mont.sh out.mp4 "text" "emo1,emo2" music.mp3 music_start "file:ss:to" ["file:ss:to" ...]
# text 1 rand sus pe tot videoul (stil reading-pillow), muzica 0.55 constant, sunet clip 1.0
set -e
T=/home/user/heatgrump/workflow-ugc/scripturi/txt_original.py
OUT=$1; TXT=$2; EMO=$3; MUS=$4; MS=$5; shift 5
TMP=$(mktemp -d)
python3 $T 1080 1920 $TMP/t.png 0.1063 33 700 "$TXT" "$EMO" >/dev/null
i=0; L=""
for seg in "$@"; do
  f=${seg%%:*}; r=${seg#*:}; ss=${r%%:*}; to=${r#*:}
  ffmpeg -v error -y -ss $ss -to $to -i "$f" -vf "scale=1080:1920:flags=lanczos,fps=30,setsar=1" -af "aresample=48000,aformat=channel_layouts=stereo" -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac $TMP/s$i.mp4
  echo "file '$TMP/s$i.mp4'" >> $TMP/l.txt; i=$((i+1))
done
ffmpeg -v error -y -f concat -safe 0 -i $TMP/l.txt -c copy $TMP/c.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $TMP/c.mp4)
FO=$(python3 -c "print(max(0,$D-0.6))")
ffmpeg -v error -y -i $TMP/c.mp4 -ss $MS -i "$MUS" -i $TMP/t.png -filter_complex "[0:v][2:v]overlay=0:0[vo];[0:a]volume=1.0[ca];[1:a]volume=0.55,afade=t=out:st=$FO:d=0.6[m];[ca][m]amix=inputs=2:duration=first:normalize=0[o]" -map "[vo]" -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest "$OUT"
rm -rf $TMP; echo "$OUT $D s"
