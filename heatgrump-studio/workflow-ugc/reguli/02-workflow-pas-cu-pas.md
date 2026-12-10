# Workflow pas cu pas

## 0. Alegerea produsului (înainte de video)
Treci produsul prin cele 4 ingrediente din `08-strategie-viral.md`: public larg, public pasionat, produs wow și conținut WTF. Dacă lipsește unul, îl compensezi prin conținut sau alegi alt produs. Pune-ți și întrebarea de bun-simț: chiar ar cumpăra cineva asta?

## 1. Brief
Completează `sabloane/brief-produs-nou.md` cu:
- produsul;
- publicul;
- ideea de video a utilizatorului;
- reelul de referință;
- bugetul de credite.

## 2. Produsul și poza master
- Strângi poze reale. Dacă ai doar un reel, extragi cele mai clare cadre cu ffmpeg.
- Descrii exact ce vezi și ceri confirmare.
- Faci poza master cu GPT Image 2.6, 2K, cu referințele urcate. Costă ~2 cr la calitate high.
- Verifici că e identic cu produsul real: culori, formă, text, logo.
- Poza master devine referința pentru toate video-urile.

## 3. Analiza reelului de referință
Folosești `sabloane/analiza-reel.md`.
- Descarci reelul cu yt-dlp și îl pui în folderul lui.
- Măsori tăieturile cu ffmpeg și faci contact sheet-uri.
- Pentru fiecare plan notezi:
  - timpul;
  - unghiul și încadrarea;
  - mișcarea camerei;
  - acțiunea;
  - ce se vede din produs;
  - de ce pare real;
  - ce îl trădează ca AI.
- Notezi hook-ul (0–2 s), wow factor-ul, textul de pe ecran și sunetul.

## 4. Planul și costul
- Faci planul shot cu shot, după ideea utilizatorului.
- Afli costul exact cu `estimate_video_cost` sau `estimate_image_cost` și aștepți „da”.
- Prețuri orientative pentru Seedance 2.5 la 720p: 4 s = 28 cr, 5 s = 35 cr, 6 s = 42 cr, 8 s = 56 cr, 14 s = 98 cr. GPT Image 2.6 2K high costă ~2 cr.

## 5. Generare
- **Hook:** un singur clip de 5 s cu 2 părți. Detalii în `04-hook.md`.
- **Demo / try-on / atelier:** prompt pe planuri, cu timpi scriși exact. Detalii în `05-try-on-si-planuri.md`.
- Într-un singur clip lung, Seedance comprimă și încetinește acțiunile rapide. Pentru momentele rapide e mai bine să faci clipuri scurte separate.
- Ca să refaci un singur plan păstrând continuitatea, folosești `start_image` = primul cadru din planul vechi.

## 6. Verificare
- Descarci rezultatul, faci contact sheet și extragi cadre în punctele critice.
- Verifici:
  - produsul;
  - mâinile;
  - fața și expresia;
  - logo-ul și textul;
  - tăieturile și ritmul.
- Ce e stricat la capăt se taie gratuit cu ffmpeg.

## 7. Montaj
Vezi `06-montaj.md`: hook, conținut, soluție/try-on, apoi upscale 4K60 și abia după aceea text și muzică.

## 8. Lecții
- Notezi tot ce a fost aprobat sau respins, cu motivul.
- Promptul aprobat merge în `exemple/`.
