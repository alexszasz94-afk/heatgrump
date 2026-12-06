# UGG x Teachers — test privat (5 dec 2026)
Szasz: „fă-l așa doar că pentru UGG” — test, NU se postează nicăieri.

- Original: instagram.com/reel/DgkOmNxhIs5 („NIKE x Teachers”, 14.85 s, 1080x1920). Media Higgsfield: 3fe41240-e289-4cbf-b7b1-e69c8cda63a8
- Tăieturi original (ffmpeg scene): 5.65, 6.55, 7.25, 8.05, 8.93, 9.70, 10.18, 11.20, 12.15, 12.82, 13.58 s
- Referințe gpt_image_2_6 (9:16, 2k, high):
  - cizme UGG Classic Mini „Teachers Edition” pastel: 00c65802-4d89-4706-bf12-b23a764e2b34
  - cutie UGG Teachers Edition: 5bafc5cc-e778-4ae6-9ce4-1b1b3b921aec
  - magazin UGG + vânzătoare nouă: a79ae5fb-d005-4596-ac05-a9f08c666c84
- Video: seedance_2_5 omni_reference, 15 s, 720p, 9:16, bitrate high, fără audio generat (105 credite). Prompt: video-prompt.txt
  - v1 job: 6e7a389a-4347-45db-8f61-bead208c5cc6
- Montaj: text „UGG x Teachers 👩‍🏫🍎” (text.png, y 0.13) + sunetul original.
  - v1 QA: PICAT — 0-6 s a copiat magazinul Nike + fata originală + cutia Nike, iar textul „NIKE x Teachers” e ars pe tot videoul. A doua parte (cizme UGG) e foarte bună.
- v2: referință curățată (delogo pe text, x170 y240 w740 h210): 08313f70-0c7e-46df-99d0-bf082ee5e6f0
  - start frame UGG (aceeași compoziție ca originalul): d60cc09d-e214-4b96-bd5e-92f56c0e02ae
  - v2 job: 3d28bb95-4662-4b64-a5d9-c3e1875a5665
  - v2 QA: PICAT la 0-5.6 s (a ignorat start frame-ul, iar a copiat magazinul Nike). 5.6-15 s BUN (urme fine de delogo, acoperite de text).
- v3 = montaj din 2 bucăți: A (magazin) seedance omni DOAR cu start frame + cutie, fără video ref, 6 s: 6605e02f-5492-44c2-a71a-a2d783473a65; B = v2 5.65-15 s.
- Text: S=60, y 0.125 (mărimea originalului, acoperă urmele de delogo).
- Lecție: cu video_reference, Seedance copiază aproape 1:1 primele secunde (brand, fețe, text ars) chiar și cu start_image. Pentru scene cu brand străin: generează scena separat fără video ref.
- FINAL v3 (final-v3.mp4, 14.37 s, 720p): partA 0-5.667 + v2 5.667-6.583 + v2 7.25-15.04 (scos cadrul de Crăciun cu cutia Nike, 6.58-7.25), text-top.png (y 0.03) în magazin ca să nu acopere fața, text.png (y 0.125) în rest, audio original.
  - Rămas: la 5.7-6.6 s capacul cutiei din clasă are un logo neclar, iar baza roz un swoosh mic. Dacă trebuie curat 100%: regenerează și scena din clasă fără video ref (~40-50 credite).
  - Credite: ~270 brut, ~126 cashback (50%).

## Runda 2 (feedback Szasz 5 dec): blururi, design cizmă inconsecvent, buzele nu se mișcă în hook
- Analiză deep: ANALIZA.md (tăieturi, transcriere: 2.82–4.68 vânzătoarea „Thank you very much, enjoy it!”, 4.80–5.38 clientul „Thank you!”).
- Fișa produsului (product sheet): 79e0c0fc-da48-4d74-b967-0b83a777e581 (refs/product-sheet.png) — se pune la FIECARE generare.
- Audio magazin 0–6 s (pentru lipsync): 4fd91c45-371e-4407-b7e6-19c671960a82
- v4 = Genjutsu (hf_mult_motion_control, 720p, 105 cr) pe clipul ORIGINAL (fără delogo), prompt „REMOVE ALL ON-SCREEN TEXT”, ref: start frame UGG + product sheet + cutie. Job: 656a2ea9-415d-4b11-8e75-48dbb2f0ec33
- v4 QA deep (4 fps): FĂRĂ text ars, FĂRĂ blur, magazin UGG, vânzătoarea = start frame, buzele se mișcă 3.0–4.6 s, cizma = fișa produsului (față/lateral/spate/brelocuri). Rămas: swoosh Nike luminos pe fața tejghelei 0–5.65 s.
  - fix: seedance video_edit pe v4 0–6 s (4ab5933a…), swoosh → UGG, 45 cr. Job: 5d9848cf-27e8-4736-9044-a5958e067fcf
  - montaj: montage-v4.sh <clip_magazin> → final-v4.mp4
