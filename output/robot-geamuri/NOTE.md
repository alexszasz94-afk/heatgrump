# Robot de spălat geamuri — NOTE (ce merge / ce nu merge)

## ⚠️ SCHIMBARE 28 dec seara — produsul real de pe MUTUAL (mesaj MASTER/Szasz)
- Furnizor UNIC: Mutual Dropship G202504858842, varianta **CCJ-14 intelligent water spray** (pozele în `product/mutual/`, detalii în `SURSA.md`).
- Master-ul v1 (pastilă inventată) și fișa v1 au fost GREȘITE (alt design) → redenumite `product/*_v1_gresit.png`. Lotul 1 (video1-3 v1 + planuri refăcute) NU se mai folosește.
- MASTER v2: `product/master.png` (job 85539c1e, refs = poze Mutual) — corp alb cu „talie”, fereastră neagră sus cu 3 led-uri mov/roșu/portocaliu, buton negru rotund FĂRĂ text, buton mic alb, duză albastră pe stânga, cablu negru.
- FIȘA v2: `product/fisa-unghiuri.png` (job 617d8101) — față / spate cu 2 lavete rotunde / profil / pe geam cu spray din lateral + cablu de siguranță și alimentare negre / telecomandă neagră.
- Lot 2 (v2, aceleași 3 concepte, prompturi corectate cu lecțiile lotului 1): `videoN/prompt_v2.txt`, joburi f4f7345d / 61a90fb9 / 6dd72181.

## QA lot 2 (v2, produsul corect)
- ✅ În toate 3 robotul = CCJ-14 (talie, fereastră neagră cu 3 led-uri, buton negru FĂRĂ text, duză albastră, cablu negru). Spray din lateral vizibil (v2, v3). Steagul se vede în toate 3.
- video1 v2: ✅ urme de nas ca picături (fără ștampile de labe), femeia pune robotul, finalul pe canapea. ❌ planul 3 iar filmat din afară → refăcut (145db3b1, ref câine v2): ✅ cameră în casă, câinele adulmecă robotul care coboară — FOARTE BUN.
- video2 v2: ✅ toată fațada cu 2 etaje, robotul pe geamul de la etaj, soțul jos lângă scară; scara se clatină, racleta cade. ❌ minor: în planul 2 soția pune robotul pe interiorul geamului (nu pe exterior) — 2 s, acceptat.
- video3 v2: ✅ cel mai bun: prim-plan cu urma curată, telecomanda neagră, spray lateral, robotul rămâne pe geam la final. ❌ minor: amprenta copilului pare portocalie.
- Lecție: „camera INSIDE the room” în clipul mare nu ajunge când câinele e în cadru — modelul tot pune camera afară. Merge doar ca plan separat cu „the backyard is what we see through the glass, NOT the room”.
- Cost lot 2: master 2 + fișă 2 + 3 × 15 + 1 plan 5 s 6,25 ≈ **55 cr**. Total produs (lot 1 + lot 2) ≈ **119 cr**.

## Status 28 dec 2026 (lot 1, ÎNLOCUIT)
- Balance la start: 7.015,69 cr.
- Brand (neverificat ca marcă): **clearclimb** (ales; „PaneGlide” respins de mine: seamănă cu Glidey), alternative: Shinebot, PaneBot. Pagini @clearclimb.home. Cuvânt de comentariu: **SHINE**. Logo: `brand/logo.png`.
- MASTER: `product/master.png` (gpt_image_2 2K high, job 93ffc547) — pastilă albă lucioasă, 3 LED-uri roșu/albastru/verde sus, buton gri rotund la mijloc, bandă gri pe margine, buclă neagră sus cu cablu de siguranță alb, cablu de alimentare alb.
- FIȘA: `product/fisa-unghiuri.png` (job 102efa4e) — față / spate cu 2 lavete rotunde gri + orificiu vacuum + 2 duze / profil / pe geam cu rama albă. Se dă MEREU ca @Image2 lângă master @Image1.
- Furnizor: vezi `SURSA.md` (de confirmat în Mutual: spray DA/NU, ștecher US, cablu siguranță).

## Regulile de fizică pentru produsul ăsta (scrise în blocul `blocks.txt`)
- Robotul curăță DOAR fața geamului pe care stă. Murdăria trebuie să fie pe aceeași față (ex. câinele ÎNĂUNTRU lasă urme înăuntru). Corectat în video1 înainte de generare.
- Mereu: cablul de siguranță spre un punct fix ÎNĂUNTRU + cablul de alimentare la priză, vizibile, slăbite.
- Merge încet (~10 cm/s) în benzi drepte zig-zag, se întoarce la ramă, urma curată rămâne în spate.
- Când e pe EXTERIORUL geamului (etaj), de pe gazon i se vede fața (LED-uri + buton).

