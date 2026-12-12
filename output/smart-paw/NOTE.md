# NOTE: Smart Paw (câine-robot cu telecomandă)

## Produsul (din AliExpress 1005013643565945, citit cu Apify 12 dec)
- Titlu furnizor: „Smart AI RC Robot Dog Voice Control Programmable Stunt Robot Dog Cool Light Music Dance Auto Demo Electronic Pet Gift For Kids”. Brand furnizor: BAANFU, model D903.
- Cum arată: câine-robot pe 4 picioare, 25 × 15 × 10 cm, 0,65 kg; carcasă albă lucioasă, burtă și dungă pe spate gri închis; picioare de jos negre, terminate cu ROȚI mici negre (nu labe); capace rotunde portocalii la încheieturi cu „07”; fața = ecran pătrat negru cu un zâmbet/ochi albastru luminos; 2 urechi gri mici. Telecomandă albă ovală cu butoane gri, LED roșu sus.
- Ce face (din pagina și clipul furnizorului): mers înainte/înapoi, viraje, rostogolire laterală, salt mortal („lightning flip”), flotări/„exercise”, dans pe muzică, „say hello” (dă laba), „mark territory” (ridică piciorul ca la pipi), comenzi vocale, mod de programare, demo automat, lumini la ochi. Baterie Li 3,7 V 1200 mAh.
- Variante: gri (D903 Grey 1B, singura disponibilă) și roz (în clipul furnizorului, nu e de vânzare acum).
- Preț furnizor: 15,29 $ (preț nou-client), altfel ~29 $; transport SUA 1,99 $, 8–16 zile.
- ⚠️ Risc furnizor: stoc 4 bucăți, magazin deschis 13 oct 2026, 7 recenzii, 342 vândute. De găsit un al doilea furnizor înainte de reclame.
- Fișiere: `product/aliexpress/` (img1–8 = galeria, video.mp4 = clipul furnizorului 75 s, item.json = datele brute).
- Higgsfield: ref7 (fundal alb) b2acb27b, ref4 (prim-plan față) 5eafa34d, ref1 (cu telecomanda) e95fc156. Master: job fca39df8-fd18-41f0-b6ba-b48e70f0446d (product/master.png, gpt_image_2 2K, fundal gri, cu telecomanda) — fidel: roți, capace 07 portocalii, ecran cu zâmbet albastru.

## Atenție la video
- Produsul real trebuie să facă exact ce arată videoul: NU arătăm alergare rapidă, sărituri înalte sau urcat scări. Se mișcă pe roți, lent, pe podea netedă. Flip-ul și rostogolirea există.
- Fără „Unitree”, „Boston Dynamics” sau alte branduri reale.

## Ce merge / ce nu merge
| Data | ✅/❌ | Ce a fost | Motiv Szasz | Formulare |
|---|---|---|---|---|
| 12 dec | ✅ (test) | video2 câine adevărat vs robot (b1d88545) | | play-bow + „Buddy, be nice!”, „robot's back reaches only up to the golden retriever's elbows” |
| 12 dec | ✅ (test) | video3 unboxing copil (c0de2667) | | cutie maro „no printing”, apasă telecomanda → „screen face lights up with the glowing blue smile line” |
| 12 dec | ❌ | video1 bunic: „lifts ONE back leg high to the side” | Wan nu face poza, iese doar mers | — |
| 12 dec | ❌ | refacere plan picior lateral, cameră jos (5a7d7f47) | piciorul ascuns după pantof | — |
| 12 dec | ❌ | refacere cu referință de poză din clipul furnizorului (pose_pee.png, 63ebc5fe, job 01c303ed) „exactly the pose of @Image2 … ignore its pink color” | robotul doar se lasă pe spate, piciorul nu se vede; bunicul apare în blugi | — |
| 12 dec | ✅ (test) | video1 montat fără momentul „pipi”: text „Grandpa wasn't ready for / the new family member 😭🎄” | | Wham Last Christmas |

## Lecții
- Produsul real face „pipi” ridicând piciorul din spate ÎN SUS ȘI ÎNAPOI (nu lateral) — scrie așa în prompt.
- Steagul SUA cerut ca obiect mic (magnet, steag în cană) nu se vede la 480p: de cerut mai mare / mai aproape de cameră.
- Whisper: toate replicile au ieșit exact (fără cuvinte în plus).
- Wan 3.0 Prime NU face poza „câine care face pipi” (3 încercări: lateral, cameră jos, cu referință de poză). Pentru hook-ul ăsta: alt model (Kling/Seedance) sau Genjutsu pe clipul furnizorului (00:46).
