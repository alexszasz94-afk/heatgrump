# Jucărie pisici „hop” — variația caricatură președinte — NOTE

## 29 dec 2026
- Reel referință: https://www.instagram.com/reel/DgiNT97h3uK/ → `original/reel.mp4` (13 s, 1080×1920), cadre în `original/frames/`.
- **Cum e produsul real (studiat cadru cu cadru):** NU e pluș. E o minge-ou de ~12 cm din 6 segmente de plastic dur, maro, cu striații fine; jumătatea de jos crem. Pe 2 segmente din față e fața veveriței (ochi mari). Fante cu LED galben la mijloc = gura. Sus: coadă și urechi de pluș. Mecanism: mingea se deschide ca o FLOARE (6 petale cad plat pe podea, LED-uri galbene la vârful fiecărei petale), apoi se închide brusc și țopăie / sare în aer, se rostogolește.
- ❌ v1 (pluș pe bază de petale, `product/respinse/`) — greșit, nu respecta mecanismul. Szasz: „trebuie să fie în varianta închisă și cea deschisă, studiază mai bine produsul”.
- ✅ v2 cu referințele din reel (media 20c904fb închis, eeba8f83 deschis pe podea):
  - închis: `product/inchis-A.png` (job 8a5c3185), `product/inchis-B.png` (job 77bd2d15)
  - deschis: `product/deschis-A.png` (job 8b7a9014 — are nas/dinți de veveriță ⚠️), `product/deschis-B.png` (job b731575b — cel mai fidel: 6 petale, butuc central)
- Design: segmente bleumarin (costum), fața caricaturală pe cele 2 segmente din față, guler alb + cravată roșie, steag mic pe o petală, păr de pluș blond-auriu în val pe vârf. Fără text/logo.
- Cost până acum: 6 imagini gpt_image_2_6 4k ≈ 12 cr.

## Video test 1 (29 dec, Szasz: „fă un video de test”) — job da3a994e, Happy Wan 720p, 15 s, ~30 cr
- Referințe: închis B (77bd2d15) + deschis B (b731575b). Prompt: `video1/prompt.txt`. Rezultat: `video1/raw.mp4` (720×1280, cu sunet).
- QA cadre la 2 fps: ✅ unboxing din pungă pe canapea cu pisica tabby; ✅ jucăria se deschide în mână ca floarea (LED-uri la vârfuri); ✅ pisica neagră pe parchet, petalele deschise pe podea, labă pe petală; ✅ țopăie, se rostogolește, pisica o vânează lângă covor; ✅ săritura în aer după jucărie (12-13 s). Jucăria rămâne aceeași (păr blond, costum bleumarin, cravată, steag). Fără text.
- ⚠️ minore: la ~2 s se vede spatele mingii (bleumarin cu fantele LED) — normal; în cadrul cu săritura jucăria e cam sus (~60 cm), puțin exagerat.

## v3 — caricatură mai recognoscibilă (Szasz: „mi-ar plăcea să se vadă mai mult că e Trump”)
- Același mecanism (ref. v2 + cadrele din reel), doar fața: ten bronzat-portocaliu, ochi mijiți, sprâncene încruntate, buze țuguiate, obraji plini, moț blond uriaș. Tot desen animat imprimat pe plastic, fără scris.
- închis: `product/inchis-v3-A.png` (job cbc8feef), `product/inchis-v3-B.png` (job a3f034fd)
- deschis: `product/deschis-v3-A.png` (job dcbe6549), `product/deschis-v3-B.png` (job f7084144)
- Cost: +4 imagini ≈ 8 cr. Total ≈ 50 cr.

## Video 2 + 3 cu fața v3 (Szasz: „îmi place așa, fă 2 videouri”) — ❌ BLOCATE
- Video 2 (job c68cb6c0, `video2/prompt.txt`) și video 3 „tata MAGA în fotoliu” (job dab19223, `video3/prompt.txt`), referințe închis-v3-A + deschis-v3-A.
- Amândouă respinse de filtrul de siguranță Higgsfield („Content was flagged”); creditele s-au returnat (refund 2 × 30).
- Testul cu fața v2 (mai puțin recognoscibilă) a trecut. Concluzie: fața v3, prea apropiată de o persoană reală, e blocată la video. NU încercăm ocolirea filtrului.

