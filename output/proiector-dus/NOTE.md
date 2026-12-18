# Proiector de duș cu peisaje video + boxă (produs nou, 16 dec 2026)

## Ideea (Szasz)
Proiector video montat ÎN duș (ventuză/suport pe perete), proiectează peisaje animate de vară (Ibiza, plajă) pe peretele opus + muzică Bluetooth. Țintă: producție + transport ≤ $40, vânzare $89.

## Concept v1 (gpt_image_2_6, 2k, high)
- product/concept_produs_v1.png — capsulă albă etanșă, cap rotativ cu lentilă, boxă în față, 3 butoane, ventuză cu click.
- product/concept_in_dus_v1.png — duș american, proiectorul sus în colț, plajă la apus pe faianța opusă.

## Ce merge / ce nu merge
- Merge: produsul arată credibil, iar scena din duș are efectul „wow”.
- Nu merge: în scenă proiectorul are alt design (spot pe braț), nu cel din poza produsului. La scenă trebuie folosită poza master ca referință.
- Atenție: imaginea proiectată iese prea perfectă (ca un tablou). În videouri trebuie să arate ca un proiector real: puțin moale, cu fugile de faianță vizibile.
- Produsul seamănă puțin cu o cameră de supraveghere; capul ar trebui făcut mai „proiector” (lentilă mai mică, mai lată).

## Riscuri tehnice (de spus furnizorului)
Căldură într-o carcasă etanșă (are nevoie de ventilator cu labirint), lentila se aburește (geam anti-fog sau încălzit), alimentare doar pe baterie/USB-C, fără priză în duș, umbra omului pe imagine (montaj sus, proiectare în jos în diagonală).

## Regula de realism pentru acest produs (16 dec, Szasz)
Videourile pot avea „wow” în plus, dar ce se vede trebuie să fie măcar 60% real.
- Concept v2 (product/concept_in_dus_v2.png) e corect ca montaj: proiectorul e pe peretele lateral, iar imaginea cade pe peretele din spate, cu raza vizibilă în abur. E „100% wow”, adică prea mult: imaginea acoperă tot peretele și e prea luminoasă.
- Versiunea de 60% pentru videouri: baie cu lumina stinsă, imaginea pe 1/2–2/3 din peretele din spate, fugile faianței vizibile, raza în abur (asta e reală și spectaculoasă), culori vii, dar nu „neon”.
- Ce NU arătăm: imagine pe tot peretele, imagine clară cu lumina aprinsă, imagine pe sticlă transparentă, video perfect ca la televizor.

## Design v2 (16 dec) — 4 butoane separate (pornire, Bluetooth, play/pause, scenă)
- product/design_v2_A.png și design_v2_B.png: pietricică/ou crem cu bandă verde-salvie, capul cu lentila rotativ, boxă cu inel de volum, ventuză cu pârghie. Au ieșit direct ca fișe cu toate unghiurile.
- Problema „cine face duș cu lumina stinsă”: am adăugat lumina Glow de jos (dublă apăsare pe Pornire). Pe pagină scriem cinstit „Best in low light”. Publicul țintă: dușul de seară, de relaxare („everything shower”, self-care), nu dușul grăbit de dimineață.

## Design v3 negru (16 dec) — nano_banana_3, thinking_level high, 2k
- product/negru_A.png (dom de sticlă fumurie complet) și negru_B.png (capul cu lentila încastrat în dom).
- Merge: 5 butoane exacte cu iconițele corecte (pornire, Bluetooth, play/pause, valuri, bec), lumina Glow de dedesubt, inelul gunmetal, ventuza cu pârghie. Arată premium.
- Atenție: lentila mare cu inel de lumină tot amintește puțin de o cameră; la poza master se poate face lentila mai lată/ovală.
- nano_banana_3 cu thinking high respectă mult mai bine numărul de butoane și iconițele decât gpt_image_2_6.

