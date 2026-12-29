# Baston care devine scăunel (brand: perchy) — NOTE (ce merge / ce nu merge)

## Status 28 dec 2026
- Produs din research Mutual 28 dec (scor 8/10): https://www.mutualdropship.com/product/detail/G202612356070 — 3,62 $, ~950 g, vânzare 49,99 $. Poza lor: `original/mutual-G202612356070.png` (urcată în Higgsfield: media ad592fd2).
- Sursă și cifre reale: `SURSA.md` (sarcina maximă și transportul SUA NEVERIFICATE pentru modelul nostru → nu promitem cifre).
- Brand: **perchy** (@perchy.home), cuvânt de comentariu **PERCH**. Texte în `brand/BRAND.md`, logo `brand/logo-perchy.png` (job 6870f8d3).
- **MASTER** (job 0cf73cec): deschis ca scaun — 3 picioare argintii prin inelul negru, șezut triunghiular negru, tubul lung cu mâner T negru. ✅ identic cu poza Mutual.
- **Fișă unghiuri** (job 509cfb49) — ⚠️ NU o mai da ca referință la video (din cauza ei apărea al doilea baston): închis ca baston / deschis / prim-plan mecanism (inel + buton). ✅
- Bloc produs comun pentru toate prompturile: `product/BLOC-PRODUS.txt` (Count of legs: 3, Count of seats: 1, cum se deschide, cum stai pe el).

## Lot 1 — 3 videouri Wan 3.0 Prime 480p, 15 s, enable_thinking (~18,75 cr fiecare)
- Video 1: bunicul la coada de la casă (job 5aa6d47e) — „Wait... where'd you get that?” / „My granddaughter.”
- Video 2: POV cadou pentru bunic (job 4a71c32a) — „A cane? I don't need a cane.” / „Okay. That's smart.”
- Video 3: parada de Crăciun în orășel, bunica stă jos, soțul gelos (job 9f5133f3) — „You didn't get one for me?” / „Nope.”

## Verificarea conceptului (înainte)
- Coada lungă la supermarket: reală (oamenii 60+ chiar obosesc), produsul se folosește exact așa. ✅
- Cadoul: bunicii primesc des bastoane cadou; reacția sceptică → convins e naturală. ✅
- Parada: oamenii stau ore în picioare; scăunelul e exact pentru asta. ✅
- Fizica: trepiedul stă pe 3 picioare, omul stă pe șezutul mic cu mânerul în față, între genunchi (așa se folosește real).

- Video 4 (job 53639a50): parcul de distracții din Florida, „Grandma, can I sit?” / „Get your own.”, cu blocul de produs reparat (SEATED: tub argintiu gol).
- Montaj: `montaj/mont.py` (TikTok Sans prin txt_ref.py, CAP 41, emoji Apple, muzica „This Will Be” cu refrenul la 31,6 s pe prima tăietură). Finale: `montaj/videoN_FINAL.mp4`. Caption-uri: `montaj/captions.md` + `caption_videoN.txt`.
- QA complet: `ANALIZA-lot1.md`. Whisper ✅ la toate 4.
- Pagina de descărcare: https://claude.ai/artifact/SVFDuMF55U9dnEWNFTcUBz (sursă `board/index.html`) (build: `python3 board/build.py 1,2,3,4 index.html`).
- Cost lot 1: master 2 + fișă 2 + logo 2 + 4 × 18,75 = **~81 cr**.

- 28 dec 20:10 (mesaj de la sesiunea principală): sursa e DOAR Mutual. Pagina citită cu Playwright: șezut 32 cm, înălțime 48 cm, baston 70–90 cm cu 5 trepte, oțel inox, 950 g, livrare 6–12 zile lucrătoare, sarcina maximă NESCRISĂ. Detalii în SURSA.md §0, pozele în `original/mutual/`. Master-ul făcut după poza lor principală se potrivește.

