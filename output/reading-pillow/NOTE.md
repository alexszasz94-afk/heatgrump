# Pernă-fotoliu pentru pat — NOTE (ce merge / ce nu merge)

## Status 24 dec
- Reel referință descărcat (`original/reel.mp4`) + `ANALIZA.md`.
- Higgsfield balance: 8.367 cr.
- Aștept alegerea unghiului (1 gameri / 2 binge-watch / 3 bed office). Implicit: GAMERI.
- Lampa NU e în produsul original → nu o arătăm (sau doar dacă furnizorul are variantă cu lampă/LED).
- Nume verificate rapid: „Respawn” e deja folosit (Respawn Entertainment, scaune Respawn) → evităm. GameNest / PlayPillow: nimic găsit.

## Decizie Szasz 24 dec
- Fără lampă. Țintă: FEMEI 35–60 ani (deștept: răsfăț pentru ea / soțul care i-o fură / cadou pentru mama).
- Culori master v1: catifea roz-prăfuit + pluș crem reiat (`product/master-v1.png`, job d38c41c9). Suportul de pahar e pe brațul STÂNG al celui care stă (dreapta în poză).
- Nume brand propus: „Sunday Throne” (neverificat ca marcă). Evitat „Nest” (există Nestl, Peace Nest).
- Video1 (hook „soțul mi-a furat perna” – „It's mine now.”), wan3_0_prime 480p 15 s ≈ 19 cr, job af589d41.

## Ce merge
## Ce nu merge

## Decizii Szasz 24 dec (continuare)
- **Culoarea = GRI** (e în stoc): pluș gri-deschis reiat sus + catifea gri-mediu pe laterale. Master: `product/master-gri.png` (job 921aa6fd). Roz-ul (master-v1) NU se mai folosește.
- **Video cu HAPPY WAN la 720p** (Szasz, 24 dec; `happy_wan`, 720p, 9:16, audio, image_references = master gri). 15 s = 30 cr (480p = 15 cr). Wan 3.0 Prime nu se mai folosește pentru produsul ăsta.
- Unghi nou: **durere de spate și gât, femei 45–60** (video2).

## Video1 (roz, wan3_0_prime, job af589d41) – QA
- ✅ Produsul identic cu master-ul în toate planurile; suportul de pahar pe brațul corect; cana intră și stă dreaptă; buzunarul + cartea merg; soțul și soția = oameni obișnuiți; bradul, camera americană.
- ✅ Whisper: „It's mine now.” – exact replica.
- ❌ Doza de suc NU stă în suport în primul plan (e pe noptieră) → în v-gri am scris „plain, no label” (de urmărit).
- ❌ Cartea are text inventat pe copertă (de tăiat / acceptat, e mic).
- ❌ Steagul american nu se vede.
- Wan 3.0 Prime a stat ~40 min în coadă (Ajunul Crăciunului).

## Video2 – durere gât/spate (happy_wan)
- 480p (job 81590cdc, 15 cr): ❌ trepiedul cu telefonul vizibil în cadru (am scris „phone on a tripod”) → NU mai scrie „tripod” în plan; scrie „static camera… never visible” + „NO tripod, NO phone, NO camera visible”. ❌ pernele nu alunecau → „Clearly visible: the top two pillows slip sideways and fall flat… back bends into a C-shape”. ❌ fundal încețoșat în prim-planuri → „deep focus, background as sharp as the subject”.
- 720p (job 50334812, 30 cr): ✅ toate 3 rezolvate, produs identic, cana în suport, cartea în buzunar, steag pe comodă. FINAL: `montaj/video2_FINAL.mp4`, text „My neck after 20 minutes / of reading in bed... 😩” (txt_original CAP 60, cy 0.185), Mariah de la 48,4 s.

## Video1-gri – soțul fură perna (happy_wan)
- 480p (job e94031cb): ✅ doza stă în suport, „It's mine now.” (Whisper). ❌ la 0–3 s TV-ul „vorbește” cuvinte inteligibile → „very faint indistinct TV sound with no intelligible words”. Refăcut 720p: job 0e13eec7.
- 720p (job 0e13eec7, 30 cr): ✅ steagul pliat în cutie pe comodă, doza în suport, „It's mine now.”. ❌ TV-ul tot „vorbește” la 0–3,4 s → coborât la 0,15 în montaj. ❌ ultimul plan (12,5–15 s): cana dispare și apare un al doilea suport gol pe brațul cu buzunarul → am lipit ultimul plan din varianta 480p (corect). FINAL: `montaj/video1_FINAL.mp4`, text „Bought this for MYSELF... / he had other plans 🙄😂”.
- Lecție: rândul de text max ~26 caractere la CAP 60, altfel iese din cadru.

## Cheltuieli 24 dec
master roz 2 + master gri 2 + video1 Wan3 19 + 2× happy_wan 480p 30 + 2× happy_wan 720p 60 ≈ **113 cr**.

## 24 dec — Szasz: „hook clar + showcase clar, text mai mic, ca la salopetă”
- STRUCTURA nouă: 2 clipuri Happy Wan 720p separate = HOOK 5 s (2 părți, tăietură la 2,2 s, WTF) + SHOWCASE 10 s (pune perna → se așază → mângâie brațul → cana în suport → obiect în buzunar → reacție). 30 cr/video. Aceleași blocuri PEOPLE/PLACE cuvânt cu cuvânt în ambele prompturi.
- TEXT ca la salopetă (rodeo v12, `montaj-happywan/r12a.png`): `txt_original.py 1080 1920 out.png 0.1063 33 700 "un singur rând" "emoji"` — un rând, mic, sus; DOAR la început, pe tot videoul. Montaj: `montaj/mont.sh`.
- video3 „turnul de perne” (hook 0811b31f + showcase 752ca145): ✅ turnul de 6 perne se dărâmă, cartea pe față = WTF bun; showcase complet. Text „Reading in bed after 50 be like 😩😂”, Bublé drop pe tăietura de la 5 s.
- video4 „He said he'd just try it” (hook beca9d64 „Get your own.” ✅ Whisper + showcase fffa1b6c): ✅. Showcase-ul avea vorbe inventate („put it in the fridge”) → sunet original oprit pe showcase. Mariah drop la 5 s.
- video1/video2 refăcute cu textul nou („Bought this for MYSELF 🙄😂”, „My neck after 20 min of reading 😩”).
- Cost lot: 4 clipuri = 60 cr. Total zi ≈ 173 cr.
