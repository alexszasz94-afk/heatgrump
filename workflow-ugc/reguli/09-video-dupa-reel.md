# Rețeta de video care merge (Seedance, un singur clip descris în text)

Asta e metoda la care am ajuns după multe încercări, pe 4 produse. **Nu o scurta și nu o înlocui cu metode „mai deștepte”:** fiecare abatere a costat credite.

## Rețeta de bază
1. **Referința:** un reel care a mers. Măsori tăieturile cu ffmpeg și notezi cadru cu cadru: unghiul, acțiunea, durata, textul, sunetul.
2. **UN clip Seedance 2.5, 720p, 9:16, cu audio, 10–15 s** (7 cr/s: 12 s = 84 cr, 15 s = 105 cr). Tot video-ul îl descrii în text, cu planurile și timpii exacți.
3. **Referința de imagine e DOAR poza produsului** (master-ul sau o poză reală).
   - Fără cadre generate și fără video de referință: Seedance copiază ambalajul sau produsul concurenței din video.
   - Fără crop-uri de textură: le copiază subiectul, iar un crop a fost blocat ca NSFW.
   - Fără avatar generat.
4. **Oamenii îi descrii doar în text.** Persoană obișnuită, fără machiaj perfect, nu pozează. Avatarele GPT „perfecte” au fost respinse („arata foarte ai si nerealist”). Dacă ai poza unei persoane reale, îi descrii doar stilul (tatuaje, piercing-uri, păr), nu fața.
5. **Structura promptului**, în ordinea asta:
   - planurile cu timpi;
   - blocul THE PRODUCT, scris la fel peste tot;
   - cum arată efectul sau funcția (ex. „HOW THE PUFF LOOKS”);
   - PEOPLE;
   - PLACE;
   - LIGHT;
   - REALISM;
   - SOUND.
6. **Verifici tot video-ul cadru cu cadru** (vezi mai jos) înainte să-l arăți.
7. **Un plan respins = refaci DOAR acel plan**, ca un clip separat de 4 s (28 cr), și îl lipești în montaj.

## Ce trebuie să fie separat, nu în clipul mare
Într-un clip de 12 s cu 6 acțiuni, Seedance pierde detaliile. Momentele-cheie le faci **mereu ca clipuri separate de 4 s**, cu promptul aprobat:
- **Unboxing-ul.** Rețeta aprobată: mâna stângă ține cutia culcată; mâna dreaptă trage tava de plastic în lateral, ca pe un sertar; ia un produs; scoate capacul dintr-o mișcare. Camera e la 45° de la colțul mesei.
- **Transformarea sau efectul produsului.** Exemple: desenul care se umflă, hologramă, try-on.
- **Primul prim-plan pe produs pus sau folosit.**

## Reguli de prompt (din greșeli)
- **Nu scurta niciodată un prompt care a mers.** Când l-am scurtat și am scos blocul cu produsul, unboxing-ul s-a stricat: tava ieșea singură și produsele se schimbau. Folosește-l cuvânt cu cuvânt și schimbă doar ce trebuie.
- **Detaliile mici ale produsului le repeți la fiecare apariție.** Altfel dispar (ex. „ribbed cap on every marker”).
- **Un obiect care se deschide e un singur obiect solid.** Exemplu: „cap off in one move reveals a conical tip”. Altfel se deformează.
- **Transformarea se vede doar dacă o ceri:** „first frame: completely flat… the WHOLE coloured area rises evenly up to the outline”. Altfel pornește deja transformat sau se umflă doar o margine.
- **Efectele vin din produs:**
  - efectul (lumina, proiecția) pornește din produs și ajunge unde se uită subiectul, **în fiecare plan**;
  - fără fascicul de lanternă: pe produs pui doar un LED mic aprins și o ceață fină de lumină până la efect;
  - culoarea luminii o scrii explicit, de exemplu „glows BLUE, never green”.
