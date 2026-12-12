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

| 12 dec | ✅ (test) | video4 tumbă reală, Seedance 2.5 omni 480p cu clipul furnizorului (00:30) ca video_references (58e37194) | | „@Video1 shows ONLY how this toy really moves… ignore its pink lights, dark stage” + „body VERTICAL, balancing upside down on its two front legs like a handstand” |
| 12 dec | ✅ (test) | video5 variantă familie mare care râde, text SUS (15b673ee) | Szasz: „mai mulți din familie, să râdă, text mai sus” | „TOP FIFTH of the frame shows only the wall… no faces there” + listă cu fiecare persoană și ce face când râde |
| 12 dec | ✅ (test) | video6 săritură + tumbă reale, logică strictă (cd1acf34) | Szasz: „să sară și să se dea peste cap, grijă la logică” | „SHOTS (strict cause and effect, one action at a time)” + beep → mișcare, „only AFTER it lands the whole family bursts out laughing” |
| 12 dec | ✅ (test) | video7 = video6 cu „Come on, it can't even do anything.” + săritură urmată imediat de tumbă (b043ad05) | Szasz: „să sară și să dea o tumbă, mai șocant”; video4 „era tare rău” | „WITHOUT stopping, straight out of the landing… one fast combo” + „Grandpa's jaw drops” |
| 12 dec | ✅ (test) | video8 hook stil video4 (tumba prima acțiune) + showcase prin casă (merge, laba, vorbește robotic, dansează) | Szasz: „în stilul video 4, tumba direct, ei râd, apoi showcase” | dans: motion_dance.mp4 ca video_references; „voice comes from a small speaker… no mouth, only the blue smile pulses” |
| 12 dec | ❌ | video8: tumba doar se ridica și revenea; dansul sărea în altă poziție | Szasz | cauza: tăietură de scenă în clipul de referință (30,12 s) |
| 12 dec | ✅ (test) | video9 „crazy”: 3 tumbe complete spre bunica cu popcorn + „pipi” + dans pe loc, 5 din familie (5b2d5784 + 8a3b280c) | Szasz: „mai crazy, mai amuzant, mai mulți din familie” | „back end swings UP and all the way OVER its head… comes down on the OTHER side” + „popcorn bowl flies up” |
| 12 dec | ❌ | video9: toți se uită în cameră la start; bolul se umple la loc; showcase în ALTĂ cameră; „pipi” la piciorul unui străin; pată albastră pe podea | Szasz: „ei nu se uită la robot la start” | vezi video9/analiza_v2_greseli.md |
| 12 dec | ✅ (test) | video10: hook 6 s + showcase 7 s (Szasz: hook max 6 s, showcase ~7 s) | | „From the very first frame EVERYONE is looking DOWN AT THE ROBOT… nobody ever looks at the camera” + „ONE SINGLE UNINTERRUPTED TAKE” + ultimul cadru din hook ca @Image2 pentru showcase |

## Lecții
- Seedance taie singur în mai multe cadre la acțiuni multe: scrie „ONE SINGLE UNINTERRUPTED TAKE… no close-ups, no inserts, no second angle”.
- Continuitate între clipuri: ultimul cadru din clipul anterior ca image_reference („SAME SCENE: @Image2 is the exact room, people, clothes”).
- Mereu: „everyone looks at the robot, nobody looks at the camera”.
- Format Szasz: hook max 6 s + showcase ~7 s.
- ÎNAINTE de a folosi un fragment ca video_reference: verifică tăieturile cu ffmpeg scene (select gt(scene,0.15)); o tăietură în referință strică mișcarea.
- Seedance: video_references trebuie să aibă 2–30 s (săritura de 1,65 s a fost prelungită cu ultimul cadru, tpad).
- Logica: o acțiune pe plan, fiecare mișcare după un „beep”, reacția abia după aterizare, toți se uită la robot.
- Text sus: cere în prompt ca partea de sus a cadrului să fie doar perete/tavan, fețele la mijloc.
- Mișcările reale ies corect cu Seedance + fragment din clipul furnizorului (decupat fără textul chinezesc) ca video_references.
- Produsul real face „pipi” ridicând piciorul din spate ÎN SUS ȘI ÎNAPOI (nu lateral) — scrie așa în prompt.
- Steagul SUA cerut ca obiect mic (magnet, steag în cană) nu se vede la 480p: de cerut mai mare / mai aproape de cameră.
- Whisper: toate replicile au ieșit exact (fără cuvinte în plus).
- Wan 3.0 Prime NU face poza „câine care face pipi” (3 încercări: lateral, cameră jos, cu referință de poză). Pentru hook-ul ăsta: alt model (Kling/Seedance) sau Genjutsu pe clipul furnizorului (00:46).

## Mișcările REALE (analiză cadru cu cadru, clipul furnizorului, 12 dec)
- Înainte/înapoi (00:23): merge PAS CU PAS, nu alunecă pe roți. Viraj stânga/dreapta pe loc (00:25–00:28).
- Tumbling stunt / „Lightning Flip” (00:30–00:33): îndoaie labele din față, ridică spatele până stă VERTICAL pe labele din față (ca o stare în mâini), apoi se dă peste cap înainte și aterizează pe 4 picioare. Clip de mișcare: product/aliexpress/motion_flip.mp4 (Higgsfield 178e9688).
- Frog jump (00:34–00:36): se ghemuiește și sare scurt înainte, jos.
- Side roll (00:38–00:43): se culcă pe o parte, se rostogolește lateral și se ridică.
- Whistle / mark territory (00:45–00:48): ridică un picior din spate ÎN SUS ȘI ÎNAPOI.
- Exercise (00:50–00:54): stă culcat jos cu picioarele îndoite (nu se vede clar ca flotări).
- Sing & dance (00:55–00:59): se lasă pe labele din față, dă din laba din față, se leagănă.
- Say hello: ridică o labă din față. Demo mode: le face pe rând.

## Idei noi (12 dec) — doar pe mișcări reale
1. ✅ FĂCUT (video4, Seedance 2.5 480p, 36 cr): „It's a forty dollar toy. What's it gonna do?” → tumbă dublă în stare în mâini → „Okay. I take it back.”
2. Bunica îl crede câine adevărat și îi dă un biscuit → robotul face „say hello” cu laba, apoi tumbă; bunica scapă biscuitul.
3. „POV: your little brother's new dog is better trained than yours” — câinele adevărat stă culcat, robotul face pe rând: înainte, viraj, side roll, dă laba.
4. Pisica pe canapea vs robotul care face frog jump spre ea → pisica sare de pe canapea.
5. Hook „pipi” (mark territory) lângă bradul de Crăciun, cu clipul de mișcare de la 00:45 ca video_reference (Wan a picat de 3 ori fără el).
