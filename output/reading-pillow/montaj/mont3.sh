#!/bin/bash
# mont3.sh out.mp4 "text hook" emo_hook "text solution" emo_sol music start hook.mp4 unbox.mp4 show.mp4 mute_show(0/1)
set -e
T=/home/user/heatgrump/workflow-ugc/scripturi/txt_original.py
OUT=$1; T1=$2; E1=$3; T3=$4; E3=$5; MUS=$6; MS=$7; H=$8; U=$9; S=${10}; MUTE=${11:-0}
python3 $T 1080 1920 /tmp/t1_$$.png 0.1063 33 700 "$T1" "$E1" >/dev/null
python3 $T 1080 1920 /tmp/t2_$$.png 0.1063 33 700 "Vs." "" >/dev/null
python3 $T 1080 1920 /tmp/t3_$$.png 0.1063 33 700 "$T3" "$E3" >/dev/null
DH=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$H"); DU=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$U")
A=$DH; B=$(python3 -c "print($DH+$DU)")
SV=1.6; [ "$MUTE" = 1 ] && SV=0
ffmpeg -v error -y -i "$H" -i "$U" -i "$S" -ss $MS -i "$MUS" -i /tmp/t1_$$.png -i /tmp/t2_$$.png -i /tmp/t3_$$.png -filter_complex "\
[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[a];[1:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[b];[2:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[c];\
[0:a]aresample=48000,volume=1.6[aa];[1:a]aresample=48000,volume=1.2[ba];[2:a]aresample=48000,volume=$SV[ca];\
[a][aa][b][ba][c][ca]concat=n=3:v=1:a=1[v][va];\
[v][4:v]overlay=0:0:enable='lt(t,$A)'[v1];[v1][5:v]overlay=0:0:enable='between(t,$A,$B)'[v2];[v2][6:v]overlay=0:0:enable='gt(t,$B)'[vo];\
[3:a]volume=0.55[m];[va][m]amix=inputs=2:duration=first:normalize=0[o]" -map "[vo]" -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac "$OUT"
rm -f /tmp/t[123]_$$.png