## Lot final (29 dec) — fața simplă v2, Happy Wan 720p 15 s
- Szasz: „fă așa cu happy wan” → video 2 (job 636e3e05) ✅ și video 3 (job 4d32a781) ✅ cu închis-B + deschis-B.
- Szasz: „mai încearcă și cu fața nouă” → reîncercare identică v3 (job 3619a434) ❌ din nou respinsă de filtru (refund). Fața v3 rămâne DOAR pentru poze.
- QA: v2 — unboxing, floarea în mână, pe parchet, țopăie, pisica sare după el ✅ (sperietura „Halloween” iese doar ca o săritură scurtă). v3 — tata în fotoliu râde, pisica portocalie îl vânează, săritură în aer ✅; Whisper: „Get him, Tiger!” la 11,0 s ✅ (la 0 s o vorbă neclară a fiicei → sunet coborât la 25% pe primul plan în montaj).
- Brand: **Pounce Prez** (@pounceprez), cuvânt de comentariu **PREZ** (căutare rapidă: n-am găsit marcă existentă cu numele ăsta; de verificat la USPTO înainte de lansare). Logo `brand/logo.png` / `logo-alb.png` (job a4d35ddf), copertă `brand/cover.png` (job 274a3a6f).
- Montaj: `montaj/mont.py` → `montaj/video{1,2,3}_FINAL.mp4` (13,9–14,7 s). Texte: v1 „Every cat mom needs this… 😂”, v2 „POV: your cat finally picked a side 🤣🇺🇸”, v3 „Don't show this to a MAGA dad… 😭🇺🇸”; CTA „Comment “PREZ” if you need it 😂”. Muzică: v1/v2 „This Will Be”, v3 „Choosin' Texas”.
- Caption-uri: `montaj/captions.md`. Sursa: `SURSA.md` (produsul NU e încă găsit la furnizor).
- Board: https://claude.ai/artifact/KYwJzX54xRzbgQtPXtPvyM (sursă `board/index.html`, build `python3 board/build.py`).
- Cost: imagini 12 × 3,25 ≈ 39 cr + video 3 × 30 = 90 cr (cele 3 respinse au fost returnate) → **≈ 129 cr**.

## Montaj v2 (29 dec, Szasz: „fără dead spaces, mai spectaculos”, piesa „Free Bird – Ludo Ozka Remix”)
- `montaj/mont2.py` → `montaj/video{1,2,3}_FINAL.mp4` (8,4 / 7,9 / 9,6 s). Piesa: `muzica/free-bird-ludo-ozka.mp3`, de la 22,01 s (început de beat, după creșterea de energie de la ~21 s), 143,6 BPM; fiecare plan = număr întreg de bătăi → tăieturile cad pe beat.
- Hook = momentul cel mai spectaculos, cu zoom 1,12: v1 jucăria sare în fața pisicii negre; v2 jucăria sare și pisica se sperie; v3 pisica portocalie sare în aer cu tatăl care râde în spate. Apoi povestea scurtă, finalul cu saltul/vânătoarea sub CTA. Whisper v3 final: „Get him, Tiger!” ✅.
- Fața rămâne cea simplă (v2) — Szasz zice „nu se vede deloc că e Trump”; fața recognoscibilă e blocată de filtrul Higgsfield la video. Variante propuse: prim-plan cu poza v3 în montaj / filmare reală cu mostră / mascotă inventată — aștept decizia.

## Montaj v3 (29 dec, Szasz: „muzica să înceapă cu partea de la început înainte de drop și după să fie primul drop”)
- `montaj/mont3.py` (folosit acum; `mont2.py` = varianta cu hook la început). Muzica: piesa de la 3,0 s (intro), lipită cu crossfade 0,2 s la 19,82 s → primul drop (20,76 s în piesă) cade fix pe planul cu săritura: v1 la 4,18 s, v2 la 3,34 s, v3 la 2,93 s. Verificat: bass ~84 înainte → ~270 după drop.
- Ordinea: povestea (punga, fața, floarea / tata se uită) pe intro → DROP pe săritura jucăriei și reacția pisicii (zoom 1,12) → vânătoare → saltul final sub CTA. Durate 8,4 / 7,9 / 10,5 s.

