# Rețeta: de la link viral la video gata de postat

Folder per produs: `output/<produs>/` cu `src/` (originale), `frames/`, `ref/`, `fisa/`, `set/` (personaje + camere), `gen/` (rezultate), `ANALIZA.md`, `JOBS.md`, `caption.txt`. Pune în el un `.gitignore` cu `*.mp4 *.png *.jpg *.wav *.m4a src/ frames/`.

## 1. Analiza (gratis)
`bash tools/analiza.sh <link> <produs> v1` → durata, tăieturile, foile de cadre, transcrierea, textul și like-urile.
**Te uiți la foi** și scrii în `ANALIZA.md` secundă cu secundă: ce se vede, unde e produsul, cine/ce apare, unde e filmat, textul de pe ecran.
Dacă Instagram dă 429 (prea multe cereri), aștepți 10 s și încerci din nou. Dacă tot nu merge, omul descarcă clipul și ți-l dă.

## 2. Fișa produsului (~30 credite, o dată per produs)
- Scoate 6–8 cadre clare cu produsul, din toate unghiurile, și **taie textul de sus**: `ffmpeg -ss <s> -i src/v1.mp4 -frames:v 1 -vf "crop=1080:1580:0:340" ref/pX.jpg`.
- Urcă-le: `media_upload` (fișierele), apoi PUT cu curl (headerele `Content-Type` și `If-None-Match: *`), apoi `media_confirm`. Notează ID-urile în `JOBS.md`.
- `prompts/1-fisa-produs.txt` cu cadrele ca `image_references`, `count: 2`. Alegi varianta care seamănă cel mai bine. Îi arăți omului fișa și dacă vrea altă culoare sau stil o refaci acum, înainte de video.

## 3. Set nou per video (~30 credite)
Pentru fiecare video: un personaj/animal nou (`prompts/2-...`) și o casă nouă (`prompts/3-...`), într-un singur `generate_image_batch`. Te uiți la ele înainte să mergi mai departe.

## 4. Copia viralului cu Genjutsu (~156 credite / 13 s la 1080p)
- Urcă clipul original întreg (`media_upload` → PUT → `media_confirm` cu `type: video`).
- `prompts/4-genjutsu-copie.txt`: `video_references` = originalul; `image_references` = fișa produsului + personajul + casa.
- Mai multe videouri deodată: `generate_video_batch`. Durează 7–10 minute (sleep în fundal, apoi `jobs_wait`).

## 5. QA (gratis, OBLIGATORIU)
`bash tools/qa.sh gen/v1-gj.mp4` și te uiți la cele două foi. Lista e în REGULI #8. Dacă ceva e greșit:
- greșeala e mică (semne mici pe produs) → o spui și livrezi;
- greșeala e vizibilă (personajul se schimbă, produsul e altul) → îi propui omului reparația pe bucată (`prompts/5-...`, ~90 credite) și aștepți răspunsul lui.

## 6. Montaj (gratis)
Descarcă rezultatul în `gen/vN-gj.mp4`, apoi:
- cu text: `python3 tools/montaj.py gen/v1-gj.mp4 src/v1.mp4 gen/produs-v1-TEXT.mp4 "Line one\nLine two 🥺🐹"`
- fără text: `python3 tools/montaj.py gen/v1-gj.mp4 src/v1.mp4 gen/produs-v1-NOTEXT.mp4 ""`
Verifici un cadru cu textul (`ffmpeg -ss 9 -i ... -frames:v 1 x.jpg`): să se vadă bine și să nu acopere produsul.

## 7. Descriere
O propoziție amuzantă, `Comment "<cuvânt>" ...` și 5 hashtag-uri, în engleză. O scrii în `caption.txt`.

## 8. Livrare
Trimite MP4-ul (SendUserFile), descrierea, ce e în video, ce n-a ieșit perfect și costul. Notezi ID-urile joburilor în `JOBS.md`.

## 9. Board (tabla de descărcare)
- Prima dată: încarcă skill-ul `artifact-capabilities`, copiază `tools/board-template.html` în `output/<produs>/board.html`, publică-l cu Artifact, `capabilities: {"db": {}, "assets": {}, "downloads": true}`, `icon: "video"`.
- Urcă MP4-urile: Artifact `asset: true`, `url` = linkul tablei, `file_paths` = MP4-urile. Primești câte un `/_blob/...` pentru fiecare.
- Adaugă un rând în `VIDEOS` pentru fiecare video (src = `/_blob/...`) și republică cu `edits`.
- Bifele „Postat” se salvează singure (colecția `posted`).

## Costuri orientative (Higgsfield)
| Ce | Credite |
|---|---|
| Imagine gpt_image_2_6 2k high | ~15 |
| Fișa produsului (2 variante) | ~30 |
| Set per video (personaj + cameră) | ~30 |
| Genjutsu 13 s 1080p | ~156 (720p ~91) |
| Seedance video_edit 4,5 s 1080p | ~90 |
| Seedance cadru nou 4 s 1080p | ~64 |
| Montaj, text, board | 0 |
**Un video nou ≈ 190 de credite.** O variantă cu alt text = 0.
