# Organizarea: un chat pe produs + notițe cu ce merge și ce nu

## Chaturile
- **Un chat principal** de organizare. Acolo arăți produsele noi, alegi nișa și pornești câte un chat pentru fiecare produs.
- **Un chat separat pentru fiecare produs.** El se ocupă de tot: poza master, hook-uri, video-uri, montaj, caption-uri și lecții.
  - Când îl pornești, îi dai toate regulile: folderul ăsta, plus tot ce ai zis despre produs.
- **Un folder pe Desktop pentru fiecare produs**, cu subfolderele:
  - `product\` pentru poza master;
  - `prompts\`;
  - `referinte_reels\`;
  - `video1\`, `video2\`…;
  - `final\` pentru 4K, cu caption-urile.

## Notițele (cea mai importantă regulă)
Ai o pagină de notițe pentru fiecare produs: un board, un document sau un fișier `NOTE.md` în folderul produsului. Pe ea ții o secțiune **„Ce merge / ce nu merge”**.
- La fiecare „e bine” scrii: ✅ ce a fost, de ce a mers și **formularea exactă din prompt** care a mers. Data viitoare o folosești la fel.
- La fiecare „nu e bine” scrii: ❌ ce a fost, motivul userului și formularea care a stricat. Ce a fost respins nu se mai repetă niciodată.
- **Înainte de fiecare prompt nou, Claude recitește notițele.**
- Lecțiile care merg la orice produs le adaugi și în `reguli/` din folderul ăsta.
- Pe pagină mai ții:
  - fișierele finale;
  - costurile, numărate din `transactions`;
  - joburile Higgsfield ale variantelor aprobate.

## Livrarea fiecărui video
- Video-urile nu se pot reda în chat. Claude:
  - salvează finalul în folderul produsului;
  - îl arată selectat în Explorer (`explorer /select,"cale"`);
  - trimite în chat o imagine cu cadrele (contact sheet).
- **Caption-ul îl pune mereu direct în chat**, într-un bloc ușor de copiat, și îl salvează și în `caption_*.txt`. Caption-ul conține:
  - textul principal;
  - 2 variante pentru split test;
  - link-ul magazinului;
  - hashtaguri.
- Raportează sincer ce a ieșit bine și ce defecte a văzut, plus cât a costat.

## Bugetul
- Spui costul înainte de fiecare generare și aștepți „da”.
- Ce costă de obicei:
  - poză master: 2 cr;
  - un video de 12 s: 84 cr;
  - refacerea unui plan: 28 cr;
  - upscale 4K60: ~18–25 cr.
- Un video final costă de obicei 100–250 cr, cu refaceri cu tot.