- store-fix OK (swoosh → UGG, fața și buzele păstrate). FINAL v4: final-v4.mp4 (14.84 s, 720p) = store-fix 0–5.65 + v4 5.65–15, text-top/text.png, audio original. QA 4 fps: fără Nike, fără text ars, fără blur, cizma = fișa produsului.
  - Credite runda 2: fișă 15 + Genjutsu 105 + edit 45 ≈ 165.
- v5 (Szasz: „papucul nu se vede bine în unele cadre, încearcă Seedance cu video ref + toate referințele”): seedance_2_5 omni 15 s 720p.
  video ref = v4 CURAT (store-fix + v4, fără text, fără Nike): ee1cf272-af15-4716-887d-24aab41847ec; start_image d60cc09d; refs: fișă 79e0c0fc, cizme 00c65802, cutie 5bafc5cc, magazin a79ae5fb. Job: 784cf487-bd21-440d-968d-ba9a266b9db7
  - v5 QA: ≈ v4 (aceleași cadre), cizma ok peste tot, buzele ok, fără Nike/text. Slab: prim-plan 10.208–11.208 (partea simplă, neclară — copiat din ref).
  - fix: start frame prim-plan exterior (brelocuri + scris) 24fdc733-87ad-44f0-a14a-994bfb003041 (refs/closeup.png) → seedance 4 s: 85632c2e-97fb-4832-96d5-8efa4f1369a1 → montage-v5.sh → final-v5.mp4
  - closeup.mp4 OK (fereastra 2.7–3.7 s: brelocuri + scris + etichetă clare). FINAL v5: final-v5.mp4 (14.84 s, 720p). QA 4 fps: cizma = fișa în toate cadrele, fără Nike/text/blur, buzele ok.
  - Credite runda 3: v5 105 + prim-plan 15 + 28 ≈ 150 (cashback 50%).

## Runda 4 (6 dec): „fă să vedem cum iese” — reparații din ANALIZA-FINAL-v5.md
- Bilet: start frame cu textul corect 98da0725-4a20-4f41-ad49-68766dce74b0 → seedance 4 s d602cd1d-da9e-4c46-b7cc-db001dea0df9 (înlocuiește v5 7.208–8.167)
- Covor alfabet: start frame 8eb647cf-6539-4e92-88d1-d80b10e24843 → seedance 4 s 77a8a5e3-b92b-409e-9d11-0b73219cc5fb (înlocuiește v5 12.833–13.583)
- Montaj: montage-v6.sh → final-v6.mp4 (720p), apoi upscale 4K (Topaz 2160p) pentru claritate.
- card.mp4 OK (bilet corect, lizibil, CARD_IN 1.0), rug.mp4 OK (covor alfabet F, cizme = fișa, RUG_IN 0.25). final-v6.mp4 (720p) livrat.
- Upscale Topaz 2160p 9:16 pe final-v6 (media ae5dc69d-f562-4935-8963-953dbeb4e477): job 0d035eea-3144-411c-acab-3edb8a34ec79 → final-v6-4k.mp4
- 4K: final-v6-4k.mp4 (2160x3840, 30 fps, audio original, 27 MB după re-encodare crf 20; raw Topaz 96 MB). Mai clar decât 720p (textură piele, margini scris).
- v7 (Szasz: „cadru semi în plus când pune cutia pe masă”): tăiat cadrul de Crăciun (v6 6.583–7.208) + 0.15 s (5.5–5.65) unde textul de sus rămânea peste birou. final-v7.mp4 (720p) / final-v7-4k.mp4 (4K), 14.03 s, audio original de la 0 (buzele rămân sincron).
