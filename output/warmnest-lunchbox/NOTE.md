# WarmNest — lunchbox încălzit (început 14 dec 2026)

Reel referință: https://www.instagram.com/reels/Dg5ORq2xjs2/ — NU s-a putut descărca (Instagram cere login). Text identic cu reel-ul: de făcut când Szasz trimite MP4-ul.
Poza master: product/master.png — job 4537d260-350c-4fa9-8ac8-58eb484e73ea (gpt_image_2, design propriu: verde sage + capac crem, buton cu inel LED, tavă inox 3 compartimente).
ATENȚIE: produsul real de la furnizor trebuie să facă exact ce arată videoul (fără priză, pe baterie, cu buton). Dacă produsul real e doar pe priză/12V, refacem conceptele (nu mai merge școala).

## Cerințe Szasz (14 dec)
- Brand profesional, concepte mai bune, logo mai bun.
- Nișa copii: „copiii au mâncare caldă la școală”.
- Personaje obișnuite, NU de sală.
- 3 videouri Wan 3.0 Prime 480p, să vadă cum ies.

## Ce merge / ce nu merge
| data | ✅/❌ | ce | reacția lui Szasz | formularea din prompt |
|---|---|---|---|---|
| 14 dec | ✅ (Claude) | V1 cantina, V2 muncitor, V3 mama — Wan 480p 10 s, vocile corecte (Whisper) | în așteptare | blocul SOUND pe 3 straturi |
| 14 dec | ⚠️ | aburul iese slab la toate 3 | — | „Real soft steam rises” → data viitoare: „thick clearly visible white steam clouds rising 10 cm above the food for 3 seconds” |
| 14 dec | ❌ | V3: text fals pe cutia de cereale + al doilea lunchbox în fundal | — | să NU mai cerem cutie de cereale; „no other lunch boxes anywhere in the room” |
| 14 dec | 📌 | Szasz: produsul nostru trebuie să arate ca cel din reel-ul Dg5ORq2xjs2; concepte „de genul” reel-ului | decizie | — |
| 14 dec | 📌 | Pentru WarmNest: Seedance 2.5 la 480p (nu Wan), 9:16, audio — 10 s = 30 credite | decizie Szasz | — |

## 15 dec — PRODUSUL REAL (din reel-ul trimis de Szasz) + nișa NURSE
Reel analizat: referinta/ANALIZA.md (Gymrat, „Comment MACRO”, Poker Face).
Produs real: bază albă, capac plat gri cu clapetă laterală, afișaj digital touch negru pe colțul capacului, o tavă inox. Lunchbox-ul verde din 14 dec NU mai e valabil.
Master nurse: product/master-nurse.png — job 5dbfc280-ebd7-46d6-831b-093726cd1da5 (print pastel roz: inimioare, stetoscoape, plasturi, linie EKG).
Alternativă: product/master-steag.png — job 0dd3a2fc-5283-4339-bc99-4f2c076807ec (steag american vintage, nișa truckers).
Referință interior (tava deschisă): media 72159d58-2afc-42f7-8e31-bb8d7c84a8f4.
Video: Seedance 2.5, 480p, omni_reference, 2 × image_references, 10 s = 30 cr.
Text pe ecran (după reel): „DO NOT show this / to a Nurse… 😭🩺” → „Comment "NURSE" if / you want one! 🤩🛍️”.
| 15 dec | ✅ (Claude) | Nurse V2 coada la microunde — cel mai bun | în așteptare | — |
| 15 dec | ❌ | V1: produsul deja în căruț în hook | — | „NO lunch box in the cart” |
| 15 dec | ❌ | V3: „a bit overweight” iese slab/arătos | — | „clearly overweight, double chin” |
| 15 dec | ⚠️ | Seedance pune voce chiar dacă ceri „no voices” | — | se scoate sunetul la montaj |
| 15 dec | 📌 | Szasz: fișă cu logică la deschidere, hook magazin cu cutia pe raft + camera se întoarce, structură hook → showcase, mai complexe, texte sugestive | decizie | — |
| 15 dec | ✅ (Claude) | Fișa 4 vederi (product/fisa-nurse.png, job ead58861) + cutia (product/cutie-nurse.png, job 945422ee) ca referințe → produs consistent în toate planurile | în așteptare | „The display stays on the base when the lid is open… hinged on the LEFT” |
| 15 dec | ✅ (Claude) | 15 s hook+showcase, montaj cu text ca în reel (cap 57, cy 0.247, weight 700) + Mariah drop pe tăietură | în așteptare | montaj/mont.sh |
| 15 dec | 📌 | V1: tăietură la 4,5 s (1 s după ce camera ajunge pe raft) → showcase de la 7,0 s (montaj/cut_v1.sh) | cerut de Szasz | — |
| 15 dec | ✅ | Upscale 4K60 (ByteDance aigc) pe clipurile brute, apoi montaj la 2160x3840 (montaj/mont4k.sh) ca textul să rămână clar | cerut de Szasz | — |
Board: https://claude.ai/artifact/DPwSVvyCrpVHBGrVgkbmNF (copie în board/) — link-uri de descărcare 4K + 1080p pe Higgsfield.
