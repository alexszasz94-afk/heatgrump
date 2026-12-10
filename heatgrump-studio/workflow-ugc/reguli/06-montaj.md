# Montaj, text și audio

## Structura
- **Hook → reveal/conținut → demo/soluție**, 10–17 s în total, fără timp mort.
- Exemplu care a mers: hook 5 s („The problem 🤮”) → atelier 3 s („VS...”) → try-on 9 s („The solution 😍”).
- Pornești direct din momentul de vârf. Tai mersul și pauzele.

## Ordinea de lucru
1. Lipești clipurile fără text. Toate trebuie să aibă aceeași rezoluție (ex. 720x1280), 24 fps, `setsar=1` și audio 48 kHz stereo.
2. Faci upscale doar pe montajul aprobat: ByteDance 4K, 60 fps, preset aigc, cam 1,5 cr/s (17 s ≈ 25,6 cr).
3. Pui textul și muzica PESTE varianta 4K, ca textul să rămână clar.

## Textul pe ecran
- Font în stil TikTok: **Montserrat 600** sau **TikTok Sans SemiBold 600**.
- Alb, cu contur subțire închis la culoare, centrat, la ~15–20% din înălțime.
- Emoji de iPhone (PNG), puse după text.
- Scriptul e `scripturi/txt_tiktok.py`, comanda e în `scripturi/comenzi-ffmpeg.md`.
- Dacă vrei să copiezi exact stilul unui reel, identifici fontul reelului și folosești același.
- Textul ars din reelul-sursă sau adăugat de modelele AI se scoate mereu.

## Audio
- Folosești muzica sau sunetul din reelul de referință.
- **Drop-ul melodiei îl pui pe tăietura spre soluție:** start = timpul drop-ului în melodie − timpul tăieturii în video. La final pui un fade out de 0,6 s.
- Dacă sunetul reelului are zgomote nedorite (ex. o pungă care foșnește), pornești sunetul de după ele.
- La clipurile AI cu audio generat: sunete de casă, fără muzică. Normalizezi cu `loudnorm -16` și pui fade de 0,35 s.

## Livrare
- Deschizi folderul cu video-ul final selectat.
- Adaugi un `caption.txt` cu:
  - textul principal scurt și 2–3 variante pentru split test;
  - link-ul magazinului;
  - hashtaguri.
