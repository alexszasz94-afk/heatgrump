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

## Ce merge / ce nu merge
(după QA)
| 12 dec | ✅ (test) | video1 copia reel-ului, Wan 3.0 Prime 480p, 12 s, personaj 05 | panou mare → se stinge, unboxing cutie neagră, ventuză + disc pe faianță verde, întrerupător, baia roșie | scânteile la priză sunt slabe (doar o mică strălucire); duș nu curge vizibil |
| 12 dec | ✅ (test) | video2 hook Target, personaj 33 | magazin Target real, raft cu cutii negre, replica „Wait, it goes in the shower?” corectă (Whisper), montaj ventuză, baia roșie | ea se uită în cameră, nu la prietenă — OK pentru hook |

Lecții:
- Wan 3.0 Prime cu master + poza personajului ca image_references: fața și produsul consistente în toate planurile, 5–6 planuri în 12 s merg.
- Whisper pe clip fără voce poate „halucina” text — folosește vad_filter=True.
- Scântei: de scris mai explicit („a bright shower of orange sparks spraying out of the outlet, clearly visible”).
