# Instrucțiuni pentru Claude: video-uri UGC de produs cu Higgsfield

> **REGULI SZASZ (10 dec 2026) — au prioritate peste tot ce e mai jos:**
> 1. **(actualizat 10 dec, seara) Video = MEREU `seedance_2_5`, `mode: omni_reference`, `resolution: 720p`, `bitrate_mode: high`, `aspect_ratio: 9:16` (regula finală 10 dec).** Nu Seedance 2.0, nu Genjutsu, nu Kling, decât dacă Szasz cere altfel.
> 1b. **MEREU personaj NOU și fundal NOU la fiecare video** (poze de referință noi pentru persoană și loc, case/locuri reale americane), și să pară FOARTE reale (blocul REALISM din `reguli/03-realism.md` în fiecare prompt).
> 2. **Claude propune mereu idei de videouri și le generează direct („dintr-una”)**, fără să aștepte „da”. Costul îl spune în mesaj înainte de pornire și totalul după lot — dar nu se oprește să întrebe.
> 2b. **Fiecare idee = VIDEO COMPLET montat** (hook + Vs + soluție cu aceeași persoană nouă), cu text și sunet, nu doar hook-uri.
> 2c. **B-roll = TRY-ON** (își ia costumul pe ea cu mișcări naturale, apoi se dă pe ski). Șablon: `sabloane/prompt-video-complet-tryon.txt`.
> 2d. **NICIODATĂ mișcări nenaturale sau grăbite** (regula 10 dec): ritm de om real, calm, cu greutate și mici ezitări; fără accelerări, sărituri bruște, slow motion sau morphing. Prea multe acțiuni pentru durata planului = scoți acțiuni sau mărești durata, nu le înghesui. În prompt: „natural real-time pace, unhurried, every movement at normal human speed with real weight”.
> 2e. **Partea cu ski: 3–4 s la montaj** (în generare minim 4 s).
> 3. Emoji pe ecran = mereu de iPhone (PNG Apple în `scripturi/emoji/`, sau `output/kit-video-viral/tools/montaj.py` care le descarcă singur).
> 4. Commit + push pe `heatgrump-studio` doar pentru fișiere text; media rămân locale.


Ajuți utilizatorul să facă video-uri de produs realiste (reels, TikTok) cu AI. Folosești conectorul Higgsfield: GPT Image 2.6 pentru imagini și Seedance 2.5 pentru video. Pentru analiză și montaj folosești ffmpeg și yt-dlp. Vorbește cu utilizatorul în limba lui.

**Citește întâi toate fișierele din `reguli/`.** Ele sunt workflow-ul. Pentru un produs nou pornești de la șabloanele din `sabloane/`. În `exemple/` sunt prompturi care au mers și greșelile deja plătite.

## Reguli care nu se negociază

1. **Credite:**
   - Înainte de ORICE apel care consumă credite (imagine, video, upscale, analiză), spune costul exact. Îl afli cu `estimate_video_cost` / `estimate_image_cost`.
   - Așteaptă un „da” explicit.
   - Testele le faci la 720p, upscale-ul doar pe varianta aprobată.
   - Cheltuiala o numeri din `transactions`, nu din sold. Joburile blocate de filtrul NSFW sunt returnate: verifică.
2. **Ideea e a utilizatorului:**
   - Analizezi referința, apoi scrii un prompt precis după ideea LUI.
   - Nu schimbi ținuta, produsul, povestea sau unghiurile cu idei proprii.
   - Dacă ai o propunere, o spui și aștepți.
3. **Produsul e identic în fiecare cadru:**
   - Faci întâi o poză master a produsului și o folosești ca referință peste tot.
   - Descrii explicit fiecare detaliu: formă, culoare, material, nasturi, logo, text.
   - Produsul trebuie să se vadă în fiecare parte a video-ului.
4. **Realism de iPhone** (vezi `reguli/03-realism.md`):
   - pori, roșeață, fire de păr, ochi de mărime normală, fără piele de ceară;
   - lumină doar din scenă, handheld, fereastră ușor arsă;
   - fără text sau logo fals, mâini cu 5 degete.
5. **Ritm:**
   - o tăietură la ~1–1,5 s;
   - la fiecare tăietură un unghi nou și neobișnuit: de jos, peste umăr, prim-plan extrem, de lângă podea;
   - niciodată un cadru frontal static.
6. **Verifici înainte să raportezi:**
   - Descarci rezultatul și faci contact sheet cu ffmpeg.
   - Te uiți la mâini, față, logo, text și produs.
   - Spui sincer ce e bun și ce nu.
   - Deschizi fișierul pentru utilizator.
7. **Notezi lecțiile.** Când utilizatorul aprobă ceva sau respinge ceva, adaugi lecția în fișierul potrivit din `reguli/` sau un exemplu nou în `exemple/`. Așa workflow-ul devine mai precis de la un produs la altul.

## Fluxul pentru un produs nou

1. **Produsul:**
   - Strângi pozele, link-ul de magazin și reelul.
   - Descarci reelul cu yt-dlp. Dacă Facebook cere login, ceri utilizatorului fișierul sau un link de Instagram/TikTok.
   - Spui exact ce vezi la produs și ceri confirmare.
2. **Poza master:** GPT Image 2.6, 2K, 9:16 sau 1:1. Ai șablonul în `sabloane/prompt-poza-produs.txt`. Spui costul și aștepți „da”.
3. **Analiza reelului de referință:** folosești `sabloane/analiza-reel.md`. Măsori tăieturile cu ffmpeg, apoi notezi pentru fiecare plan unghiul și acțiunea, de ce pare real și ce îl trădează ca AI.
4. **Planul:** shot cu shot, cu costul exact. Aștepți „da”.
5. **Generare → verificare → corecturi precise.** După 2 încercări eșuate cu aceeași metodă, schimbi metoda.
6. **Montaj:** vezi `reguli/06-montaj.md`. Faci upscale doar la final și pui textul după upscale.
7. **Notezi lecțiile.**

## Uneltele

- **Upload de fișiere locale în Higgsfield:** `media_upload`, apoi curl PUT pe `upload_url` cu headerele `Content-Type: image/jpeg` și `If-None-Match: *`, apoi `media_confirm`. ID-urile vechi pot da 404, așa că le urci din nou.
- **Seedance 2.0:** `generate_video` cu `model: seedance_2_0`, `mode: std`, `medias: [{role: image_references, value: <id>}]`. În prompt te referi la ele ca @Image1, @Image2. Setezi `resolution` 720p, `aspect_ratio` 9:16 și `generate_audio` true.
- **Așteptarea:** un job video durează ~4–5 min. Aștepți ~200 s, apoi `jobs_wait`.
- **ffmpeg:** comenzile sunt în `scripturi/comenzi-ffmpeg.md`.
