# Scaun jos pe roți (brand: glidey) — NOTE (ce merge / ce nu merge)

## Status 28 dec 2026
- Reel referință: `original/reel.mp4` + `original/ANALIZA.md` (prima încercare yt-dlp: 429; a mers la a 3-a).
- Sursa + preț: `SURSA.md` (AliExpress ~$9,79, livrare neverificată; vânzare propusă $49,95, livrare gratuită).
- Brand: **glidey**, pagini @glidey.home / „Glidey Home”, logo în `brand/`, texte în `brand/BRAND.md`. Cuvânt de comentariu: GLIDE.
- Master v1 (job b2785f2a) + fișă (job 0da25268): scaun rotund cu spătar JOS, bază în X, 4 roți gri.
- ⚠️ Produsul REAL din reel e altul: scaun-coajă cu spătar ÎNALT, 4 picioare curbate în arc, roți negre cu dungă albă. Master v2 de generat (`product/master-v2-prompt.txt`) — Szasz alege ce model comandă, iar videourile se fac cu masterul modelului comandat.
- ⛔ Higgsfield: „daily generation limit for your grace period” după 2 videouri + 3 imagini (credite: 7.076, plan Ultra în perioadă de grație = probabil plată restantă). Videourile 1, 4, 5 și master v2 NU s-au putut porni; prompturile sunt gata în `videoN/prompt.txt`.

## Video 2 — magazin big-box „wait… what?!” (happy_wan 720p 15 s, job 33d6927a) ✅
- ✅ Magazin american curat, coșuri roșii, FĂRĂ nume/logo; cutiile au doar poza scaunului + cercul verde, fără text lizibil.
- ✅ Scaunul identic cu master-ul; acasă: șterge plinta, steag pliat în cutie pe raft.
- ❌ minor: coșul se schimbă din roșu în coș de sârmă gri la 6–8 s; pe cutie scaunul apare fără spătar.
- FINAL: `montaj/video2_FINAL.mp4` — „Found this in the cleaning aisle... 👀” → „Now I clean sitting down 😮‍💨🧼” → „Comment "GLIDE" if you want one! 🤍”. Muzică: anotr-talk-to-you de la 40 s.

## Video 3 — mama + copil sub masă (happy_wan 720p 15 s, job df9cb12b) ✅
- ✅ Hook bun: se lovește la cap de masă, copilul aruncă cereale și râde. Scaunul identic cu master-ul în toate planurile, 4 roți.
- ❌ minor: reacția de la 1–3 s e prea „plâns” (exagerată) — rămâne, e amuzantă.
- FINAL: `montaj/video3_FINAL.mp4` — „Cleaning under the table with a toddler 😩” → „Mom hack I wish I knew sooner 🧼” → CTA.

## Lot 2 (după trecerea pe Plus, 28 dec) — toate happy_wan 720p 15 s, ~30 cr
- Video 1 „my back is done” vs Me (b2dc9810) ✅ Whisper „Ah...” + sunete; scaunul corect.
- Video 4 bunicul în garaj (3bba0337) ✅ „Where was this 30 years ago?” exact; ❌ minor: spătarul pare puțin mai înalt decât la master în 2 planuri.
- Video 5 POV plinte (28d7a0cf) ✅ linia de praf dispare, steag.
- Video 6 reveal cu angajați + pânză roșie (846681bb) ✅ „Three, two, one. Woo!”; tricouri roșii fără ecuson/logo.
- Video 7 după reel-ul 2 „Problem / Vs / Solution” (623f4f73) ✅ aceeași femeie în toate planurile.
- Video 8 a doua copie a reel-ului 1, cu bărbat 60 vs fată 30 (d1324c71) ✅ „Oh, my back.”
- Kit pagini: `brand/poza-profil.png` (760×760), `brand/coperta-facebook.png` (1640×624), About/Intro/categorie în BRAND.md și pe board.
- Plan Higgsfield: Ultra → Plus ($49); top-up-ul s-a păstrat (8.010 cr după schimbare).

## Ce merge
- Blocul PRODUS cu „Count of wheels: 4” + „REAL SIZE: seat at mid-shin height” → scaunul a ieșit corect și jos în ambele.
- Un singur clip de 15 s cu planuri pe secunde, la Happy Wan 720p, ține aceeași persoană în toate planurile.
## Ce nu merge
- Muzica de Crăciun nu mai are sens după 25 dec → am folosit anotr-talk-to-you (veselă).

## Cost
- master 2 + fișă 2 + logo 2 + 2 × happy_wan 720p 15 s (~30 cr) = **66 cr** (verificat). Lot 2: 6 × 30 = 180 cr. **Total produs: ~246 cr.**
- Board: https://claude.ai/artifact/MQoAbfN4aPALn7xDKYvGHn (sursă board/index.html). Whisper video2: „Wait, what?!” ✅ + un „Thank you!” inventat la 5,5–9,5 s (acoperit de muzică).