## ALES: design negru B (16 dec) — MASTER
- product/MASTER.png (job 4ec69bf6-a9af-49b9-84ad-4cad26aba732): capul se rotește, întors ~30° spre dreapta. E referința pentru TOATE videourile (image_references).
- product/FISA_UNGHIURI.png (job f23fba7b-56d9-4f73-969a-76f667a718d9): față, cap rotit stânga/dreapta, înclinat în sus, spate cu ventuza, dedesubt cu Glow + USB-C.
- Regula lui Szasz: capul TREBUIE să fie rotativ (stânga-dreapta + sus-jos), ca să muți proiecția unde vrei. În videouri arătăm mâna care rotește capul și imaginea care se mută pe perete.

## Poze în folosire (16 dec) — in-folosire/, nano_banana_3 high, ref MASTER
- 01–06 = varianta realistă (imaginea ~1/3 din perete), 07–11 = varianta „wow” (2/3 din perete, lumina se revarsă pe tot dușul).
- Cele mai tari: 07 recif (tot dușul devine subacvatic), 08 cascada Bali (apa de la duș se aliniază cu cascada), 09 cer înstelat pe TAVAN (capul înclinat în sus — arată de ce e rotativ).
- 02 (mâna rotește capul) și 03 (degetul pe Bluetooth, inelul albastru) sunt bune pentru planurile de detaliu din video.
- Atenție: designul se păstrează bine din MASTER; la 06 și 11 unghiul razei e puțin ciudat (iese aproape paralel cu peretele) — în videouri scriem clar „beam crosses the shower diagonally”.
- Pentru videouri ținta e între 01 și 07: imaginea pe ~1/2–2/3 din perete (regula de 60%).

## Poze în folosire v2 (16 dec) — in-folosire-v2/ (cerința lui Szasz: lentila spre perete, proiecție pe TOT peretele, mult mai realist)
- Prompturile sunt în in-folosire-v2/requests.json. Ce a rezolvat problema:
  1. Blocul GEOMETRY: camera e în afara ușii și se uită la peretele din spate; proiectorul e pe peretele STÂNG, aproape de cameră, cu capul ROTIT ca lentila să privească peretele din spate (nu spre cameră); raza pornește din lentilă și trece în diagonală.
  2. Blocul REALISM: „real unedited iPhone photo… lived-in bathroom”, șampoane în nișă, burete, picături pe ușă, prosop/covoraș; lumină de proiector pe faianță cu fugile vizibile.
- Rezultat: toate 6 au lentila spre perete și proiecția pe tot peretele din spate. Obiectul negru de lângă proiector din unele poze e REFLEXIA lui în panoul de sticlă (normal), nu un al doilea aparat.
- Acest bloc GEOMETRY + REALISM se folosește de acum în toate prompturile video.

## v3/v4 (16 dec) — oameni în fața proiecției: NU merge cu AI-ul de imagini
- Raza corectă (abia vizibilă, colorată) merge când scrii „NO white spotlight cone… faint multicolored rays fading within half a meter”.
- Mărimea: „15 cm tall, a little bigger than a soda can, two stacked subway tiles tall” → iese corect.
- Oamenii în fața peretelui proiectat: AI-ul pune umbre duble/greșite și întoarce lentila spre cameră. Szasz: „umbra n-are cum să fie dacă nu sunt în fața proiectorului”.
- Soluția testată: POV (filmezi tu din duș, privind peretele), fără oameni în rază; proiectorul în colț, lângă peretele din spate. Test nano_banana_3 vs gpt_image_2_6 în in-folosire-v5/.
- Rezultat v5 (POV): mult mai coerent, fără umbre greșite. nano_banana_3 = mai realist (lumină pe faianță, fugi vizibile); gpt_image_2_6 = mai colorat/„wow”, dar arată mai AI.
- Greșeala mea în promptul v5: am pus proiectorul „lângă colțul peretelui din spate” — de acolo ar lovi peretele aproape paralel și n-ar umple peretele. Corect: proiectorul pe peretele lateral, APROAPE DE INTRARE (lângă cameră), deci în POV se vede doar la marginea din stânga, iar lentila e întoarsă spre peretele din spate.

