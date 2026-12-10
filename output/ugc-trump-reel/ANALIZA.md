# Analiza reel 1 — instagram.com/reel/DgtGQpWJd_C (10 dec 2026)

- 10,3 s · 1080x1920 · 60 fps · O SINGURĂ PRIZĂ, fără tăieturi (ffmpeg scene > 0,22 = 0 tăieturi)
- Cameră FIXĂ pe trepied, frontal, la nivelul blatului. Bucătărie albă reală: faianță metro albă, rafturi de lemn,
  ghirlandă de brad cu luminițe, espressor inox, borcane cu cafea, blat de marmură albă, fereastră în stânga.
- Produs: set de 4 căni ceramice stivuibile pe un suport negru de sârmă; stivuite formează un personaj întreg
  (de jos în sus: picioare → corp/costum cu curea → piept/guler → cap cu căciulă).
- Acțiune: o mână intră din stânga și pune câte o cană pe suport, de jos în sus (0,5 · 2,5 · 4,5 · 7,0 s aprox.);
  la final personajul complet stă singur ~1,5 s. Wow = momentul în care se completează figura.
- Text ars: „OMG DON'T send this to A GRINCH lover 😂🎄” (sus, alb, font TikTok) — îl scoatem, punem textul nostru.
- Ideea lui Szasz: ACELAȘI reel, dar cănile formează Trump în loc de Grinch.

# Plan (metoda din workflow-ugc/, cu Seedance 2.0)
1. Poza master a setului de căni (gpt_image_2 2K high, 7 cr).
2. Test video: seedance_2_0, 10 s, 480p fast (10 cr) → dacă e ok, 720p std (45 cr).

# Reel 2 — instagram.com/reel/Dgv1302hlqo: NU s-a putut descărca (Instagram rate-limit) → Szasz îl pune în inbox/.

# Reel 3 — instagram.com/reel/Dgt1r8QNQMo (12,8 s, o priză, cameră fixă)
- Același produs (căni stivuibile Grinch), bucătărie cu blat de lemn, steag american mic în stânga, coroniță de brad.
- 0–3 s „The idea 😩”: pe suport stă o păpușă de pluș; o mână îi dă jos căciula, alt deget face „nu-nu”.
- 3–5,5 s „Vs...”: mâna aduce prima cană (picioarele) și o pune jos.
- 5,5–12,8 s „The result...😭😍”: celelalte 3 căni, figura completă la final.
- Structura idea → vs → result = cea mai bună pentru noi (problem → solution).

# Generări (10 dec, doar pentru amuzament — nu se postează)
- fisa-cani.png — gpt_image_2 2K, job 9a42fc77-cd1e-4874-a442-70a4291b35c6 (4 căni caricatură, se leagă într-o figură)
- bucatarie-start.png — job 597082f6-252e-41f0-96fb-0c083b256316 (bucătărie americană, suport gol, steag)
- logo-v1/v2.png — „Commander in Coffee”, jobs 9bfb6693 / 1c8bd1ce
- test video seedance_2_0 std 720p 10 s, job f8b3ba20-3745-41a9-89e1-178fa61b525e (45 cr). Seedance 2.0 = mereu 720p (Szasz).

## Rezultate test (10 dec)
- test-720p.mp4 (f8b3ba20), test-720p-v2.mp4 (e85eab92), test-720p-v3.mp4 (603ed5d1): TOATE 3 PICĂ — Seedance 2.0 adaugă o a 5-a cană
  și dublează capul (nu ține numărătoarea într-un clip lung cu 4 acțiuni repetate), chiar cu start frame cu 4 căni înșirate.