## Lot câini (29 dec, Szasz: „fă cu câini, fă mai bune videourile și să comenteze MAGA mereu”) — Happy Wan 720p 15 s, fața simplă v2
- Video 4 (job 14eea091): golden retriever + tata în fotoliu; Whisper „Sic 'em, buddy!” la 7,7 s ✅. Câinele prinde jucăria din aer și i-o duce tatălui.
- Video 5 (job e9cfaca6): bulldog francez în bucătărie: se sperie la hop, o împinge cu nasul, o fugărește pe gresie, reverență în fața florii.
- Video 6 (job 1ea7dd20): husky care „se ceartă” cu jucăria (urlet lung 4,5–6,4 s), apoi o atacă și o vânează pe covor.
- Prompturi cu regula de logică nouă: în mână jucăria rămâne închisă; se deschide/sare singură doar pe podea; hop doar când se închid petalele. QA: respectată; ⚠️ minor: la câteva hop-uri sare până la botul câinelui (~35–40 cm).
- Montaj `montaj/mont4.py` (toate 6 videourile): intro piesă → primul drop pe săritură; CTA nou peste tot: „Comment “MAGA” if you need it 🇺🇸”. Durate: v4 11,3 s, v5 8,8 s, v6 10,5 s (v1–v3 neschimbate ca tăieturi, doar CTA).
- Caption-uri noi cu „MAGA”: `montaj/captions.md`. Board cu 6 reel-uri (câinii primii).
- Cost lot câini: 3 × 30 = 90 cr. **Total produs ≈ 219 cr.**

## Lot 3 câini + montaj v5 (30 dec, Szasz: „multe tăieturi aiurea și fără logică, mai faine, mai amuzante, mai multă acțiune, să sară mai sus jucăria”)
- Prompturi noi: doar 4 planuri lungi (~3,5 s) cu acțiune continuă; jucăria sare 50–70 cm (până la talie), cade cu gravitație, sare o dată, se rostogolește.
- Video 7 (job bfe70901): beagle + tata care doarme în fotoliu; jucăria sare și îi aterizează în brațe, tata se trezește („Whoa!”), beagle-ul sare pe el. ✅
- Video 8 (job 916ff918): labradorul ciocolatiu se sperie și se ascunde după canapea, chihuahua atacă și sare după jucărie. ✅
- Video 9 (job 887d86e5): goldendoodle care prinde jucăria din aer ca pe un frisbee; mama: „No way!” (Whisper 11,6 s). ✅
- Montaj v5 `montaj/mont5.py` + `montaj/plan5.py` pentru TOATE 9 videourile: planurile rămân în ordinea din clip, tăiem doar începutul/sfârșitul fiecărui plan natural (din detecția de tăieturi), fără reordonare, fără tăieturi pe beat în mijlocul acțiunii. Muzica se aliniază pe video: intro → primul drop fix pe săritura mare. Durate 9,8–13,7 s.
- Cost lot: 3 × 30 = 90 cr. **Total produs ≈ 309 cr.**

## Lot 4 — 2 videouri super amuzante cu câini, board nou (30 dec)
- Video 10 (job eda2f673): bunica tricotează, pugul vânează jucăria, jucăria sare în coșul cu gheme, pugul se aruncă după ea și iese încurcat în lână cu jucăria în gură; bunica: „Oh my LORD!” (Whisper ✅). ✅
- Video 11 (job d93915af): tata face flotări, jucăria îi sare pe spate, corgiul sare și el pe spatele lui, tata cade pe saltea râzând: „Buddy, NO!” (Whisper 12,5 s ✅). ✅
- Montaj v5 (cronologic), drop pe săritura mare: v10 13,1 s, v11 13,4 s. Caption-uri în `montaj/captions.md`.
- Board nou: https://claude.ai/artifact/TRqztXXNdvKpBdUhej2F4B (sursă `board/lot2.html`, build: `NUMS=10,11 TPL=tpl2.html OUT=lot2.html python3 board/build.py`).
- Cost: 2 × 30 = 60 cr. **Total produs ≈ 369 cr.**