## v6 (16 dec) — REZOLVAT: poziția proiectorului spre perete
- Problema: niciun model nu nimerea orientarea (Szasz: „poziția spre perete nu o nimerește niciunul”). Cauza: dacă lentila e spre peretele din spate și filmăm de la intrare, lentila NU se vede, dar modelele vor mereu s-o arate.
- Soluția: o poză de REFERINȚĂ DE POZIȚIE, product/REF_cap_intors_spre_perete.png (job 83ffcb74-285b-4a1d-ba0a-eb604b64594c): proiectorul pe faianță, văzut din spate-lateral, capul întors, lentila ascunsă, lumina cade în față pe faianță.
- În scene: image_references = MASTER + REF poziție, iar în prompt: „EXACTLY like the second reference image, in EXACTLY that pose… LENS IS NOT VISIBLE”. Rezultat in-folosire-v6/: corect la ambele.
- De acum: pentru orice unghi al proiectorului facem ÎNTÂI referința de poziție, apoi scena (și la video).

## v7 (18 dec) — „să se vadă în tot dușul”: proiecție în COLȚ
- Truc real: proiectorul ochește colțul din dreapta-spate → o singură imagine se întinde pe 2 pereți (spate + dreapta), se îndoaie în colț; aburul, apa și podeaua iau culorile.
- Rezultat: 02_recif_colt = cea mai bună (2 pereți + podea, poziția corectă, lentila ascunsă); 03_aurora_colt = bună; 01_plaja_colt = mai slabă (imaginea e doar o bandă la mijloc, se vede tocul ușii).
- Realism (cinstit): un proiector de ~200 lumeni cu lentilă normală NU umple 2 pereți + podeaua atât de luminos; asta e nivelul „wow” din reclamă. În realitate: imagine mare pe colț, ~1/2–2/3 din asta, cu lumina stinsă. Dacă vrem să fie mai aproape, lentila trebuie să fie wide-angle (short-throw) — de cerut furnizorului.

## video2 = concept v2 (18 dec) ✅
- Seedance 2.5 480p, 14 s, un singur prompt cu 10 planuri (rețeta RedRitual): a mers din prima, după ce am scos umerii goi (NSFW).
- Montaj: montaj/video2-montaj.mp4 — 1080x1920, txt_original.py (cap 48, cy 0.27): „The problem 🚿” 0,3–2,95 → „vs...” 3–8,45 → „The solution 😳” din 8,5 s; Mariah drop 53,4 s pe „vs...” (muzica pornește de la 50,4 s), volum 0,55, sunetul original 0,8.
- Caption: montaj/caption_video2.txt. Analiza: video2/analiza_v2.md.

## video3 = montaj final (18 dec) ✅ — montaj/video3-montaj.mp4 (21,5 s)
Structură (inspirat de RedRitual: hook WTF + produs + showcase la final):
- 0–5 s HOOK nou (video3/hook_copil.mp4, job 7c79b024): băiat de 8 ani în pijama cu dinozauri deschide ușa băii, dușul gol e junglă. Voce: Whisper aude „...jungle in the bathroom!” (începutul neclar) → subtitrare pe ecran cu replica întreagă.
- 5–10,7 s: din video2 (3–8,67 s): unboxing, ventuză, click, rotire cap, întrerupător. Fără muzică, doar sunete.
- 10,7–14,5 s: din video2 (9,17–13 s): apasă butonul la 11,5 s → cascada Bali.
- 14,5–21,5 s SHOWCASE (video3/showcase.mp4, job d01efa39): butonul cu valuri: Bali → recif → Santorini, ea în halat lângă perete cu fața luminată, larg de la ușă cu steag american.
- MUZICA „din boxă”: Mariah pornește EXACT la apăsare (11,55 s, de la 53,35 s = drop-ul). Primele 1,6 s: mono, highpass 300 + lowpass 4500 + ecou de baie = sună ca din difuzorul mic din duș; de la 13,05 s se deschide plin (highpass 120, ecou ușor). Sunetul original scade la 0,25 după apăsare. alimiter la final.
- Texte (txt_original.py, cap 48, cy 0.27): „My son walked into|the bathroom... 👀” → „"Mom, why is there a|JUNGLE in the bathroom?!" 😭” → „Here's what I installed 👀” → „Bali mode: ON 🔥” → „12 worlds. 1 button. 😳” → „Comment BALI for the link 🔥”.
- Caption: montaj/caption_video3.txt. Cost lot: hook 15 + showcase 21 = ~36 cr.

