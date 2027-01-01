# NOTE: Lampa-memorial MILITAR (variantă nouă a lămpii-cruce) — 30 dec 2026

⚠️ PRODUS NOU, NU EXISTĂ ÎNCĂ LA FURNIZOR. Furnizorul Mutual Dropship (G202612477425) face doar crucea cu umbra lui Isus. Înainte de vânzare: furnizor sau print 3D cu forma „battlefield cross” care proiectează un soldat în genunchi. Videoul trebuie să arate EXACT ce face produsul real → refaci videoul după primul produs real.

## Design
- Master B (gpt_image_2_6 2K, job 7a83ca3a): memorial „battlefield cross” din plastic negru mat printat 3D, tavă cu pereți: pușcă cu țeava în jos, cască sus, plăcuțe de identificare, bocanci cu șireturi; puc-lampă rotund pe pușcă. `product/master-B.png`. (A, job b129b85d: pucul prea mare, mai puțin clar — rezervă.)
- Referință efect (job 55330316): `product/efect-ref.png` — umbra unui soldat în genunchi, casca lipită de față, lângă memorialul mic, halou cald.
- Cost imagini: 3 × 2 = 6 cr.

## Video1 — veteranul din Vietnam (wan3_0_prime 480p 15 s, job a3179804, ≈19 cr)
- Fiica îi dă lampa, el: „What's this, a nightlight?”, ea o agață lângă steagul pliat + poza lui tânăr, o atinge → umbra soldatului în genunchi; el: „That's every one of us.”, se ridică și salută.
- Whisper: replici exacte (2,7 s / 9,6 s).
- Montaj: `video1/montaj/FINAL-veteran.mp4` (11,6 s): 1,6–4,47 / 6,3–7,27 / 7,27–9,27 / 9,27–11,63 / 11,63–15. Text (cy 0.115, TikTok Sans 600 contur 3 px): „Got my Vietnam vet dad / a "night light" 🇺🇸” → „I didn't expect / this reaction 🥹” → „Comment "HONOR" / for the link 🇺🇸”. Voce ×2,5 + „Ordinary” 0,55 constant.

## Ce merge / ce nu merge
| Data | ✅/❌ | Ce | Formulare |
|---|---|---|---|
| 30 dec | ✅ | umbra soldatului în genunchi lângă memorial, din imaginea-referință generată | @Image2 = efect-ref + blocul THE EFFECT |
| 30 dec | ✅ | poveste veteran: întrebare → aprindere → lacrimi → salut | prompt în jobs/aici |
| 30 dec | ❌ | pucul deja aprins când fiica agață lampa (înainte de atingere) → tăiat la montaj | de scris „the puck stays completely DARK until her finger taps it” |
| 30 dec | ⚠️ | șapca cu steag nu a apărut | — |
| 30 dec | ⚠️ | textul la cy 0.17 acoperea fruntea în prim-plan → cy 0.115 | — |

## Video2 — fetița „Is that Daddy?” (happy_wan 720p 15 s, 30 cr, job 3e6d2e1f)
- Final: `video2/montaj/FINAL-fetita.mp4` (12,9 s). Whisper exact: „I miss daddy.” / „Is that daddy?” / „He's always watching over you.”
- ✅ „The puck stays completely DARK until her finger taps it” → a mers (reparat față de video1).
- ⚠️ fetița pare ~4 ani în loc de 6.

## Video3 — garajul veteranilor (happy_wan 720p 15 s, 30 cr, job 86229d2d)
- Final: `video3/montaj/FINAL-garaj.mp4` (14,7 s). Whisper exact: „Brother, open it.” / „A nightlight?” / „To the ones who didn't come home.”
- ✅ pucul stins până la atingere, oameni obișnuiți cu burtă, steag mare + steag pliat.
- ⚠️ luminițele din garaj par aprinse în prim-planul cu ei, după ce le-au stins.

## Happy Wan 720p vs Wan 3.0 480p (30 dec)
- Happy Wan 720p (2 cr/s) a ieșit vizibil mai realist (piele, lumină de telefon, dezordine reală) decât Wan 3.0 480p. Durează mai mult (~10 min).

## Board
- https://claude.ai/artifact/TWpsPx3yzQo6HhzjvdcXSN (slug d6b7acbb-e30d-4074-9117-f31e774daccf), sursa în `board/`.

## Costuri varianta militară
- imagini 6 cr + video1 19 cr + video2 30 cr + video3 30 cr = 85 cr

## Corecturi 30 dec (Szasz: „de ce se aud așa multe sunete?” + „textele ca la Glidey”)
- ❌ Am pus TOT sunetul generat (pungă, întrerupător, sticle, ceas, zumzet) ×2,5 + loudnorm peste muzică → prea multe zgomote.
- ✅ Acum: din clip rămâne DOAR vocea, în ferestrele în care se vorbește (Whisper, ±0,15 s, fade 0,1 s), ×2,2; restul doar muzica „Ordinary” 0,5; alimiter în loc de loudnorm. Regula: niciodată sunetul întreg al clipului AI peste muzică.
- ✅ Text în stilul Glidey: `workflow-ugc/scripturi/txt_ref.py`, CAP 41, cy 0.20, emoji Apple (`:hex:`), CTA „Comment “HONOR” if / you want one! 🇺🇸”.

## Board în formatul standard (30 dec, Szasz: „refă în formatul care îl folosim la restul”)
- `board/build.py` (copie după rolling-stool), captions din `montaj/captions.md`, MP4 de pe GitHub (`montaj/videoN_FINAL.mp4`), kit pagini din `brand/`, secțiune Sursă și preț. Același link de board.
- Brand: honor glow (`brand/BRAND.md`). Imagini brand: 3 × 2 cr = 6 cr (prima copertă respinsă: memorialul stătea pe comodă cu suport).
