#!/bin/bash
# mont.sh out.mp4 text emojis music start hook.mp4 [showcase.mp4] [mute_showcase 0/1]
set -e
T=/home/user/heatgrump/workflow-ugc/scripturi/txt_original.py
OUT=$1; TXT=$2; EMO=$3; MUS=$4; MS=$5; H=$6; S=$7; MUTE=${8:-0}
python3 $T 1080 1920 /tmp/txt_$$.png 0.1063 33 700 "$TXT" "$EMO" >/dev/null
if [ -n "$S" ]; then
 SV=1; [ "$MUTE" = 1 ] && SV=0
 ffmpeg -v error -y -i "$H" -i "$S" -ss $MS -i "$MUS" -i /tmp/txt_$$.png -filter_complex "[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[a];[1:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[b];[0:a]aresample=48000,volume=1.6[aa];[1:a]aresample=48000,volume=$SV[ba];[a][aa][b][ba]concat=n=2:v=1:a=1[v][va];[v][3:v]overlay=0:0[vo];[2:a]volume=0.55[m];[va][m]amix=inputs=2:duration=first:normalize=0[o]" -map "[vo]" -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac "$OUT"
fi
rm -f /tmp/txt_$$.png