## Lot 1 (28 dec) — wan3_0_prime 480p, 12 s, thinking, refs master+fișă (≈15 cr/clip)
- video1 „câinele vs ușa glisantă” — job 3aa918ab
- video2 „soțul pe scară vs robotul” — job 8628efc6
- video3 „bunica + telecomanda, geam mare” — job 6939d25c

## QA lot 1 (cadru cu cadru, 2 fps + prim-planuri)
- video1 v1 (3aa918ab): ✅ femeia pune robotul, acesta rămâne lipit, LED-uri r/a/v, buton gri, cablu de siguranță + cablu la priză; finalul pe canapea e bun. ❌ planul 3 filmat DIN AFARĂ (vedem fața robotului, deci robotul ar sta pe exterior, dar câinele murdărește interiorul) → refăcut. ❌ urmele de labe arată ca niște ștampile/abțibilduri, nu ca urme reale de nas. ❌ steagul nu se vede.
  - plan 3 refăcut (040c17b3, 5 s): ✅ cameră ÎNĂUNTRU, câinele adulmecă robotul care coboară — foarte bun. ❌ tot ștampile de labe (pe sticlă, în fundal), urma curată slab vizibilă.
- video2 v1 (8628efc6): ✅ hook bun: scara se clatină, racleta cade pe iarbă, steag american pe verandă; deadpan-ul final e foarte bun. ❌ în planul 2 soțul apare în geam (e pe scară, are sens) și polenul e galben ca vopseaua. ❌ planul 3: polen galben-vopsea → refăcut.
  - plan 3 refăcut (bdbb73e1, 5 s): ✅ praf realist, robotul urcă pe exterior, soțul jos lângă scară se uită în sus. ❌ geamul pare de la parter, nu de la etaj; urma curată slab vizibilă.
- video3 v1 (6939d25c): ✅ cel mai bun. Prim-plan satisfăcător, bunica apasă telecomanda, plan lateral cu urma curată, finalul cu cuvinte încrucișate. ❌ steagul nu se vede; ❌ în ultimul plan robotul stă pe pervaz (nu pe geam) — acceptabil.
- Nu vorbește nimeni → nu a fost nevoie de Whisper. Sunetele: zumzet de motor, fără muzică (ok).

## Ce merge
- Blocul THE ROBOT + HOW IT MOVES (physics) cuvânt cu cuvânt în fiecare prompt → robotul identic cu master-ul în toate clipurile (pastilă albă, 3 LED-uri, buton gri, cabluri).
- „the robot (its front with the button and the three LEDs facing the camera and the room)” + „Camera inside the room” → fizica corectă la planul refăcut.
- Fișa ca @Image2 + cadrul cu personajul/câinele ca @Image3 la refaceri → același câine / același om.
- Bunica + telecomanda = cel mai natural concept.

## Ce nu merge
- „dog-nose smears and paw prints” → modelul desenează ștampile de labe identice. Data viitoare: „only cloudy greasy smudges, NO paw shapes at all”.
- „dusty pollen-covered” → galben ca vopseaua. Data viitoare: „thin grey dust film and dried water spots”.
- Urma curată din spatele robotului iese prea slabă la 480p → de cerut „the contrast between the clean stripe and the dirty glass is STRONG and obvious” + murdărie mai densă.
- „second-floor window” în planul refăcut (fără casa întreagă în cadru) → a ieșit geam de parter. Trebuie „the whole house façade visible, the window clearly above the porch roof”.

## Montaj
- `montaj/mont_all.py` (stil Glidey: txt_ref.py CAP 41, emoji Apple, „This Will Be” cu refrenul la 31,6 s pe prima tăietură, CTA „Comment "SHINE" if you want one! 💚” în ultimele ~2,5 s). Muzica de Crăciun nu se mai folosește după 25 dec.
- video1_FINAL: „My Lab vs. our patio door 🐶😩” → „So I got a robot to fix it 👀” → CTA. Planul 3 înlocuit cu refacerea.
- video2_FINAL: „He said he'd do the windows himself 🙄” → „So I got a robot 😂” → CTA. Planul 3 înlocuit.
- video3_FINAL: „Wait for it... 👀” → „Nana hasn't wiped a window in months 😎” → CTA.
- Caption-uri: `montaj/captions.md` + `caption_videoN.txt`. Board: `board/index.html` → https://claude.ai/artifact/HcqMy8eHBKVnNdYYJJHSJE

## Cost (28 dec)
master 2 + fișă 2 + logo 2 + 3 × Wan 3.0 Prime 480p 12 s (3 × 15) + 2 planuri refăcute 5 s (2 × 6,25) ≈ **63,5 cr**.