## video4 = montaj cu hook rechin + showcase wow (18 dec) ✅ — montaj/video4-montaj.mp4 (18,2 s)
- Szasz: „textul trebuie să rămână la fel tot videoul” → UN singur text pe tot clipul: „POV: you put a projector|IN your shower 😳” (cap 48, cy 0.20).
- HOOK video4/hook_rechin.mp4 (job f732a289): bărbat în halat deschide ușa dușului, rechinul înoată spre el pe colț, sare înapoi, „NOPE!” (Whisper: „Nope” ✅). Tăiat 2,65–3,9 s: rechinul IEȘEA din perete în 3D (imposibil la proiecție). Vocea „NOPE” pusă cu 0,3 s înaintea imaginii (J-cut) ca să nu se piardă.
- SHOWCASE video4/showcase_wow.mp4 (job 62db749a): butonul cu valuri (corect pe rândul de butoane!) → aurora pe colț → galaxie → balenă uriașă prin colț → mâna înclină capul și galaxia urcă pe tavan. Tăiat Saturn (arăta desenat, 4,15–4,7 s).
- Mijlocul: același unboxing/montaj/pornire din video2. Muzica din boxă la 8,35 s.
- Lecție: la prompturi cu „ceva vine spre cameră” scrie „stays flat on the wall, never comes out of the wall”.

## video5 + video6 (18 dec) — baie spa nouă, hook de magazin, problem vs solution
- Baie nouă (Szasz: „baia trebuie să fie mai drăguță”): video5/ref_baie_spa.png (job 6b19445e) — duș spa, marmură deschisă, negru mat, bancă tec, eucalipt, mobilier stejar, oglindă rotundă, steag american înrămat. Referință în TOATE clipurile noi.
- HOOK MAGAZIN video5/hook_magazin.mp4 (job cf23a078): blondă citește cutia neagră la raft, „Wait, it plays Bali in the shower?” (Whisper ✅ perfect), prietena își duce mâna la gură.
- PROBLEM vs SOLUTION video5/problem_solution.mp4 (job a2ce53db): unboxing → ventuză → click + rotire cap → întrerupător → cascada pe colț → ea lângă perete. Planul „problema” din el e slab.
- Respinse de filtru (prompt): proiector + prelungitor în băltoacă + scântei (e3fdc71b) și scântei la priză (4c211235). ⇒ NU scrie scântei/priză/electric lângă apă.
- Problema refăcută: video5/problema_abur.mp4 (job 0e889516): proiector alb de sufragerie pe blat, aburit, ea îl atinge, se stinge. Folosit doar prim-planul (planul larg arăta imaginea prea bine).
- SHOWCASE video5/showcase_spa.mp4 (job 1621c741): aurora → galaxie → balenă → tavan înstelat, în baia spa. Degetul tot pe lateral, nu pe butoane (mic).
- Montaje: montaj/video5-magazin.mp4 (20,2 s, text constant „Found this at the store|and HAD to try it 😳”) și montaj/video6-problem-solution.mp4 (17,2 s, „The problem 🚿” → „vs...” → „The solution 😳” ca la RedRitual). Muzica din boxă la apăsare în ambele.

## 18 dec — B-roll-uri refolosibile + showcase v2
- Szasz: „dacă facem 3 b-roll-uri bune e de ajuns să le tot folosim” → broll/README.md.
- Showcase v2 (job a96f365c, broll/broll2_showcase.mp4): 3 planuri lungi — pisică-de-mare, apus auriu de jos, aurora + ea în halat. Mai frumos decât v1. Defecte: la apus imaginea urcă și pe tavan; ea stă spre mijloc, nu lângă perete.
- Montajele video5-magazin (22,1 s) și video6-problem-solution (19,1 s) refăcute cu showcase v2.

