# Red light pentru duș (12 dec 2026)

Referință: https://www.instagram.com/reels/Dg0Ub9loBFb/ (12,7 s) — panou mare în duș face scântei („The problem 🧯”) → disc rotund negru cu ventuză pe faianță („vs…”) → lumina stinsă, baia roșie („The solution 😳”).
Produs: disc negru ~20 cm, ~15 LED-uri, buton pe lateral, suport separat cu ventuză + twist-lock.
Master: product/master.png (job ef35e420-258b-405d-99ab-ecf4eec564cc). Are 16 LED-uri (original 15) — minor.
Personaje: cele 50 ale lui Szasz (personaj_NN în Higgsfield). În duș: costum de baie întreg (spatele gol = risc NSFW).
Model: Wan 3.0 Prime 480p, enable_thinking, image_references = master + față (Szasz: „facem cu wan 3.0 prime să vedem, 2 de test”). Inițial ceruse Seedance 2.5 480p + upscale.

## Joburi
| clip | personaj | job | cost |
|---|---|---|---|
| video1 copia reel-ului | 05 (7ef34084) | a18ee9f8-c06e-483a-a71c-cc79ac1f988a | 15 cr |
| video2 hook Target | 33 (238f0594) | 425a92e2-1b93-428f-8682-6b2992294910 | 15 cr |
| video3 copie completă 10 planuri, faianță albă | 23 (feae8cac) | be19bef4-aa1c-4df7-a084-561ed446fab7 | 16,25 cr |
| video4 copie completă, faianță bej | 09 (7439ffc9) | adab89e2-d846-4df7-ae0e-c578da49421d | 16,25 cr |
| video5 copie completă, zellige albastru | 08 (14f3929f) | 8db930c5-4454-448d-be0d-3afd2688875a | 16,25 cr |

## Ce merge / ce nu merge
(după QA)
| 12 dec | ✅ (test) | video1 copia reel-ului, Wan 3.0 Prime 480p, 12 s, personaj 05 | panou mare → se stinge, unboxing cutie neagră, ventuză + disc pe faianță verde, întrerupător, baia roșie | scânteile la priză sunt slabe (doar o mică strălucire); duș nu curge vizibil |
| 12 dec | ✅ (test) | video2 hook Target, personaj 33 | magazin Target real, raft cu cutii negre, replica „Wait, it goes in the shower?” corectă (Whisper), montaj ventuză, baia roșie | ea se uită în cameră, nu la prietenă — OK pentru hook |

Lecții:
- Wan 3.0 Prime cu master + poza personajului ca image_references: fața și produsul consistente în toate planurile, 5–6 planuri în 12 s merg.
- Whisper pe clip fără voce poate „halucina” text — folosește vad_filter=True.
- Scântei: de scris mai explicit („a bright shower of orange sparks spraying out of the outlet, clearly visible”).

Planurile reel-ului original (studiat la 4 fps): 0–2 panou mare în duș (larg, de la ușă) · 2–2,7 scântei, lumina se stinge · 2,7–3,4 mâna în halat alb trage săculețul de satin negru de pe cutie · 3,5–5 scoate discul din spumă · 5–6,6 ventuza pe faianță · 6,7–7,6 prinde discul · 7,7–9,3 apasă butonul lateral, discul se aprinde cu halo · 9,5–10 întrerupătorul · 10–11,3 baia roșie, larg · 11,5–12,7 umeri ude din spate, roșu.
Szasz (12 dec): „vezi să fie toate cadrele din clipul original” → video3–5 au toate cele 10 planuri.

| 12 dec | ✅ | video3 (personaj 23, faianță albă) | toate cele 10 planuri, săculeț satin, buton → halou roșu, umeri din spate | panoul mare iese mai îngust decât în original |
| 12 dec | ✅ | video4 (personaj 09, faianță bej) | toate cele 10 planuri, scântei clare la panou | o clipă LED-urile par albe când ține discul (4,5–5 s); perdea în loc de ușă de sticlă |
| 12 dec | ✅ | video5 (personaj 08, zellige albastru) | toate cele 10 planuri | ultimul plan (umeri) nu e roșu peste tot, doar discul; scântei mici |
- Prompt complet cu 10 planuri pe 13 s (video3–5/prompt.txt) a mers din prima la toate 3 — refolosește-l cuvânt cu cuvânt, schimbă doar păr/costum/faianță/mobilier.
- Montaj: montaj/videoN-montaj.mp4 — 1080x1920 (scalat din 480p), text identic cu reel-ul (txt_original.py, cap 48, cy 0.27): „The problem 🚿” 0,9 s → „vs...” la scoaterea discului → „The solution 😳” la întrerupător; Mariah drop 53,4 s pe „vs...”, volum 0,55.

## 13 dec — upscale 4K + board + brand
- Upscale ByteDance 4K, 30 fps, aigc pe toate 5 clipurile brute (fără text), apoi text + muzică peste 4K: montaj/RedRitual-videoN-4K.mp4 (2160x3840, ~25–29 MB).
- Linkuri 4K publice (Higgsfield): v1 077891c5…, v2 32e97f60…, v3 a043f5ee…, v4 b0c0ecab…, v5 87db5323… (d2ol7oe51mr4n9.cloudfront.net/user_…/<id>.mp4).
- video2 text: „POV: you found a red light / that goes IN the shower 😳” (0,3–5,6 s), vocea ×2,5 peste muzică 0,55 — verificat Whisper. GREȘEALĂ: volume=0 urmat de volume=2.5:enable= dă tot 0 → folosește volume='if(between(t,a,b),2.5,0)':eval=frame.
- Brand: RedRitual (logo brand/logo.png, texte brand/brand.md, captions brand/captions.json).
- Board: https://claude.ai/artifact/5c8R71MtWrDMJ18njdXG45 (sursă board/).
