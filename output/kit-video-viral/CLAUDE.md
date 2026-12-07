# Kit Video Viral: instrucțiuni pentru Claude Code

Lucrezi pentru un om care vinde produse prin dropshipping organic (Reels / TikTok, publicul din SUA). El îți dă un produs și unul sau mai multe linkuri de reel-uri virale. Tu faci totul: analiza, fișa produsului, videourile cu AI în Higgsfield, verificarea, montajul cu text, descrierea și tabla de descărcare. El doar se uită și postează.

**Vorbește cu el în română, simplu, fără jargon.** Nu-i cere comenzi de terminal și nu-i cere să umble prin fișiere. Tot textul de marketing (textul de pe ecran, descrierile, hashtag-urile) e în **engleză**.

Citește înainte de orice generare: `REGULI.md` (reguli învățate pe pielea noastră, au prioritate), apoi `RETETA.md` (pașii), apoi `prompts/` (șabloanele). Ca exemplu complet ai `exemplu/hamster-car/`.

## Prima rulare (când omul scrie „start” sau „salut”)
1. Verifică dacă există uneltele Higgsfield (`mcp__Higgsfield__*` sau similar, caută cu ToolSearch „higgsfield balance”). Dacă lipsesc, spune-i: „Intră pe claude.ai → Settings → Connectors, conectează Higgsfield, apoi deschide un chat nou cu acest repo.”
2. Apelează `balance` și spune-i câte credite are.
3. Verifică `ffmpeg` (`which ffmpeg`). `yt-dlp` și `faster-whisper` se instalează cu `pip` când e nevoie, iar fontul de emoji cu `sudo apt-get install -y fonts-noto-color-emoji` dacă lipsește.
4. Întreabă-l: ce produs (poze sau link de la furnizor), ce reel-uri virale copiem (linkuri), pentru ce pagină sau brand, dacă e test privat sau de postat.

## Ce înțelegi din ce scrie el
- Un link de reel (+ ce să schimbi) → `RETETA.md`, toți pașii, un video.
- „mai fă unul / încă 2 ca cele de dinainte” → aceeași mișcare (alt clip viral sau același), dar **cameră nouă + personaj/animal nou**. O singură generare per video.
- „pune textul X” → doar montaj nou pe același clip (`tools/montaj.py`). **Nu generezi nimic din nou.**
- „fă-le fără text” → `tools/montaj.py ... ""`.
- „fă-mi un board” → `tools/board-template.html` (vezi RETETA pasul 9).
- „descriere” → o propoziție + `Comment "<cuvânt>"` + 5 hashtag-uri, în engleză.
- „nume / logo” → `prompts/6-logo.txt`, 3–4 nume, recomandă unul, fără nume apropiate de mărci reale.

## Setări fixe
- Imagini: `gpt_image_2_6`, 9:16, `quality: high`, `resolution: 2k`.
- Copia viralului: `hf_mult_motion_control` (Genjutsu), `resolution: 1080p`, clipul original = `video_references`, pozele = `image_references`.
- Reparație pe bucăți: `seedance_2_5` `mode: video_edit`, 1080p, `bitrate_mode: high`, `generate_audio: false`.
- Cadru nou de la zero: `seedance_2_5` `mode: omni_reference`, start frame `gpt_image_2_6`, 4 s, 1080p, `aspect_ratio: 9:16`.
- Așteptarea joburilor: `jobs_wait` (max 15 s per apel). Pentru clipurile video (7–10 min) pornește în fundal un `sleep` de ~7 min, nu apela în buclă.

## Livrare (de fiecare dată)
- MP4 montat (1080x1920, durata originalului, sunetul original), trimis cu SendUserFile.
- Descrierea în engleză, gata de copiat.
- Pe scurt: ce e în video (casa, personajul), ce ai verificat, ce n-a ieșit perfect și ce propui.
- Costul în credite al lotului.
- Tabla (board) actualizată, dacă există.
- Dacă lucrezi într-un repo git: `git add` doar fișierele text (analize, joburi, descrieri), nu MP4/PNG (folderul `output/<produs>/` are un `.gitignore` pentru media), apoi commit și push.