## Video 5 — TEST reparație „al doilea baston” (28 dec, Szasz: „da”) ✅
- Job 8b31d06a, același concept ca video 1 (supermarket), 15 s, ~18,75 cr. Whisper ✅ „Wait, where'd you get that?” / „My granddaughter.”
- ✅ REPARAT: când stă jos, ține doar mânerul scaunului, iar tubul e gol, fără pânză. Nu mai există un al doilea baston. Pânza iese de sub mâner și se întinde ca șezut (exact ca produsul real).
- Ce s-a schimbat: (1) referință DOAR master-ul deschis (0cf73cec), FĂRĂ fișa de unghiuri; (2) blocul nou `product/BLOC-PRODUS-v2.txt`: „ONE SINGLE OBJECT THAT TRANSFORMS… After this the cane NO LONGER EXISTS as a cane: it has become the stool… His hands hold ONLY that T-handle. NO second cane”.
- Pe board, video 5 e primul (îl înlocuiește pe video 1).
- ❌ Szasz (28 dec): „în ultimele secvențe tot se vede greșit și s-a văzut nerealist, nu cum avem noi de obicei”. QA mărit: (1) la 9–15 s tubul cu mânerul iese DREPT prin MIJLOCUL șezutului, ca un stâlp central (4 tuburi) — fraza „the long tube rises from the front corner of the seat between his knees” l-a pus în centru; (2) planul de jos dintre picioare nu l-ar filma nimeni; (3) Wan 3.0 Prime 480p arată moale și „lustruit” față de Glidey (Happy Wan 720p, aspect real de iPhone).

## Video 6 — retest: Happy Wan 720p 15 s (ca Glidey), geometrie scrisă exact (job 306f2c69, ~30 cr)
- Tubul lung = unul din cele 3 picioare, DIAGONAL, pe lângă un colț, „NOTHING passes through the middle of the seat, NO vertical center pole”; plan lateral la înălțimea șoldului în loc de cel dintre picioare; realism „real iPhone footage, handheld, real skin with pores…”.

- ✅ REZULTAT video 6: aspect real de iPhone (ca Glidey); geometria corectă: în profil se văd 3 picioare în X la inel, iar tubul lung urcă oblic de la colțul din față la mânerul din fața genunchiului; fără stâlp central și fără al doilea baston. Whisper ✅ „Wait, where'd you get that?” (7,2 s) / „My granddaughter.” (13,5 s). ❌ minor: pe coșul roșu e un scris mic inventat, neclar.
- Concluzie: pentru produsul ăsta folosim **Happy Wan 720p** (~30 cr / 15 s) + doar master-ul ca referință + blocul de geometrie din `video6/prompt.txt` (copiat în `product/BLOC-PRODUS-v3.txt`).
- Board: video 6 e primul; videourile 1 și 5 sunt scoase.

## Lot 2 (29 dec) — 5 videouri Happy Wan 720p 15 s în stilul video 6 (Szasz: „ți-a ieșit bine video 6, fă și restul la fel + 2 cu The Problem vs Solution”)
- Toate cu DOAR master-ul ca referință + `product/BLOC-PRODUS-v3.txt`. Cereri: `product/req-lot2.json`.
- Video 7 = refacerea lui 2 (cadou bunic), job 3e49d9a3 ✅ Whisper „A cane? I don't need a cane.” / „Okay, that's smart.”
- Video 8 = refacerea lui 3 (parada), job 0befc40b ✅ „You didn't get one for me?” / „Nope.”
- Video 9 = refacerea lui 4 (parc de distracții), job aa87080c ✅ „Grandma, can I sit?” / „Get your own.”; ❌ minor: când stă jos, mânerul e mai mult în spatele ei decât în față.
- Video 10 = Problem / Vs / Solution: bunica la locul de joacă, toate băncile ocupate (job 459787c2) ✅ fără vorbe.
- Video 11 = Problem / Vs / Solution: bunicul la meciul de baseball al nepotului (job 42ff9dc4) ✅ „Go, buddy!”; în fundal se aud strigăte din public (normal la meci, acoperite de muzică).
- QA: mecanismul e corect în toate 5 (în profil se văd 3 picioare în X, tubul lung urcă oblic la mâner, fără stâlp central, fără al doilea baston); aspect real de iPhone.
- Board: videourile 6–11 (cele vechi, 1–5, sunt scoase). Cost lot 2: 5 × ~30 = ~150 cr. **Total produs ≈ 280 cr.**

