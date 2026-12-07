#!/bin/bash
# Analiza DEEP a unui reel viral. Folosire: bash tools/analiza.sh <link_instagram_sau_tiktok> <proiect> <nume>
#   ex: bash tools/analiza.sh https://www.instagram.com/reel/XXXX/ hamster-car v1
# Face: descarca clipul, tăieturile exacte, foi de cadre (1 fps + 4 fps), cadre mari pentru produs, transcriere.
set -e
URL="$1"; P="output/$2"; N="$3"
mkdir -p "$P/src" "$P/frames/$N" "$P/ref"
python3 -m pip install -q yt-dlp faster-whisper >/dev/null 2>&1 || true
[ -f "$P/src/$N.mp4" ] || python3 -m yt_dlp -q --sleep-requests 2 --retries 5 -o "$P/src/$N.%(ext)s" "$URL"
python3 -m yt_dlp --skip-download --print "TEXT/CAPTION: %(description)s | LIKES: %(like_count)s" "$URL" 2>/dev/null || true
V="$P/src/$N.mp4"
echo "DURATA/FORMAT:"; ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$V"
echo "TAIETURI (secunde):"; ffmpeg -hide_banner -i "$V" -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | cut -d: -f2 | tr '\n' ' '; echo
ffmpeg -v error -y -i "$V" -vf "fps=1,scale=360:-1,tile=7x2" -frames:v 1 "$P/frames/$N-1fps.jpg"
ffmpeg -v error -y -i "$V" -vf "fps=4,scale=180:-1,tile=13x4" -frames:v 1 "$P/frames/$N-4fps.jpg"
ffmpeg -v error -y -i "$V" -vf fps=4,scale=540:-1 "$P/frames/$N/%03d.jpg"
cat > /tmp/_tr.py <<'PY'
import sys, numpy as np, subprocess
from faster_whisper import WhisperModel
raw = subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
a = np.frombuffer(raw,np.int16).astype(np.float32)/32768
segs, info = WhisperModel("small", compute_type="int8").transcribe(a, vad_filter=True, word_timestamps=True)
n = 0
for s in segs:
    n += 1; print(f"  {s.start:5.2f}-{s.end:5.2f} {s.text}")
if n == 0: print("  (nimeni nu vorbeste — doar muzica)")
PY
echo "TRANSCRIERE:"; python3 /tmp/_tr.py "$V" 2>/dev/null | grep -v Warn
echo "Foi de cadre: $P/frames/$N-1fps.jpg si $P/frames/$N-4fps.jpg (UITA-TE LA ELE)"
