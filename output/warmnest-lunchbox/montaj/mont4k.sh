#!/bin/bash
# mont.sh IN OUT CUT "TEXT_A" "EMO_A" "TEXT_B" "EMO_B" VIDVOL
# text A de la 0 la CUT, text B de la CUT la final; Mariah drop 53,4 s pe CUT
set -e
IN=$1; OUT=$2; CUT=$3; TA=$4; EA=$5; TB=$6; EB=$7; VV=${8:-0.3}; MV=${9:-0.55}
W=${W:-1080}; H=${H:-1920}; R=/home/user/heatgrump; T=$(mktemp -d)
python3 $R/workflow-ugc/scripturi/txt_original.py $W $H $T/a.png 0.247 57 700 "$TA" "$EA" >/dev/null
python3 $R/workflow-ugc/scripturi/txt_original.py $W $H $T/b.png 0.247 57 700 "$TB" "$EB" >/dev/null
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
SS=$(python3 -c "print(53.4-$CUT)")
ffmpeg -loglevel error -y -i "$IN" -loop 1 -i $T/a.png -loop 1 -i $T/b.png -ss $SS -i $R/heatgrump-studio/music/xmas/mariah-all-i-want.mp3 \
 -filter_complex "[0:v]scale=$W:$H:flags=lanczos,setsar=1[v];[v][1:v]overlay=enable='lt(t,$CUT)':shortest=1[v1];[v1][2:v]overlay=enable='gte(t,$CUT)':shortest=1[vo];[0:a]volume=$VV[va];[3:a]volume=$MV,afade=t=out:st=$(python3 -c "print($DUR-0.8)"):d=0.8[m];[va][m]amix=inputs=2:duration=first:normalize=0[ao]" \
 -map "[vo]" -map "[ao]" -t $DUR -c:v libx264 -crf 20 -preset fast -r 60 -pix_fmt yuv420p -c:a aac -b:a 192k "$OUT"
rm -rf $T; echo done $OUT