## Lot 3 (29 dec) — hook-urile @tryglidella (Szasz: „îmi trebuie conceptele astea”, apoi „fă cele 2 videouri”)
- Analiza: `original/glidella/ANALIZA.md` (reel-urile Dhfmp8qN9Ij și DhfnB23N85P, descărcate cu yt-dlp după 1–2 reîncercări).
- Cutia perchy: `brand/cutie-perchy.png` (job 91b86c7e), carton înalt alb cu benzi verzi, logo și poza produsului. Referință @Image2 lângă master.
- Video 12 „Don't show this to a grandpa who hates waiting… 😭😂🦯” (job 0eba9a65) ✅ raftul plin de cutii perchy, reacția fiicei, unboxing POV, bunicul pe verandă, mâna bate în șezut.
- Video 13 „The perfect gift for dad doesn't exi… 😭🎁❤️” (job 753f7713) ✅ perdeaua, peretele de cutii, surorile sar; Whisper „3, 2, 1, let's see how it turns out!”; tatăl pescuiește pe ponton.
- ✅ Cutiile perchy pe raft au ieșit identice și cu logo-ul corect (doar cadre medii).
- Cost lot 3: cutie ~2 + 2 × ~30 = ~62 cr. **Total produs ≈ 342 cr.**

## Montaj v2 fără timp mort (29 dec, Szasz: „taie dead spaces”)
- `montaj/mont2.py`: din fiecare clip se păstrează doar bucățile cu acțiune (`SEG` în secunde brute), tăiate la începutul și sfârșitul planurilor; hook-ul (segmentul 0) rămâne întreg, replicile întregi (verificat cu timpii Whisper). Textul e legat de segmente, CTA-ul pe ultimele 2,6 s, refrenul pe prima tăietură.
- Durate: v6 13,1 s · v7 12,6 · v8 13,1 · v9 11,4 · v10 11,8 · v11 11,8 · v12 11,9 · v13 11,3 (înainte: 15 s).

## Ce merge
- Poza Mutual ca referință pentru master → produsul a ieșit identic din prima (3 picioare, inel, șezut triunghiular, mâner T).
- Blocul de produs cu „OPENING: presses the small black button, the three silver tubes swing apart at the black ring like a camera tripod” → deschiderea iese corectă și credibilă în toate 4.
- „Count of legs: 3” scris în blocul de produs ȘI în planul de deschidere → mereu 3 picioare.
- Wan 3.0 Prime 480p, 15 s, enable_thinking: aceeași persoană în toate planurile, replicile exacte (Whisper ✅ 4/4).
- Planul jos „low angle close-up at knee height” pentru deschidere = cel mai bun moment WTF.

## Ce nu merge
- ❌ Când persoana stă jos, pe tubul cu mâner atârnă o pânză neagră (ca bastonul închis din fișă) → pare că ține un al doilea baston. Fraza „this tube is BARE shiny silver… NO black fabric hanging on it… never holds a second cane” NU a reparat (video 4).
  → ✅ REZOLVAT la video 5 (vezi mai sus). Idee veche: refac fișa cu vederea „închis” fără pânză atârnată (pânza strânsă pe tuburi cu o curelușă neagră) SAU dau doar master-ul (deschis) ca referință la planurile cu omul așezat.
- ❌ minor: în planul „pe podea” de la video 1, modelul a pus bastonul închis în loc de trepied.
