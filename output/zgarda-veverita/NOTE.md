# NOTE: Zgardă cu veveriță proiectată (11 dec 2026)

## Produsul
- Reel referință: instagram.com/reel/DgwjYOkvRID (WoofBeam / beamwoof.shop, ~1,7K like, 35 comentarii), 10,2 s, fără voce (doar muzică/ambient).
- Zgardă silicon bleu deschis, cataramă bleu, inel argintiu; pandantiv rotund alb lucios (ca o bilă), labă bleu în față + lentilă neagră mică dedesubt. Proiectează o veveriță albastră pe podea.
- Master (doar produs, gri): job `9ee60149-49dc-4382-814d-888af0817be9` → `product/master.png`. Referință crop-uri: media `66151846`.
- ⚠️ Produsul real proiectează o imagine de lumină care se mișcă odată cu zgarda; în video veverița e 3D (formula aprobată la PawJoy). De verificat la furnizor ce face exact.

## Analiza reel-ului original
- 0–3,8 s: Jack Russell desface singur cadoul pe podea lângă brad, scoate zgarda cu gura.
- 3,8–5 s: zgarda pe el, se aprinde, apare veverița albastră pe podea.
- 5–8 s: plan frontal, latră/se joacă cu veverița, ea fuge.
- 8–10,2 s: urmărire prin living (canapea bej, podea lemn închis).
- Text (tot timpul, sus): „I accidentally just found every / dogs favourite gift...😭🐶”.
- Caption lor: „The perfect Christmas gift for your dog! 😂🎄”.

## Direcția (Szasz, 11 dec)
- MEREU videouri amuzante: câinele dărâmă bradul, haos prin casă etc. Claude alege ideile.

## Ce merge / ce nu merge
| Data | ✅/❌ | Ce a fost | Motiv Szasz | Formulare |
|---|---|---|---|---|
| 11 dec | ✅ | poza master gpt_image_2 din 3 crop-uri ale reel-ului | identică cu produsul | prompt în `product/` (vezi job) |
| 11 dec | ❌ | video1 v1 plan 3: bradul cade în clipul lung de 15 s | bradul s-a strâns într-un tufiș (morphing) | „topples sideways onto the floor” în clip cu 5 planuri |
| 11 dec | ✅ | bradul refăcut separat 5 s, cameră laterală | cade dintr-o bucată | „the WHOLE tree, as ONE rigid solid object with a straight trunk, tips over to the RIGHT like a falling plank… never shrinks, never melts, never turns into a bush” |
| 11 dec | ❌ | rază de lanternă din lentilă la aprindere (v1 1,4 s) | regulă PawJoy | „a faint fine haze of blue light” nu a fost destul → de scris „NO cone, NO beam” și în planul 1 |
| 11 dec | ⚠️ | al 2-lea câine (pluș) apare în clipul brad după 3,3 s | tăiat la montaj | de adăugat „no toy dogs, no dog figurines” |
| 11 dec | ✅ | plan beteală pe cap + alunecă pe parchet + stă „nevinovat” | amuzant | planurile 4-5 din prompt_v1 |
| 11 dec | ❌ | video1 v1 întreg: veverița urcă în brad / stă în vârful bradului / departe de câine | „animația să aibă sens, să nu se îndepărteze foarte tare de el, accent că fuge după ea” | „darts UP into its lower branches”, „sits on a lower branch” |
| 11 dec | ⏳ | v2: 3 clipuri a câte 5 s, seara, veverița mereu la 0,4–1 m în fața pieptului | — | blocul „THE SQUIRREL AND WHERE IT IS (most important)” din video1-v2/common.txt |

| 11 dec | 🧪 | TEST: reel-ul competitorului (3,6–10,2 s, fără text, fără sunet) ca video_references + master, Corgi, cameră nouă, 7 s | veverița iese ca la ei (mare, 3D realistă, reflexie, aproape de bot) | „@Video1 is ONLY a reference for… HOW THE GLOWING SQUIRREL LOOKS AND BEHAVES… Do NOT copy the dog breed, the room…” |
| 11 dec | ⚠️ | același test: pandantivul nu se vede (doar lumină sub bot), morphing 2,2–2,6 s, pată albastră pe podea copiată, mișcările camerei copiate prea fidel | — | de adăugat „the white pendant ball clearly visible on his chest in every shot” |

| 11 dec | ❌ | video2 clip A cu referința competitorului pe 5 s | a copiat câinele lor (Jack Russell în loc de Corgi) | — |
| 11 dec | ⚠️ | video2 din 4 clipuri separate | parchetul și camera se schimbă între clipuri; veverița fără referință iese „fantomă” albă | — |
| 11 dec | ✅ | **video2 DINTR-O BUCATĂ, 12 s, 5 planuri, referința competitorului (fără text, fără sunet) + master** | același Corgi și aceeași cameră peste tot, pandantivul perfect în prim-plan, veverița realistă lângă bot, bradul cade, voci exacte (Whisper) | `video2-corgi/` prompt job e40dfbf1 + blocurile THE PENDANT / THE SQUIRREL AND WHERE IT IS |

## Costuri
- master: ~2 cr
- video1 v1 (15 s, 720p): ~105 cr
- video1 brad refăcut (5 s): ~35 cr
- TOTAL video1: ~142 cr
- video1 v2 (3 × 5 s): ~105 cr
- test video_reference (7 s): ~49 cr
- video2 Corgi: 4 clipuri × 35 + A refăcut 35 + dintr-o bucată 12 s 84 = ~259 cr
- upscale Topaz 4K (job 724544fa)
- TOTAL produs: ~555 cr + upscale

## FINAL de postat
- `montaj/FINAL-corgi-4K.mp4` (2160x3840, 11,6 s, text + Mariah) + `montaj/caption_corgi.txt`

## Fișiere
- `montaj/FINAL-video1-brad.mp4` (10,7 s, text identic original, Mariah drop 53,4 s pe tăietura spre brad)

## Regula 12 dec (Szasz, prin chatul master)
- De acum videourile noi pentru produsul ăsta: **Happy Wan** (`happy_wan`, mode generate, 720p, 9:16, generate_audio true, doar image_references, ≈2 cr/s; teste noi întâi la 480p). Seedance 2.5 nu se mai folosește.
- Prompt complet în `videoN/prompt.txt`, verificat punct cu punct (METODA §2b); după generare notez aici ce a lipsit.
- Happy Wan ARE `video_references` (max 10 clipuri, 45 s în total) alături de `image_references` (verificat cu models_explore, 12 dec) → rețeta câștigătoare se păstrează: reel-ul competitorului (fără text, fără sunet) ca video_references + master ca image_references, video dintr-o bucată. Test întâi la 480p.

## Regula finală 12 dec (înlocuiește Happy Wan)
- Video: **Wan 3.0 Prime** (`wan3_0_prime`), **480p**, 9:16, generate_audio true, enable_thinking true, ≈1,25 cr/s (12 s ≈ 15 cr). Fără 720p/1080p/upscale dacă Szasz nu cere.
- Acceptă image_references (max 10) + video_references (max 5) — verificat cu models_explore → rețeta zgărzii rămâne: reel competitor (fără text/sunet) + master, un singur clip pe concept.
