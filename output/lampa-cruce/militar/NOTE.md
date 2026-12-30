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
