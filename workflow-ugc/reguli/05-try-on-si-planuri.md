# Try-on, demo și planuri din reel (refăcute 1:1)

## Try-on de haine (rețeta care a dat rezultate „perfecte”)
1. **Driver:** reelul de referință, cu mișcarea și planurile. Îl folosești cu Genjutsu `hf_mult_motion_control` la 720p (~70 cr pentru 10 s).
2. **Persoana:**
   - urci poza, faci upscale la 4K și o salvezi ca JPG sub 10 MB;
   - dacă poza are bordură, o tai înainte.
3. **Camera (decorul):**
   - imagine nouă cu GPT Image 2.6 la 4K (~12 cr);
   - un cadru din driver îl folosești DOAR ca ghid de cameră: poziție, unghi, scară;
   - casă reală, nu showroom, cu fereastra mereu în aceeași parte;
   - în prompt: „iPhone 16 Pro”, fără text.
4. **Promptul video:**
   - Referințele: @Video1 = mișcarea, @Image1 = persoana, @Image2 = camera, @Image3 = produsul.
   - Timpii fiecărui plan îi scrii la sutime.
   - Paragrafele vin în ordinea asta: mișcare → detalii dificile (șnururi, mâini) → persoana (păr, unghii, bijuterii, ținută) → produsul → camera → LIGHT → realism și fără text.
5. **Perechi:** fiecare persoană primește altă cameră și altă culoare de produs. Ținuta și accesoriile le alegi ca să nu se bată cu produsul.
6. **Post:**
   - tai planurile stricate;
   - lipești planurile reparate;
   - faci grade (corecția de culoare) pe fiecare plan;
   - montajul are ~9 s.

## Reguli de prompt (ce a mers)
- **Produsul pe nume.** Scrii explicit fiecare detaliu, de exemplu „TALL STAND-UP COLLAR + TWO ROWS OF ROUND COVERED BUTTONS + flap pockets”.
  - NU scrie „nothing on the front”: AI-ul șterge și detaliile bune.
- În fiecare clip: „The very same [product], not a similar one… only [culoare]”.
- **Încadrare:** „whole head, face and hair fully in frame, space above her head”, „camera further back”.
- **Părul:** îl descrii exact din poză și adaugi „never copy the hair of @Video1”.
  - Părul drept: „pin-straight, NOT wavy”.
  - Părul ondulat: îl scrii aproape drept, altfel ies bucle mari.
- **Accesorii:** repeți culoarea și pe obiect. Altfel ies în altă culoare (de exemplu șapca).
- **Mâinile:** „hands open and EMPTY” când nu trebuie să țină nimic.

## Greșeli și cum le repari
| Problemă | Fix |
|---|---|
| Un plan stricat (umeraș lungit, cap tăiat, plan sărit) | Genjutsu doar pe span-ul cu probleme (~28 cr), apoi îl lipești. |
| Obiecte în mâini unde nu trebuie | Tai planul la primul cadru cu problema. E gratuit. |
| Lumina feței vine din driver, nu din cameră | Paragraful LIGHT + „ignore the light of…” |
| ID-uri media vechi dau 404 | Urci din nou fișierele locale. |

## Planuri refăcute 1:1 după un reel (ex. atelier: schiță → tăiere → mașina de cusut)
- **Varianta ieftină:**
  1. Editezi fiecare cadru-cheie cu GPT Image 2.6 edit (~2 cr pe cadru), punând produsul tău în locul celui din reel.
  2. Faci image-to-video pe fiecare plan.
  3. Lipești ~1 s din fiecare.
- **Kling video-edit** (~12 cr / 4 s):
  - schimbă bine obiectele și scoate textul;
  - NU schimbă un model existent de material (de exemplu pătratele nu devin romburi).
- **Genjutsu replace_object:** înlocuiește produsul din reel, pornind de la o singură imagine de referință.
- Verifici ecusoanele false inventate pe obiecte și le scoți cu ffmpeg `delogo`.

## Demo cu produsul (clipuri care merg)
- **Demo în casă:**
  - produsul pe blat, mâini reale care îl folosesc, momentul „wow”;
  - în fundal o casă reală: brad, copii, meci la TV;
  - audio doar cu sunete de casă.
- **POV unboxing** de cadou: persoana întâi, pe canapea.
- **„Același shot, alt decor”** pentru variante.
- **Corecturi precise la regenerare:**
  - camera la nivelul produsului;
  - obiectele sunt acolo de la început, nu apar din nimic.
- **Holograme / lumini:** cere explicit „fully THREE-DIMENSIONAL… real volume and depth… NOT a flat drawing, NOT a line outline”.

## Cadru de început + cadru de final (10 dec, căni stivuibile, APROBAT de QA)
- Când video-ul NUMĂRĂ obiecte (4 căni puse pe rând, 3 cadouri etc.), Seedance 2.0 adaugă obiecte în plus (5 căni, cap dublat) — 3 eșecuri la rând.
- (ÎNLOCUIT 10 dec de Szasz: fără start/end frame, doar image_references + prompt.) Inițial: Seedance 2.5 `omni_reference` cu `start_image` (scena goală) + `end_image` (scena finală corectă, făcută cu GPT Image ca edit al start-ului + fișa produsului) + fișa ca `image_references`. Promptul spune „starts EXACTLY on the start frame and ends EXACTLY on the end frame” și numără după fiecare pas („the rack now holds 2 mugs”).
- Produsele din mai multe bucăți: fișa trebuie să arate și vederea „exploded” (bucățile cu spațiu între ele), ca fiecare bucată să aibă doar partea ei de desen.
- Camerele: tack-sharp, fără blur, fără grain (regula lui Szasz).

## Lecții Szasz (10 dec 2026) — try-on de costum de ski dintr-o bucată
- **Analiza de sens ÎNAINTE de prompt:** fiecare plan trebuie să aibă logică reală (cine filmează, de unde, de ce face gestul). Se scrie lista „ce n-are sens / ce nu e natural” și se corectează în prompt.
- **Costumul dintr-o bucată se îmbracă STÂND pe bancă/pat:** picioarele pe rând, apoi se ridică și îl trage peste șolduri; NU sărind într-un picior în picioare.
- **Al doilea personaj ajută** (ține mâneca, strânge corsetul), nu stă doar să privească.
- **Fișa produsului ca referință separată** (@Image cu fișa completă față+spate) + descriere pozitivă a FIECĂRUI detaliu (gluga cu blăniță, umplutura matlasată care își păstrează volumul, fără șnur în față) + „never deflates, never melts”.
- **Lumina:** fereastră mare + lumină caldă din tavan, „never dim”; afară soare de prânz, fără apus portocaliu.
