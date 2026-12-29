# Metoda noastră de videouri UGC (actualizată 10 dec 2026, Szasz)

Se citește ÎNAINTE de orice generare, în orice chat de produs. Completează `workflow-ugc/CLAUDE.md` + `workflow-ugc/reguli/` (le citești pe toate). Dacă ceva se contrazice, câștigă ce scrie aici (e mai nou).

## 1. Produsul
- La fiecare produs nou: **poza MASTER** = doar produsul, pe fundal gri/alb simplu, fără persoană, fără decor (gpt_image_2, 2K, high). La produse din mai multe bucăți (ex. căni care se stivuiesc) fă și o **fișă** cu vederea „exploded”, ca fiecare bucată să aibă doar partea ei.
- Fără mărci sau personaje protejate (Disney, Grinch etc.) în produs: doar „similar”, fără nume și personaje.
- Produsul real trebuie să facă exact ce arată videoul (altfel retururi).
- Folder: `output/<produs>/` cu `product/`, `video1/`, `video2/`…, `NOTE.md` (Ce merge / ce nu merge — citit înainte de fiecare prompt nou).

## 2. Generarea video
- **MODEL VIDEO (12 dec 2026, Szasz — ultima decizie): Wan 3.0 Prime la 480p, cât mai ieftin.** `model: "wan3_0_prime"`, **`resolution: "480p"`**, `aspect_ratio: "9:16"`, `generate_audio: true`, **`enable_thinking: true`** (respectă mai bine promptul, același preț), durată 2–30 s. Cost ≈ **1,25 cr/s** (10 s = 12,5 cr; la 720p ar fi 27,5 cr — nu se folosește). Fără upscale, fără 720p/1080p dacă Szasz nu cere explicit.
- Happy Wan și Seedance 2.5 NU se mai folosesc pentru videouri noi.
- Referințe: **DOAR `image_references`** (poza master, fișa; max 10) și, unde rețeta produsului o cere, `video_references` (max 5). **NICIODATĂ `start_image` / `end_image`** (la Wan 3.0 nici nu se pot combina cu referințele). Acțiunea vine din prompt.
- Ieftin înseamnă și: un singur clip pe concept, fără variante în plus; refaci doar planul greșit (4–5 s), nu tot videoul; promptul verificat bine ÎNAINTE (§2b), ca să nu plătești de două ori.

## 2b. Cum scriem prompturile (12 dec — „fii atent la fiecare detaliu”)
Promptul e jumătate din calitate. Înainte să trimiți, scrie-l complet în `videoN/prompt.txt` și verifică-l punct cu punct:
1. **Produsul exact:** formă, culori, material, mărime față de mână/corp, ce face (lumini, afișaj, temperatură), cum se ține/folosește corect. „Exactly the product from the reference image, same shape, colors, logo placement; never change it.”
2. **Oamenii:** vârstă, etnie, păr, haine (culoare + tip), expresie discretă, ce face fiecare mână. Oameni obișnuiți din SUA, nu modele.
3. **Locul:** cameră/mașină/curte americană concretă, obiecte din jur, lumină (oră din zi, sursă), steag american natural.
4. **Camera:** cine filmează (selfie, prieten, trepied, cameră de supraveghere), unghi, distanță, mișcare. Fără zoom dacă nu e cerut.
5. **Planurile pe secunde:** „0–2 s: …, 2–5 s: …” cu o singură acțiune clară pe plan; cauză → efect (apasă butonul → se aprinde afișajul).
6. **Fizica și numărul de obiecte:** ce intră unde, ce rămâne pe loc, câte obiecte sunt („Count: 2”), nimic nu apare/dispare.
7. **Sunetul:** blocul SOUND pe 3 straturi (voce cu cuvintele exacte pe secunde / sunete de acțiune / fundal), „ABSOLUTELY NO MUSIC”.
8. **Interdicții la final:** no on-screen text, no captions, no watermark, no other brand logos, no extra fingers, no morphing, no blur/grain, tack-sharp.
9. **Verificare de realism:** ar filma cineva asta în realitate? Dacă un detaliu e neclar, îl precizezi, nu-l lași la voia modelului.
După generare, compari rezultatul cu fiecare punct de mai sus și notezi în `NOTE.md` ce detaliu din prompt a lipsit sau a fost interpretat greșit.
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

## 8. Personajele lui Szasz (12 dec)
50 de personaje (creatorii lui Szasz) sunt urcate în Higgsfield; lista `personaj_NN → media_id` e în `output/afnska/creatori/ids.json` (pozele nu sunt pe GitHub). Când Szasz cere „personajele” sau „cele 50 de personaje”, le folosești de aici ca `image_references` (un personaj pe video, rotit între videouri), lângă poza master a produsului.

## 9. Personajele arată ca oameni obișnuiți (14 dec, Szasz)
- „Mereu faci cu personaje care se vede că fac sală.” NU mai facem oameni atletici, mușchiuloși, cu corp de model sau de influencer fitness.
- În prompt scrii explicit: „average everyday American, normal untrained body (soft build, a bit of belly is fine), no visible muscle definition, not a model, not a fitness influencer”; vârste variate (25–65), kilograme variate, haine largi de casă.
- La QA: dacă personajul arată „de sală” (umeri lați, brațe definite, abdomen plat la vedere), se respinge.

## 10. Analiza de realism la ORICE (16 dec, Szasz)
„Trebuie mereu să analizezi realismul la orice.” La fiecare poză și video, ÎNAINTE de prompt și DUPĂ generare, verifici și scrii în NOTE.md:
- **Fizica luminii:** de unde vine lumina, ce culoare are, cât de puternică e realist (ex. raza unui proiector: abia vizibilă, colorată ca imaginea, nu un con alb de lanternă).
- **Geometria:** obiectul e orientat spre ce afectează (lentila spre peretele pe care proiectează, mâna pe butonul pe care îl apasă), umbre și reflexii la locul lor.
- **Locul:** arată locuit și real (obiecte normale, imperfecțiuni), nu un render de catalog.
- **Ar ieși așa pe un telefon real?** Dacă nu, rescrii promptul înainte să plătești.

## 9. Lecții de scalare (29 dec) — citește `reguli/11-lectii-scalare-100k.md`
Pe scurt: fiecare video = hook VIZUAL șocant în 1–3 s + progresie fără timp mort până la reveal + showcase care vinde senzația + realism. Măsurăm $ per milion de vizualizări pe fiecare produs/cont/concept; după 48–72 h scalăm doar câștigătorii (10 videouri/zi pe contul principal, apoi conturi noi în ordinea: variante → concepte noi → nișe mari → țări). Citim retenția ca să știm ce reparăm (hook / mijloc).