## 18 dec — 3 B-roll-uri finale (broll/BROLL1-3) ✅
- 3 showcase-uri „apropiere lentă + 3D” (Szasz: „asta cu zoomul pe showcase îmi place, mai ales dacă arată un pic 3D”): un singur plan de 8 s, mers lent fără zoom, paralaxă cu eucalipt/sticlă/apă în prim-plan, proiecția pe colț „ca o fereastră”. Recif, aurora, apus. Fără oameni.
- Fiecare B-roll = unboxing+pornire (comun) + un showcase, cu muzica deja pusă. Vezi broll/README.md.
- Exagerare acceptată: imaginea curge și pe podea.
- 18 dec (2): Szasz: „la un b-roll 3 scene cu zoom, animate” → 6 scene noi (5 s, 90 cr) + cele 3 vechi = BROLL_A/B/C (19,2 s fiecare), vezi broll/README.md. Prompt comun: „THE PROJECTED SCENE IS A LIVE MOVING VIDEO, clearly animated the whole time” + mers lent cu paralaxă.

## Reguli noi (18 dec, Szasz)
- Muzica: ANOTR ft. 54 Ultra – „Talk To You” (youtube.com/watch?v=ajUMhpotf8k). YouTube cere „sign in to confirm you're not a bot” din cloud → trebuie mp3-ul de la Szasz.
- Showcase: MAX 1,5 s per scenă; B-roll rapid (broll/RAPID_*).
- De acum: planuri mai de aproape CU PERSONAJUL ÎN DUȘ, fără NSFW. Cum: costum de baie întreg închis (ca la RedRitual) sau cadru doar de la umeri în sus/profil, abur, persoana lângă peretele cu proiectorul (în afara razei); NU „bare skin”, NU spate gol mare, NU halat dat jos în cadru. Seedance a respins „bare wet shoulders” (job 693d9dc2).
- Muzica nouă: heatgrump-studio/music/yt/anotr-talk-to-you.mp3 (de la Szasz). Drop-uri: 14,75 s și 131,0 s (principalul, după pauza 73–112 s). În RAPID_*: build-up 129,8 s „din difuzor” la apăsare, drop la deschiderea plină.

## 18 dec — TEST B-roll cu personaj în duș ✅ (broll/TEST_personaj23.mp4, 10,3 s)
- Personaj 23 (feae8cac) ca image_reference, costum de baie negru întreg cu bretele late și decolteu închis, cadre de la umeri în sus/profil → NU a fost respins (job 9074c2a1).
- 3 planuri: profil sub duș cu reciful și țestoasa (lumina se unduiește pe față) · peste umăr spre aurora · întinde mâna spre meduze.
- Realism: imaginea cade și pe ea (e în rază) dar umbra ei pe perete lipsește. Apa de la duș abia se vede → data viitoare „water clearly pouring over her head and shoulders”.

## 18 dec — 3 B-roll-uri cu personaje (broll/PERSONAJ_1-3) ✅
- Prompt: blocul WATER („rainfall ON the whole time, water CLEARLY pours over her head, face and shoulders, streams down wet hair, drops glowing in projection colors”) → fața și părul ude se văd; apa curge vizibil din para de duș. Încă nu pică perfect „pe ea” la toate planurile.
- p08 cu costum cu bretele respins după generare; refăcut cu p33 în rash guard cu mânecă lungă → OK. De acum: rash guard sau costum închis + cadre de la umeri.
- Realism: imaginea cade pe ea (e în rază); la galaxie (p05) apare și umbra ei pe perete — corect.
- 18 dec FULL_1-3: tăieturi (sursă → secunde): p33 unboxing 0–8,9 (apăsare 8,7), scene 9,7–11 / 11,1–12,4 / 12,5–13,9 / 13,9–15; p23 0–5,9 (5,6), 6,2–7,7 / 9,6–11,1 / 12–13,5 / 13,9–15; p05 0–6,9 (6,6), 8–9,5 / 10,4–11,9 / 12–13 / 13,2–14,7. Seedance face unboxing-ul mai lung decât cere promptul (6–9 s) → se accelerează la montaj.
