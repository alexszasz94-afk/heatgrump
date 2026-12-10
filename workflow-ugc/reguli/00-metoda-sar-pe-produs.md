# Metoda: cum sari pe un produs (de la reel viral la poza master)

Așa lucrăm noi: nu inventăm produse. Luăm un produs care **a mers deja** și îl ducem într-o **nișă dovedită**, cu un design nou. În cercetare asta se numește „produs dovedit + nișă dovedită”.

## Pasul 1. Găsești produsul
- Faci research pe un cont separat („burner”) de Instagram sau TikTok, folosit doar pentru asta. Pe el te uiți doar la reels și TikTok-uri cu produse.
- Semnele bune:
  - multe vizualizări;
  - **multe comentarii de tip „unde îl cumpăr?” / „link?”**, adică un raport mare comentarii / like-uri;
  - concurența crește repede: apar multe video-uri noi cu același produs.
- Când îl găsești, îi trimiți lui Claude link-ul reelului și link-ul magazinului. Claude:
  - citește pagina produsului: cum funcționează, oferta, prețul, bundle-urile, întrebările frecvente;
  - descarcă reelurile și le analizează cadru cu cadru (vezi `sabloane/analiza-reel.md`).
- **Verifică dovada:** un cont cu puțini urmăritori și reeluri de ieri nu e încă o dovadă. Uită-te la vizualizări și la comentariile cu cerere.

## Pasul 2. Alegi nișa (varianta ta)
1. Îi ceri lui Claude **20 de nișe cu putere de cumpărare** pentru același produs, cu varianta de design pentru fiecare.
2. **Filtrul cel mai important: cine ar folosi sau purta DE FAPT produsul?**
   - Exemplu, brățările pentru cozi: produsul cere o coadă împletită. Rămân doar nișele care poartă cozi zilnic: box braids, Viking, festival, cheer, equestrian.
   - Nișele care doar „ar putea plăcea estetica” cad.
3. Treci nișele rămase prin cele 4 ingrediente din `08-strategie-viral.md`.
4. Alegi 1, apoi testezi.
5. **Lecție plătită:** am ales întâi western/cowgirl pentru brățările de cozi. După 3 poze respinse s-a văzut că o brățară metalică de tip piercing pe coadă „nu are sens” pentru cowgirls. Am trecut pe **Viking**, unde bijuteriile metalice în păr sunt naturale.
   - Regula: alege nișa în care produsul e **nativ**, nu doar posibil.
6. Designul îl validezi pe Amazon:
   - Claude caută ce designuri similare se vând deja („X bought in past month”).
   - Apoi joacă rolul clientului ideal ca să alegi.
   - Ofere puține variante, doar pe cele mai iubite.

## Pasul 3. Brandul și oferta
- **Nu copia niciodată numele, logo-ul sau pozele magazinului original.** Copiezi doar mecanismul și structura ofertei.
- Numele de brand îl alegi tu. Claude îți dă idei.
- Oferta copiază structura care merge:
  - 1 bucată;
  - „Most popular”: 2 bucăți + cadou gratis;
  - add-on-uri (Shipping Protection, Priority Processing);
  - garanție de returnare.
- **Verifică furnizorul:** produsul real trebuie să facă exact ce arată video-ul. Dacă în video produsul face ceva ce cel real nu face, video-ul minte și vei avea retururi.

## Pasul 4. Poza master a produsului
- **Doar produsul, pe fundal simplu** (gri deschis sau alb), fără persoană și fără decor. Userul a respins o poză cu decor de fermă: „nu vreau fundal… doar poza cu produsul”.
- GPT Image 2.6, 2K, high: ~2 cr pe poză. Spui costul și aștepți „da”.
- Faci 2 variante de design odată (A și B), ca să alegi.
- Arăți produsul din unghiul care explică mecanismul. De exemplu, brățara întoarsă ca să se vadă tubul, pinul și bilele.
- Poza aleasă devine **singura referință** pentru toate video-urile. În fiecare prompt descrii designul cu aceleași cuvinte, de exemplu: „two facing ravens + valknut + Urnes beast knotwork + twisted wire edges + 2 polished balls”.
- Șablonul e în `sabloane/prompt-poza-produs.txt`.

## Pasul 5. Primul video
- Primul video e **reelul viral al produsului, refăcut cu varianta ta**. Păstrezi structura, unghiurile, ritmul și textul hook-ului. Schimbi nișa, persoana și decorul.
- Rețeta e în `09-video-dupa-reel.md`.
- Apoi faci variații de hook: Problem vs Solution, WTF, 3-2-1, selfie. Detalii în `04-hook.md`.

## Pasul 6. Organizarea
- Un chat separat pentru fiecare produs, cu pagina lui de notițe. Vezi `10-organizare.md`.
