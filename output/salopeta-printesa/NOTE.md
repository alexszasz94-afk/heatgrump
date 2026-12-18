# Salopetă fleece prințesă — NOTE (18 dec 2026)
Reel de referință: https://www.instagram.com/reel/Dg44iP7yKKq/ (salopetă fleece maro, 5.020 comentarii) — vezi ANALIZA.md.
Varianta noastră: „prințesă”, generic, fără Disney/personaje.

## Poze master (gpt_image_2, 9:16, 2K, high — 7 cr/poză, nu 2)
- product/master-A-ice.png — job b693f62f-7b87-403f-a84d-9404b4eef5f7 — ice-blue, tiara argintie + fulgi brodați, bretele dungi argintiu-alb.
- product/master-B-rose.png — job 73ce5229-4e8a-45c0-a4db-793e7a9acad3 — blush pink, coroniță aurie + 2 trandafiri roșii, bretele dungi auriu-alb.
- Alegerea (18 dec, Szasz): **Golden Rose** („e toppp”) → product/fisa-2-golden-rose.png e referința pentru toate videourile.

## Fișe complete, 4 modele prințesă (18 dec, Szasz: „mai multe modele de prințesă, fișa integrală”) — 4 × 7 cr
Față + spate (bretele în X) + 4 prim-planuri (broderie buzunar, bretea cu cataramă și clips, fermoar lateral, manșetă jogger).
- product/fisa-1-ice.png — job 1ff82b56-cb8d-4d6a-a2e1-b6b4088c213b — ice-blue, tiară + filigran și fulgi argintii pe picioare
- product/fisa-2-golden-rose.png — job af328e54-11df-4d09-bb97-dd0078cbed48 — galben-auriu, coroniță + trandafir, ghirlandă de trandafiri la glezne
- product/fisa-3-snow-apple.png — job c18a56d5-ff10-493b-a5c0-15bc11743137 — pieptar navy + picioare galbene + manșete roșii, mere (RISC: cel mai aproape de un costum cunoscut → posibil ip_detected / Meta)
- product/fisa-4-green-lily.png — job fe73462b-4a32-45b7-9fc0-2cc61449b7d3 — verde salvie, nuferi crem + vrejuri aurii, manșete crem
Proporții de adult OK (prompt: „ADULT WOMEN'S proportions: long legs”).

## Descriere produs (aceeași în fiecare prompt) — de fixat după alegere

## Ce merge
- video1b (18 dec, Szasz: „refă, atenție la logica mișcărilor, personaj din cele 50”): personaj_05 ca @Image2 lângă fișă = fața păstrată perfect. Logica bretelelor corectă.
- video1 (Golden Rose): 1 clip Wan 3.0 Prime 15 s, fișa ca image_references, prompt pe secunde (video1/prompt.txt) → bun din prima. Replici exacte, steag, bretele în X la spate.
- „one step closer to the camera” = apropiere naturală fără zoom (bun pentru detalii).
- Montaj: text identic cu originalul („Cutest princess fleece overalls 🤩”, TikTok Sans 600, mic, alb, umbră fină, fără contur, y=44,8%, 0–4,2 s), Mariah de la 46,7 s (drop la 6,7 s după hook), muzica 0,22 sub voce.
- Prompt master cu fiecare detaliu din reel (bretele stretch cu dungi + cataramă + clips, buzunar cu clapă, 2 fermoare laterale, manșete jogger) → ambele poze au toate detaliile.

## Ce nu merge
- v1: promptul descria REZULTATUL („snaps the clips”) → bretelele au apărut singure prinse, efect înainte de cauză. Soluție (v1b, merge): STARTING STATE explicit + fiecare mișcare a mâinii pe secunde + „every result happens only AFTER the hand movement that causes it” + „straps never appear or clip by themselves”.
- v1: trepied la talie + pas spre cameră → cap tăiat. Soluție: trepied la piept, 2,5 m, „head NEVER leaves the frame”.
- „overalls only pulled up to mid-thighs at 0 s” nu e respectat complet de Wan (pornește aproape de talie).
- Fermoarele laterale ies pe burtă, nu pe șold → în prompt: „zipper pockets on the SIDES of the hips, near the side seams”.
- Pozele flat-lay arată puțin „de copil” (picioare scurte, croială lată). În video descriem explicit „women's adult size”.