## Montaj v2 (28 dec, Szasz)
- Emoji de iPhone (Apple) din `workflow-ugc/scripturi/emoji_apple/` (emoji-datasource-apple 64 px). `txt_original.py` le ia automat de acolo dacă există.
- Muzică nouă: `heatgrump-studio/music/other/this-will-be.mp3` („This Will Be (An Everlasting Love)”). Refrenul „This will be” începe la 31,6 s și cade pe prima tăietură.
- La videourile copiate după reel-urile lor (1, 8 după Dhdps9bR5LW și 7 după DhdXBxDxstC), textul e identic cu al lor (cuvinte, poziție, mărime CAP 41), doar emoji-urile sunt altele: 😖 / 🥹✨ / 😍👌 / 🙌🧽 / 💚. Script: `workflow-ugc/scripturi/txt_ref.py` (emoji inline cu :hex:, „Me:” aliniat la stânga), montaj `montaj/mont_all.py`.
- La CAP 41, rândurile peste ~24 de caractere se împart pe 2 rânduri.

## Lot 3 (28 dec) — 3 videouri, board separat (board/board2.html)
- Video 9 copie reel 1 (latina 38 vs femeie 58, bucătărie bleumarin), job e8ba6bce ✅
- Video 10 copie reel 2 (blondă 47, mașina de vase + mașina de spălat), job cd0ac5a1 ✅; ❌ minor: în prim-planul de la final baza pare să aibă 5 brațe.
- Video 11 unghi nou: bunica în grădină, „My knees thank me.” (Whisper ✅), job 17ae0e8e; ❌ minor: o manetă mică sub șezut și un spătar puțin mai înalt.
- Cost lot 3: 3 × 30 = 90 cr. Total produs ≈ 336 cr.

## Lot 4 (28 dec) — 3 videouri, board separat (board/board3.html)
- Video 12 soțul fură scaunul, „It's mine now.” (Whisper ✅), job f929a96d ✅
- Video 13 cadou pentru mama, „Okay, I love it.” ✅ (Whisper nu prinde „a... chair?”), job 26350f44 ✅
- Video 14 baia (cadă, toaletă, dulap), job 4ef4e164 ✅
- Cost lot 4: 90 cr. Total produs ≈ 426 cr.

## Lot 5 (28 dec) — 3 videouri, board separat (board/board4.html)
- Video 15: tatăl vopsește plintele (f2d3d5e5) ✅; ❌ minor: în unele planuri scaunul pare puțin mai înalt.
- Video 16: periatul câinelui golden retriever (019181ed) ✅. Foarte bun, câinele adulmecă roțile.
- Video 17: copie 3 după „Problem / Vs / Solution”, doamnă de 64 de ani la frigider și cuptor (f79eb7cf) ✅
- Cost lot 5: 90 cr. Total produs ≈ 516 cr.

## Lot 6 (28 dec) — tipul de video „My sister:” (reel IG Dhe_7hBCrBP, brand SCOOT), board/board5.html
- Analiză: `original3/ANALIZA.md`. Muzica lor („9 to 5”, Dolly Parton) = sunetul original al reel-ului, `heatgrump-studio/music/other/scoot-reel-audio.mp3` (10,46 s); videoul se taie la 10,46 s, tăietura la 4,5 s ca la ei.
- Text identic cu al lor (CAP 50), alte emoji: 😖 / 🤣🛞 / 🧽💚; „SCOOT” → „GLIDE”.
- Video 18 (8815ae90, 11 s, ~22 cr) ✅ aproape identic cu referința. Video 19 (772de90d) ✅.
- Cost lot 6: ~44 cr. Total produs ≈ 560 cr.

## Lot 7 (29 dec) — store reveal 3-2-1, board/board6.html
- Video 20: magazin cu accente albastre, angajați cu veste bleumarin, pânză albastră; bunica se așază pe loc, apoi acasă (f8e3ca15) ✅ „Three, two, one!”
- Video 21: magazin cu accente roșii, tricou roșu, mulțimea filmează și numără, se trage cearșaful de pe piramida de cutii, apoi acasă (c3dad829) ✅
- Video 22 (unghi nou): tura de noapte după închidere, desfac cutia și se întrec pe 2 scaune pe culoarul gol, „Best night shift ever!” (b87d212a) ✅
- Fără nume sau logo de magazin; cutiile au doar poza scaunului și cercul verde. 🛒 nu se vede pe fundal alb → înlocuit cu 🛍.
- Cost lot 7: 90 cr. Total produs ≈ 650 cr.

## Lot 7 v2 (29 dec) — aplicat lecțiile de scalare (reguli/11) pe store reveal (6, 20, 21, 22)
- Hook mai rapid: am tăiat primele 0,9 s (se aude direct „two... one”), deci reveal-ul vine la ~2 s în loc de 3 s (`videoN/raw_cut.mp4`).
- Text nou, un singur text tot videoul până la CTA: „Cleaning enthusiasts / running to the store rn 🏃‍♀️💨”. Fără „Target”/„Walmart” în text (produsul nu se vinde acolo, ar fi o afirmație falsă și risc de marcă/reclamații Meta).
- Video 22: „Store employees when / the new stock arrives 😂🛞”.
- Refrenul piesei pe reveal (la ~2,1 s).

