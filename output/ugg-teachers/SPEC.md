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