## Lot 3 — Problem vs Solution (28 dec, cerut de Szasz)
- Szasz: varianta CU SPRAY (mai wow) rămâne; robotul are UN SINGUR cablu din mufa de jos (în videourile vechi apăreau două) → bloc nou `blocks_pvs.txt`: „exactly ONE thin black cable… NO second cord, NO rope”. Ref: doar master-ul (fișa are 2 fire în panoul 4, nu se mai dă).
- Efect de curățare mai wow: bloc `wow.txt` (geam FOARTE murdar, nor alb de ceață vizibil din duză, murdăria se înmoaie și curge, dâră curată strălucitoare, contrast uriaș).
- Structură: HOOK 5 s „The Problem 😖” (bunicul cade cu scara) → UNBOXING de sus 4 s „Vs...” → SOLUȚIE 10 s „The Solution 😍👌” → CTA SHINE. Montaj `montaj/mont_pvs.py`.
- pvs1: bunic alb, afară pe patio, cade cu scara în tufiș; soluția pe exteriorul geamului (priză exterioară). Joburi: hook 09c5b145, unbox ada03c77, soluție 6b83da1e.
- pvs2: bunic afro-american, în casă, cade de pe scăunel pe canapea; soluția pe interior. Joburi: hook 9d698f47, unbox 806dc99d, soluție 7ae47954.
- Cost: 2 × (5+4+10 s) × 1,25 ≈ 47,5 cr.

### QA lot 3
- ✅ Hook-uri foarte bune: pvs1 bunicul cade cu scara în tufiș (spray-ul zboară pe iarbă), pvs2 cade de pe scăunel pe canapea. Steag în ambele.
- ✅ Unboxing de sus: cutie albă fără text, robotul corect, UN cablu încolăcit, telecomandă, lavete.
- ❌ Soluție v1 (6b83da1e, 7ae47954): mizeria „thick grey-brown… dried muddy rain streaks… starts to run” → a ieșit ca PAIE/fire maronii, un „halou” în jurul robotului. NU mai folosi „muddy/brown/run in streaks”.
- ✅ Soluție v2 (a0c0527a, 847812cb): „flat, uniform, matte grey-white film of dust and dried water spots… NOT brown, NOT hair, NOT straw, NOT fibers, NOT a halo” → praf realist, dâra curată arată camera/strada, spray vizibil, un singur cablu. FOLOSIT.
- FINAL: `montaj/pvs1_FINAL.mp4`, `montaj/pvs2_FINAL.mp4` (18,7 s). Board probă: `board/board2.html` → https://claude.ai/artifact/Q6tmgdU2KC8qiWfp3xhzFZ
- Cost lot 3: 47,5 + 2 soluții refăcute 25 = **72,5 cr**. Total produs ≈ 191 cr.

## Lot 3 v2 — după feedback Szasz („logică, mărime, curățare mai vizibilă, hook mai wow, spray cu logică”)
- Analiză completă: `ANALIZA_pvs_v1.md`.
- HOOK v2 (wow): pvs1 (d2b4c137) — scara alunecă de la etaj, rămâne atârnat de streașină, cade în tufiș ✅. pvs2 (67e570ce) — scaun pus pe măsuță, se răstoarnă, zboară pe canapea, reviste împrăștiate ✅ (❌ minor: murdăria de sus pe geam arată maronie).
- SOLUȚIE v3 cu cadrul din hook ca @Image2 (același loc) + bloc `blocks_pvs_v2.txt` (mărime fixă, spray pe sticla din FAȚA robotului pe direcția de mers, pată udă → ștergere, rânduri orizontale):
  - pvs1 (56eff07f): ✅ prim-planul perfect logic (spray → pată udă pe geam → robotul o șterge → se vede dormitorul). ❌ time-lapse-ul cu 2 roboți → TĂIAT; final cu bunicul și degetul mare ✅.
  - pvs2 (8c534776): ✅ prim-planul cu pata udă + picături care curg + fereastra limpede. ❌ time-lapse robot deformat + bunicul ALB la final → tăiat; final nou (27d2fdfc) cu fața din hook ca referință ✅ același bunic, aceeași cameră.
- Lecție: „time-lapse” în cadru larg → apar 2 roboți / robot deformat; nu mai folosi. Pentru persoana din final dă cadrul cu FAȚA lui ca referință.
- FINAL: `montaj/pvs1_v2_FINAL.mp4` (15,2 s), `montaj/pvs2_v2_FINAL.mp4` (17,2 s). Board probă actualizat.
- Cost v2: 2 hook-uri 12,5 + 2 soluții 25 + final 5 = 42,5 cr. Total produs ≈ 234 cr.