- fisa-cani-v2a.png (d2ec4441) = fișa CORECTĂ (fiecare cană doar felia ei). fisa-cani.png veche = greșită (capul pe 2 căni).
- start-4cani.png (2cafcb22) = bucătărie cu 4 căni înșirate + suport gol.
- LECȚIE: acțiuni repetate numărate (4 obiecte) → clipuri scurte separate, câte o acțiune, înlănțuite cu start_image = ultimul cadru.
- test-s25.mp4 — seedance_2_5 omni_reference 720p 10 s, start 4792a42f + end 218e28e8 + fișa d2ec4441, job 0f3f9077-7980-4777-a242-a3d2d6155a00 (70 cr): OK — 4 căni, un cap, figura se leagă.

## Hook store reveal + montaj (10 dec)
- magazin-descoperit-v2.png (eea191be) = raft realist (1 stivă demo sus + cutii identice + etichete preț); magazin-acoperit-v2.png (1d71301e) = pânză doar peste stiva demo.
- hook-v1.mp4 — seedance_2_5 omni_reference 5 s 720p, job c7569f71-5b71-4044-85a2-170012a31366 (35 cr). Tăietură la 2,29 s. Text fals pe capacul cutiilor în partea 2 → scos cu crop (600x1066 sus, scalat la 720x1280).
- montaj/FINAL-cani-trump.mp4 (15,1 s): hook (audio propriu) + test-s25 cu muzica reel-ului original; texte TikTok Sans 600 + emoji Apple:
  „3, 2, 1... 👀” → „Walmart x MAGA?! 😳🇺🇸” → „Wait for the hair... 😭” → „I NEED this 😂☕”. DOAR PENTRU AMUZAMENT, nu se postează (colaborare inventată).
- Hook v2 (ideea lui Szasz): angajată de magazin dezvelește raftul la „3, 2, 1, let's see what comes out!”. magazin-acoperit-tot.png (fe5d9b18); hook-angajata.mp4 = seedance_2_5 6 s 720p, job bbb7e3f7-8c1b-4fac-94dc-0fc103c2cb6b (42 cr), tăietură la 3,125 s. Vesta are un mic emblem/ecuson inventat (AI) — de știut.
- montaj/FINAL-cani-trump-v2.mp4 (16,1 s): hook v2 + căni, „All I Want for Christmas” cu drop-ul pe tăietura la 6,04 s, texte 3,2,1 👀 / Walmart x MAGA?! (sus, 0.07) / Wait for the hair 😭 / I NEED this 😂☕.
- Hook v3: hook-angajata-v2.mp4, job ba3ee6aa-d78a-4d9b-b259-3b43928adf8f (42 cr). Prima versiune (bbb7e3f7) spunea cuvinte fără sens (Whisper: „Sen R E Rome kangaroo”) → regenerat cu blocul SOUND pe 3 straturi din heatgrump-studio (fiecare cuvânt pe secunda lui). Whisper acum: „Three, two, one. Let's see what comes out.” Vesta fără logo.
- montaj/FINAL-cani-trump-v3.mp4 (16,1 s): text ca în reel-ul original (TikTok Sans 600, alb, contur negru gros, 2 rânduri, sus): „OMG DON’T send this to / A TRUMP lover 😂🇺🇸” pe tot videoul; All I Want for Christmas cu drop pe 6,04 s.
- LECȚIE: după fiecare hook cu voce → Whisper (faster-whisper, audio decodat cu ffmpeg în wav) și compari cuvintele înainte de montaj.
- test-s25-ref.mp4 — căni DOAR cu image_references (bucătărie 4792a42f, fișa d2ec4441, stiva 218e28e8), fără start/end frame, job 855d4817-8098-4f71-8a47-a2b39b8456cc (70 cr): OK, 4 căni, un cap.
- montaj/FINAL-cani-trump-v4.mp4 (16,1 s): hook3 + căni noi + All I Want; text identic cu originalul (workflow-ugc/scripturi/txt_original.py: TikTok Sans Weight 600 / Width 104, contur 5 px@1080 + umbră, cy 0.215, cap 53). BUG vechi: txt_tiktok.py seta axa greșită (opsz în loc de Weight) → text Light.
