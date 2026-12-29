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
- Stilul aprobat pe reelurile de câini/IG (PawJoy, 10.12): **TikTok Sans SemiBold 600** cu contur **negru gros, 3 px la 1080**, pe 2 rânduri centrate, cu emoji după text.
  - `TikTokSans.ttf` e un font variabil cu 4 axe: setezi greutatea cu `set_variation_by_axes([36,100,600,0])`. Dacă dai doar `[600]`, iese subțire.
- Textul ars din reelul-sursă sau adăugat de modelele AI se scoate mereu.

## Textele care au mers
- **Problem / VS / Solution:**
  - „The problem 🤮” pe hook;
  - „VS...” pe partea cu atelierul sau unboxing-ul;
  - „The solution 😍” pe produs.
- **Curiozitate / POV**, mai bune decât afirmațiile:
  - „Moms, hide the iPad… this is SO much better 🤫🎄”;
  - „DO NOT show this / to a dog mom 🤣😭”;
  - „Don't show this to a / princess lover 👑✨”;
  - „POV: You're wearing / the princess coat.. 😍❄️”.
- **Textul reelului copiat, adaptat la nișă:** de exemplu „"Its just a normal / Viking hair cuff..." 🙄”.
- **CTA la final** (ultimele ~2–3 s):
  - „Comment "cuff" for the link ✨”;
  - „Yours is waiting on our profile 👆”.
- Respins: „Screen time is OVER” (o afirmație, fără viralitate).
- Textul stă pe 2 rânduri, sus, deasupra capului persoanei în fiecare plan. Verifici că nu acoperă fața sau produsul.

## Audio
- **Fiecare video primește muzică reală, în trend:** melodia din reelul de referință, de Crăciun sau specifică nișei. Userul pune mp3-ul în Downloads; Claude nu descarcă muzică.
- **Întrebi userul ce parte din melodie vrea**, în loc să alegi tu drop-ul.
- Melodia stă la **volum constant** pe tot video-ul, ~0,55. Nu o cobori sub hook. Dacă hook-ul are o replică, ridici vocea (×2,5) peste muzică.
- **Nu amesteca vocea generată de AI peste sunetul reelului.** Iese desincronizat („scoate audioul complet”). Folosești ori sunetul reelului, ori muzica.
- Un video fără reel de referință primește tot muzică. Sunetele generate de clipuri au fost respinse.
- Exemple de muzică care a mers:
  - „Once Upon a December”, cu drop-ul pe tăietura spre soluție;
  - Mariah Carey, „All I Want for Christmas Is You”, de la 0:57;
  - „Can Can” (Offenbach), cu tema pe tăietura de după hook.
- Pentru Viking, muzica tipică e:
  - Fever Ray, „If I Had a Heart”;
  - Danheim;
  - Wardruna.
- Folosești muzica sau sunetul din reelul de referință.
- **Drop-ul melodiei îl pui pe tăietura spre soluție:** start = timpul drop-ului în melodie − timpul tăieturii în video. La final pui un fade out de 0,6 s.
- Dacă sunetul reelului are zgomote nedorite (ex. o pungă care foșnește), pornești sunetul de după ele.
- La clipurile AI cu audio generat: sunete de casă, fără muzică. Normalizezi cu `loudnorm -16` și pui fade de 0,35 s.

## Ritmul montajului
- **Fast-paced, numai acțiune.**
  - Unboxing-ul sau o acțiune durează maxim ~2–2,5 s.
  - Tai pauzele (mâna care stă, cineva care ține nemișcat) cu jump cut-uri. Asta NU se aplică în hook (vezi `04-hook.md`).
- Video-ul final are cam lungimea reelului de referință, de obicei 11–17 s.
- **Upscale la un video editat:** urci montajul (`media_upload` pentru video), apoi `upscale_video` cu media_id-ul lui.
- **Culori greșite pe o porțiune** se repară gratuit cu ffmpeg, doar pe acea porțiune. Exemplu: lumina verde în loc de albastră, reparată cu `huesaturation`.

## Livrare
- Deschizi folderul cu video-ul final selectat. Nu-l deschizi în player. Video-urile nu se pot vedea în chat, așa că acolo trimiți doar o imagine cu cadrele (contact sheet).
- Adaugi un `caption.txt` cu:
  - textul principal scurt și 2–3 variante pentru split test;
  - link-ul magazinului;
  - hashtaguri.

## 28 dec 2026 (Szasz)
- Emoji-urile pe ecran sunt mereu de iPhone (Apple): `scripturi/emoji_apple/`.
- La un video copiat după reel-ul de referință, textul e IDENTIC cu al lor (cuvinte, poziție, mărime), doar cu alte emoji-uri. Script: `scripturi/txt_ref.py` (emoji inline cu `:hex:`).