## Lot 8 (29 dec) — idei noi după lecțiile de scalare (hook vizual 1–3 s + progresie + showcase), board/board7.html
- Video 23 „DON'T show this to your mom”: bunica vine în viteză pe hol cu cățelul după ea, „I'm never kneeling again.” (890c3a19) ✅
- Video 24 „The perfect gift for moms with back pain doesn't exi—”: rupe ambalajul la brad, se dă prin casă în pijama, „best gift ever” (9fe2a37b) ✅
- Video 25 „He walked in on me cleaning like this”: ea e întinsă pe burtă sub cuptor, „What are you doing?” → scaunul → „Where has this been all my life?” (8bbac103) ✅
- Video 26 (ideea lui Szasz): tipul stă în mâini pe scaun, scaunul alunecă și el cade în perne → soția: „That's not what it's for” (a15ace90) ✅. Căzătura pe perne a trecut de filtru.
- Cost lot 8: 4 × 30 = 120 cr. Total produs ≈ 770 cr.

## Lot 9 (29 dec) — board/board8.html
- Video 27: câinele trage scaunul pe hol, „best employee of the month” (43c6e0ae) ✅
- Video 28: soția trece în viteză în spatele soțului în timpul ședinței pe Zoom (c70c4669) ✅
- Video 29 și 30: copie a reel-ului GLIDELLA (Dhgo6oONUlz; analiza în original4/), unboxing la 3 s, un singur text pe tot videoul + „Me:”, muzica lor „Feeling Good” (28944b0c, 187185f5) ✅. CAP 48, „Me:” la x 0.17.
- Video 31 și 32: copie a reel-ului RIDE (Dhg-L2GRKMj; original5/) „Daughters DON'T walk... RUN to Target!” → „Jk! We actually make them!” — aici „Target” e ok pentru că imediat urmează „Jk”, deci nu e afirmație falsă. Masa cu 10 scaune a ieșit corect (dd1b196d, 1fb526f2) ✅. Textele sincronizate pe tăieturi (31: 3,8 / 6,95 / 9,55 s).
- Cost lot 9: 2×30 + 2×26 + 2×26 ≈ 164 cr. Total produs ≈ 935 cr.
- Video 27 v2: tăiat 2,3–5,875 s (omul ieșea pe jumătate din cadru + mână „plutitoare” fără corp în prim-planul cu plinta) → 11,5 s, `video27/raw_cut.mp4`.
- Video 29 și 30 v2: scos unboxing-ul (scaunul apărea întors, glitch-uri): 29 tăiat 2,80–5,375 s, 30 tăiat 2,92–5,375 s → ~10,5 s.
- Video 28 v2 (be0082ec): laptopul n-avea logică (ecranul era spre cameră) → refăcut cu „GEOMETRY” scrisă explicit: el se uită în laptop, camera din lateral, vedem spatele capacului ✅. v1 păstrat în `video28_v1/`.
- Video 33 „Every mom over 50 NEEDS this” (reel ROLLI DhgLosBMrqS, original6/) 10 s, muzica lor, tăieturi identice (3,3/5,2/6/8 s) (30dd7d08) ✅. Cost lot: 28 v2 30 + 33 20 = 50 cr. Total produs ≈ 985 cr.

## Lot 10 (30 dec) — mai multe „My sister:” (formatul videoului 18, postat pe Facebook și apreciat de Szasz), board/board9.html
- Video 34 „My sister:” (latina în pulover crem) 7b8c31f0 ✅; Video 35 „My wife:” (soțul se târăște) f2d38f59 ✅; Video 36 „My mom:” (mama de 62 depășește fiica) 47c071c1 ✅.
- Aceeași rețetă: 11 s, tăieturi 4,5 / 8,5 s, muzica „9 to 5” (scoot-reel-audio), text CAP 50.
- Cost lot 10: 3 × 22 = 66 cr. Total produs ≈ 1.050 cr.

## Lot 11 (30 dec) — 2 store reveal stil Walmart, după videoul nostru 6 v2 (postat pe Facebook), board/board10.html
- Video 37 (8425619a) și 38 (1b849e2e): veste bleumarin, accente albastre/galbene, pânză albastră, angajatul se așază + degetul mare, apoi acasă ✅. Tăiat 0,9 s la început (reveal la ~2 s), text „Cleaning enthusiasts running to the store rn 🏃‍♀️💨”.
- Cost lot 11: 60 cr. Contul e comun cu alte chaturi → soldul real se verifică cu `balance`.

## Lot 12 (30 dec) — „Painting baseboards to save $900” (reel SCOOT DhjVYcyTBeg, original9/), board/board11.html
- 3 variante, 10 s, sunetul lor, text CAP 50 în aceleași poziții: 39 tipul de 30 (ce09e726), 40 femeia de 40 (5201311c), 41 tatăl de 60 (483858fe). Tăieturi identice cu ale lor (3,6 / 5,8 / 7,2 s) ✅
- Cost lot 12: 3 × 20 = 60 cr.
