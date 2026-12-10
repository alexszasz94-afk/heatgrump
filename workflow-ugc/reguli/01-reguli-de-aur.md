# Reguli de aur (la fiecare pas)

1. **Niciun credit fără brief, referință, prompt clar și cost spus.**
   - Estimezi costul și aștepți „da”.
   - Testele le faci la 720p.
   - Upscale-ul îl faci doar pe varianta aprobată.
2. **Produsul arată identic în fiecare shot.**
   - Faci întâi poza master.
   - Toate shot-urile pornesc de la ea.
   - Detaliile produsului le scrii pe nume în fiecare prompt, de exemplu: „the very same product, not a similar one”.
3. **Ideea e a utilizatorului.** Analiza referinței vine înaintea promptului. Ținuta, povestea și unghiurile nu le schimbi din proprie inițiativă.
4. **Realism de iPhone, nu de reclamă.** Detaliile sunt în `03-realism.md`.
5. **Fast-paced.**
   - O tăietură la ~1–1,5 s.
   - Unghi nou și neobișnuit la fiecare tăietură.
   - Zero timp mort: tai exact când începe emoția și treci mai departe imediat ce gestul s-a terminat.
6. **Fără text sau logo fals.** AI-ul inventează ecusoane și scris, de exemplu „SUNCK” sau „UNS” pe o mașină de cusut. Le verifici și le scoți: ffmpeg `delogo` sau crop.
7. **Mărcile reale apar exact ca în realitate.** De exemplu, The North Face Nuptse are logo-ul doar pe piept, în stânga.
8. **Verifici cadru cu cadru înainte să arăți.** Te uiți la mâini, față, text, logo și produs.
9. **Maximum 2 încercări cu aceeași metodă.** Dacă nu merge, schimbi metoda sau rescrii promptul.
10. **Un shot = un job.** Refaci doar shot-ul greșit, nu tot video-ul.
11. **Promptul câștigător și lecțiile se salvează** în `exemple/` și `reguli/`.
