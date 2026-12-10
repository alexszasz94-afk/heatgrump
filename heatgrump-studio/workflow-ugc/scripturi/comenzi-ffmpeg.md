# Comenzi ffmpeg și yt-dlp folosite în workflow

## Descărcare reel
```powershell
yt-dlp -o "ref\reel.%(ext)s" "LINK"
```
Reelurile de Facebook cer adesea login. Dacă nu se descarcă, cere același video de pe Instagram sau TikTok, sau descarcă-l manual.

## Informații despre un video
```powershell
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of csv=p=0 video.mp4
```

## Tăieturile (unde se schimbă planul)
```powershell
ffmpeg -hide_banner -i video.mp4 -vf "select='gt(scene,0.22)',metadata=print" -an -f null - 2>&1 | Select-String pts_time
```

## Contact sheet (toate cadrele într-o singură imagine)
```powershell
ffmpeg -y -i video.mp4 -vf "fps=3,scale=240:-1,tile=5x4" -frames:v 1 sheet.jpg
```
`fps=3` înseamnă 3 cadre pe secundă, iar `tile=5x4` pune 20 de cadre într-o imagine.

## Un cadru la o secundă anume
```powershell
ffmpeg -y -ss 3.5 -i video.mp4 -frames:v 1 cadru.jpg
```

## Tăiere poză (ex. doar fața, fără urechi și cercei)
```powershell
ffmpeg -y -i poza.jpg -vf "crop=LATIME:INALTIME:X:Y" -q:v 2 fata.jpg
```

## Scurtare clip (taie o expresie greșită de la final)
```powershell
ffmpeg -y -i clip.mp4 -t 3.1 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k clip_taiat.mp4
```

## Lipire de clipuri (hook + conținut + try-on)
```powershell
ffmpeg -y -i a.mp4 -i b.mp4 -i c.mp4 -filter_complex "[0:v]setsar=1[v0];[1:v]setsar=1[v1];[2:v]setsar=1[v2];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a2];[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart final.mp4
```
Toate clipurile trebuie să aibă aceeași rezoluție și același fps. Dacă nu, adaugă `scale=720:1280,fps=24` înainte de `setsar`.

## Ștergerea unui text sau ecuson fals
```powershell
ffmpeg -y -i video.mp4 -vf "delogo=x=100:y=200:w=80:h=40:enable='between(t,1,2.5)'" -c:a copy curat.mp4
```

## Muzica reelului cu drop-ul pe tăietura spre soluție
start = timpul drop-ului în melodie − timpul tăieturii în video
```powershell
ffmpeg -y -i video.mp4 -ss START -i muzica.mp3 -map 0:v -map 1:a -shortest -af "afade=t=out:st=DURATA_MINUS_0.6:d=0.6" -c:v copy -c:a aac out.mp4
```

## Overlay text (PNG din txt_tiktok.py) pe o porțiune
```powershell
ffmpeg -y -i video.mp4 -i text1.png -i text2.png -filter_complex "[0:v][1:v]overlay=0:0:enable='between(t,0,5)'[t1];[t1][2:v]overlay=0:0:enable='gte(t,5)'" -c:a copy cu_text.mp4
```

## Upload fișier local în Higgsfield (după media_upload)
```powershell
curl.exe -s -o NUL -w "%{http_code}" -X PUT -H "Content-Type: image/jpeg" -H "If-None-Match: *" --data-binary "@poza.jpg" "UPLOAD_URL"
```
Când răspunsul e 200, apelezi `media_confirm`.