- **Hologramele:** „fully THREE-DIMENSIONAL, real volume, glowing from inside, NOT a flat drawing, NOT a line outline”.
- **Produsul se pune corect.** De exemplu: „buckled around the neck”, nu „slipped over the head like a ring”.
- **Prim-planuri pentru produse mici (bijuterii):** mai multe macro-uri în care produsul umple cadrul și designul se citește, plus planuri de ~0,5–1 s. Cadrele largi au fost respinse: „nu se văd detaliile”.
- **Persoana și decorul arată nișa ta, nu nișa reelului copiat.** La Viking: cabană de lemn, lumânări, lână, blană. Altfel copiezi estetica concurenței, de exemplu goth.
- **Simbolurile se descriu exact.** „Mjölnir” a ieșit cruce. Scrie „short T-shaped hammer, NOT a cross”, sau renunță la el.
- **Lumea e reală:**
  - branduri și magazine reale, scrise corect;
  - SUA pentru publicul american (userul: „USA, not Italian”);
  - fără personaje cu drepturi de autor (Grinch etc.), care pot bloca jobul. Folosești personaje originale.
- **Animale:** exact câte trebuie, mari în cadru, fără oameni în plus. Fiecare face acțiunea lui („each dog chases HIS OWN squirrel”).

## Verificarea întregului video (obligatorie)
- Extragi cadre la 4 fps și faci prim-planuri pe detalii.
- Le compari unul lângă altul cu pozele reale ale produsului: **față și spate**.
  - La try-on dai și poza din spate ca referință. Altfel spatele iese inventat, de exemplu un șiret de corset devine o curea.
- Verifici plan cu plan:
  - fiecare detaliu al produsului;
  - mâinile (5 degete);
  - fața, părul, unghiile;
  - textul și logo-urile;
  - obiectele care apar sau dispar;
  - culoarea efectelor.
- Scrii ce ai găsit în `analiza_vN.md` lângă video și abia apoi îl arăți.
- **Găsești singur defectele.** Userul nu trebuie să ți le arate: „tu trebuie sa iti dai seama”.

## Când userul dă feedback
- Dacă un cuvânt e neclar (ex. „unboxing”), **întrebi la ce plan se referă** înainte să cheltui credite.
- Dacă zice „nu e bun” fără motiv, analizezi singur de ce. Spui ce crezi că e greșit și propui fix-ul.
- **Dacă ideile noi sunt respinse de mai multe ori, revii la formatele dovedite** care au fost aprobate. Userul: „fa ceva ce am mai facut si e dovedit”.

## Efectul trebuie să aibă sens fizic (Szasz, 11 dec, zgarda cu veveriță)
- Un efect proiectat de produs stă acolo unde îl poate pune produsul: veverița din zgardă e mereu pe podea la 0,4–1 m în fața pieptului câinelui și se mișcă odată cu el. Scrie un bloc „THE X AND WHERE IT IS (most important)” cu distanța și ce NU face (nu urcă, nu fuge departe, nu ajunge în spatele lui).
- Analizează competitorul cadru cu cadru (6 fps + zoom) ca să vezi exact distanța, mărimea și lumina efectului înainte de prompt.
- Efectele luminoase se văd mult mai bine seara (lămpi calde, podea închisă lucioasă cu reflexie), nu ziua.
- (11 dec, zgarda) Test comparativ: video DINTR-O BUCATĂ (12 s, 5 planuri) cu reel-ul competitorului ca `video_references` (tăiat textul, scos sunetul) + master ca `image_references` a ieșit mult mai bine decât 4 clipuri separate: același câine și aceeași cameră peste tot, efectul identic ca realism. Clipurile scurte cu referința video copiază câinele/rasa competitorului; în clipul lung cu 5 planuri descrise nu l-a copiat. Pandantivul se vede doar dacă are bloc propriu „THE PENDANT (most important, check every frame)” + un prim-plan pe el.
