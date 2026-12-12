# NOTE: Jucărie de pluș pentru câini în formă de joint (RAW)

## Produsul
- Jucărie de pluș cu scârțâit, ~30 cm, formă de con rulat: corp pluș verde-oliv/gri cu aspect de foiță încrețită, bandă neagră, capăt cu paiete ROȘII (jarul), filtru alb-crem cu „RAW” portocaliu (așa vine de pe AliExpress — Szasz, 12 dec).
- Master fără text: job 8e30fc4f (product/master-a.png). **Master cu RAW (cel folosit): job f032dd63** (product/master-raw.png).
- Reel de referință: https://www.instagram.com/reel/DFiwu3FTlf9/ (referinte_reels/ref.mp4). 10 s, tăieturi la 1,37 / 3,23 / 7,07 / 8,87 s. Text: “The perfect dog toy doesn't exsi..” 😭🐶 sus, apoi „Link In Bio 😎” jos. Planuri: jucăria în mână (scoasă din folie) → câinele (French bulldog) aleargă cu ea → stă culcat cu ea în gură → de sus, cu ea între labe.

## Decizii Szasz
- 12 dec: model video **Happy Wan** (happy_wan, 720p, 9:16, audio), prompturi mai bune; hook-uri cu reacții amuzante ale oamenilor.
- 12 dec: muzica = Boombastic (montaj/boombastic.mp3).
- 12 dec: din capătul roșu iese un fir subțire de fum, doar ca efect vizual (îl ținem în hook, nu pe prim-planurile cu produsul).
- 12 dec: logo-ul RAW rămâne pe filtru (ca produsul real). Risc: RAW = marcă reală de foițe → posibilă reclamație pe Meta/TikTok.

## Costuri
- Master: 3 × gpt_image_2 2K = 21 cr (7 cr/buc! data viitoare gpt_image_2_6 = 2 cr).
- Happy Wan 15 s 720p = 30 cr.

## Ce merge / ce nu merge
| Data | ✅/❌ | Ce a fost | Motiv Szasz | Formulare |
|---|---|---|---|---|
| 12 dec | ✅ | master identic cu produsul, din cadrul reel-ului | | „THE PRODUCT, exactly: … red sequin ember cap … cream-white felt filter tip” |
| 12 dec | ✅ | video1 bunica (Happy Wan, job 5701c72a): planuri exacte, voce exactă, produs identic | (aștept Szasz) | prompt în video1/analiza_v1.md + blocurile din prompts/common.txt |
| 12 dec | ⚠️ | fum „thin, soft, faint wisp” | iese aproape invizibil | data viitoare: „clearly visible thin ribbon of smoke” |
| 12 dec | ✅/⚠️ | video2 curier (job 4112ba08): voce exactă, câine bun; curierul prea „model”, fum fără sursă în planul 2 | (aștept Szasz) | descrie omul „ordinary, slightly overweight, tired” |

## Fișiere finale
- video1/FINAL-bunica-v1.mp4 + caption_video1.txt
- video2/FINAL-curier-v1.mp4 + caption_video2.txt
- Text: montaj/text_top.png (txt_ig_classic.py, top 306, pitch 66, lățime 812) + montaj/text_linkinbio.png (top 1516, lățime 495) — aliniate peste reel-ul original.

## Total lot 12 dec: 81 cr (3 imagini × 7 + 2 videouri × 30)

## Verificare punct cu punct (§2b, 12 dec) — ce a lipsit din prompturile video1/video2
- Interdicții: lipseau explicit „no other brand logos, no extra fingers, no blur/grain”. Le adaug de acum.
- Oamenii: la curier n-am scris „ordinary, not a model” → a ieșit prea frumos. De acum scriu și corpul și imperfecțiunile.
- Fizica: fumul trebuie legat de sursă („only from the red tip, never floating where the toy is not in frame”).
- Mâini: în planul 3 am scris ce face fiecare mână → a ieșit corect. Păstrez.
- Testele noi de concept: întâi la 480p (regula 12 dec).

- 12 dec (decizia finală Szasz): videouri cu **Wan 3.0 Prime 480p** (wan3_0_prime, 9:16, audio, enable_thinking true, doar image_references) ≈ 1,25 cr/s. Înlocuiește Happy Wan.

## 12 dec — refacere pe Seedance 2.5 480p (cerut de Szasz: „refă ideile mai bine cu seedance 2.5 480p”)
| 12 dec | ✅ | Seedance 2.5 480p (45 cr/15 s): mult mai realist decât Happy Wan, curierul om obișnuit | | „an ordinary, slightly overweight American guy with a tired face” |
| 12 dec | ❌ | fum „clearly visible thin ribbon … ONLY from the red sequin tip” | nici Seedance, nici Happy Wan nu-l fac | de încercat: plan separat 4 s cu fumul + jucăria în prim-plan |
| 12 dec | ⚠️ | Seedance a adăugat „What's that?” după replică | — | tăiat la montaj; „says ONLY these words” nu e suficient |
| 12 dec | ✅ | text coborât pe piept când e prim-plan pe față | | montaj/text_top_low.png |
- Fișiere: video3/FINAL-bunica-seedance.mp4, video4/FINAL-curier-seedance.mp4. Script montaj: montaj/monteaza.py.
- Total lot Seedance: 90 cr. Total produs până acum: 171 cr.

## 12 dec — video5 masa de Crăciun (ideea lui Szasz + scaunul gol, Seedance 2.5 480p)
| 12 dec | ✅ | câinele sare pe scaunul gol de lângă bunic, stă ca invitat | | „hops onto the EMPTY chair right next to grandpa… sits upright like a dinner guest” + „NEVER on the table” |
| 12 dec | ❌ | câinele „struts past behind grandpa's chair” | a mers pe masă, uriaș | nu mai scrie „behind the chair” fără „on the floor” |
| 12 dec | ✅ | fumul s-a văzut la masă (seara, lumânări) | | fumul iese mai bine seara, pe fundal închis |
| 12 dec | ❌ | Seedance schimbă replica lungă | „never been in a bowl” | replica luată din alt clip la montaj; data viitoare replică scurtă |
| 12 dec | ❌ | „from above … toy across its front paws” | jucăria a ieșit pe capul câinelui | de evitat cadrul de sus cu câini mari |
- Cost video5: 90 cr. Total produs: 261 cr.
| 12 dec | ✅ | replica refăcută separat (5 s) cu un cadru din clipul bun ca image_reference | | „every word clearly articulated with matching lip movements” + „says ONLY these exact words, from 0.4 s to 3.6 s” |
| 12 dec | ✅ | muzica intră pe punctul culminant (Boombastic 78,30 s → „Mr. Boom-boom-boom-bastic”) pe apariția câinelui, liniște sub replică | cerut de Szasz | |
- Cost refacere: 30 cr (2 × 15). Total produs: 291 cr.
