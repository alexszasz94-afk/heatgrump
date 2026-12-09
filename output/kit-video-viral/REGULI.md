# Reguli: ce am învățat (au prioritate peste orice)

1. **Analiză DEEP înainte de orice generare.** Tăieturile exacte, cadre la 1 fps și 4 fps (te uiți la ele!), transcrierea (vorbește cineva? când?), textul de pe ecran, descrierea și like-urile. Se scrie în `output/<produs>/ANALIZA.md`. Unealta: `tools/analiza.sh`.
2. **Fișa produsului la fiecare produs nou**, cu toate unghiurile și detaliile, pusă ca referință la FIECARE generare. Fără ea, produsul iese diferit în fiecare video.
3. **O singură generare per video.** Nu generăm nimic de două ori. Variantele de text = același clip, doar montaj nou (0 credite).
4. **Textul se pune la montaj, nu de AI.** Promptul Genjutsu începe mereu cu „REMOVE ALL ON-SCREEN TEXT AND EMOJIS”. Textul îl punem noi cu `tools/montaj.py`. Nu folosim delogo sau blur pe originale.
5. **Fiecare video = cameră nouă + personaj/animal nou** (case americane obișnuite, publicul e din SUA). Nu repetăm aceeași combinație.
6. **Genjutsu copiază și ce NU vrei din original.** Dacă originalul are hamster auriu și tu ceri unul gri, în cadrele unde se vede mai puțin (sub cupolă, de departe) redevine auriu. **Alege un personaj/animal apropiat ca aspect de cel din original**, ca să rămână același în tot clipul.
7. **Genjutsu copiază și mișcarea exact.** Dacă în original animalul stă, la noi stă, chiar dacă scrii în prompt „aleargă”. Reparația cu `video_edit` nu schimbă mișcarea. Ca să alerge: alege un viral în care se vede că aleargă, sau fă un cadru NOU de aproape, din lateral (seedance omni, ~64 credite).
8. **QA cadru cu cadru pe fiecare rezultat**, înainte să-l arăți: foaie la 2 fps pe tot clipul și zoom la 6 fps pe produs. Verifici: produsul identic cu fișa, personajul același în toate cadrele, fără text, logica scenei, formatul 1080x1920. Unealta: `tools/qa.sh`. Spui cinstit ce n-a ieșit, nu ascunzi.
9. **Branduri reale (sigle, nume de mărci) = doar teste private.** Pentru postare: brand propriu, fără logo sau nume străine, fără colaborări inventate. Fără fețe de persoane reale. Spune-i omului riscul o dată (Meta poate șterge videoul sau pagina), apoi fă cum vrea el.
10. **Spune costul înainte de generări scumpe** și costul real după fiecare lot (vezi tabelul din RETETA).
11. **Sunetul = cel original al reel-ului**, sincron, pe tot videoul (Genjutsu pune muzică proprie, noi o scoatem). Dacă cineva vorbește în clip, buzele trebuie să se miște pe vorbe: verifică.
12. **Textul pe ecran**: sus (y ≈ 0,07–0,085), să nu acopere produsul sau fața, cu 1–2 emoji. Implicit, textul exact al originalului; altfel ce cere omul.
13. **Produsul trebuie să apară așa cum îl primește clientul.** Dacă omul vrea alt aspect (altă culoare sau formă), spune-i o dată că furnizorul trebuie să aibă exact varianta aia.
14. **Nu inventa promisiuni în descrieri** (livrare, mărimi, compatibilitate). Pune-le doar dacă le confirmă omul sau furnizorul.
15. **Emoji = mereu cele de iPhone (Apple)** (regula 9 dec). `tools/montaj.py` le pune automat.
