# Metoda noastră de videouri UGC (actualizată 10 dec 2026, Szasz)

Se citește ÎNAINTE de orice generare, în orice chat de produs. Completează `workflow-ugc/CLAUDE.md` + `workflow-ugc/reguli/` (le citești pe toate). Dacă ceva se contrazice, câștigă ce scrie aici (e mai nou).

## 1. Produsul
- La fiecare produs nou: **poza MASTER** = doar produsul, pe fundal gri/alb simplu, fără persoană, fără decor (gpt_image_2, 2K, high). La produse din mai multe bucăți (ex. căni care se stivuiesc) fă și o **fișă** cu vederea „exploded”, ca fiecare bucată să aibă doar partea ei.
- Fără mărci sau personaje protejate (Disney, Grinch etc.) în produs: doar „similar”, fără nume și personaje.
- Produsul real trebuie să facă exact ce arată videoul (altfel retururi).
- Folder: `output/<produs>/` cu `product/`, `video1/`, `video2/`…, `NOTE.md` (Ce merge / ce nu merge — citit înainte de fiecare prompt nou).

## 2. Generarea video
- **Seedance 2.5**, `mode: omni_reference`, **720p**, 9:16, `bitrate_mode: high`, `generate_audio: true`.
- **TOT ce dai e DOAR `image_references`** (poza master, fișa). **NICIODATĂ `start_image` / `end_image`.** Acțiunea vine din prompt.
- **Oamenii și camerele le descrii în TEXT**, nu cu avatare generate. Oameni obișnuiți din SUA, case americane reale, steag american natural în cadru.
- **Camerele mereu TOP:** clare, „tack-sharp, crisp, every detail in focus, no blur, no grain”. Nu mai scrii „grain/compression/blurred background”.
- Un clip de 10–15 s cu planuri și timpi exacți (7 cr/s). Momentele-cheie sau planurile respinse se refac SEPARAT (4–5 s) și se lipesc.
- Obiecte numărate (ex. 4 căni puse pe rând): numeri în prompt după fiecare pas („Count in rack: 2”) + „Never a fifth …, only ONE head”.
- Dacă cineva vorbește: blocul SOUND pe 3 straturi (VOICE cu fiecare cuvânt pe secunda lui + „says ONLY these words”, ACTION SOUNDS, BACKGROUND; „ABSOLUTELY NO MUSIC” primul). După generare **verifici cu Whisper** ce spune.
- Claude propune singur idei de videouri și hook-uri (WTF din produs în primele secunde) și le generează direct; spune costul în mesaj și totalul după lot.

## 3. Înainte de orice generare — verificarea conceptului
- Ar filma cineva asta în realitate? Scena are sens (ex. raft de magazin real: 1-2 stive de prezentare + cutii identice + etichete de preț)?
- Expresii discrete (fără gură căscată de desen animat), selfie fără deformare 0.5x, persoana vizibilă în momentul wow.

## 4. Verificarea rezultatului (QA)
- Cadre la 4 fps + prim-planuri mărite pe produs, mâini, fețe, text inventat, obiecte care apar/dispar, număr de obiecte.
- Scrii `analiza_vN.md` lângă video și spui sincer defectele. Textul fals inventat de AI se scoate (crop) sau se spune.

## 5. Montajul
- Text pe ecran: **identic cu reel-ul de referință** (font, mărime, contur gros + umbră, poziție, rânduri, emoji). Script: `workflow-ugc/scripturi/txt_original.py` (TikTok Sans Weight 600, Width 104). ATENȚIE: `txt_tiktok.py` setează greșit grosimea (iese Light). Compari original sus / nou jos înainte de livrare.
- Muzică de Crăciun din `heatgrump-studio/music/xmas/` (mariah-all-i-want drop 53,4 s; buble-beginning drop 35,35 s; wham-last-christmas), drop-ul pe prima tăietură după hook.
- Tai pauzele, păstrezi doar mișcarea și momentul-cheie.

## 6. Livrarea
- MP4 cu `SendUserFile` + caption EN în chat, într-un bloc de cod: întrebare care provoacă comentarii („Would YOUR dad laugh or be mad?”, „Wrong answers only 👇”, „Tag someone…”) + cuvânt-cheie („Comment "STACK" for the link”) + hashtaguri + 2 variante de split test. Salvat și în `caption_videoN.txt`.
- La brand nou: 2–3 nume + logo (gpt_image_2) + bio Instagram/TikTok + descriere pagină Facebook (Intro ≤101 caractere + About).
- Commit + push pe `heatgrump-studio` după fiecare lot.

## 7. Exemplu complet
`output/ugc-trump-reel/` (NOTE.md, product/, video1/, video2/, montaj/).
