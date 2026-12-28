# NOTE: Lampă-cruce cu proiecție (Cross Projection Wall Lamp) — 27 dec 2026

## Produsul (furnizor Mutual Dropship, SPU G202612477425)
- Link: https://www.mutualdropship.com/product/detail/G202612477425?category_id=10
- Ce e: cruce neagră mică (~17 cm, estimat — furnizorul nu dă dimensiuni) din **plastic printat 3D** (pe pagină scrie „metal”, dar poza reală arată liniile de print → NU spunem „metal”), formă de tăviță deschisă cu pereți ridicați pe contur + un **puc-lampă rotund** în centru (touch switch, 3 trepte, încărcare USB-C, cu baterie). Se pune pe perete; lumina face pe perete un **halou cald cu umbra lui Isus cu brațele deschise**.
- Variante: **Warm White** (G202612477425-0) și **Colorful** (RGB, G202612477425-1).
- Greutate 250 g. Procesare 1–3 zile.
- Cost SUA (Shopify, 1 buc): produs **$4.93** + taxă serviciu $0.50 + transport. Transport: Economic 20–30 zile **$7.00** (total $12.43); MD-Electronic 8–12 zile **$7.71** (total ≈ $13.14); YUN-Fast 5–8 zile $9.54.
- Poze furnizor: `product/furnizor/` (multe sunt randări AI — camera luminoasă; cele reale: perete întunecat, podea, tava pe carton).
- ⚠️ Realism: efectul se vede bine doar în întuneric / seara. În video îl arătăm DOAR noaptea, cu lumina stinsă (altfel retururi).

## Poza master
- `product/master.png` = varianta A (gpt_image_2_6, 2K high, job d8cc7a26, 2 variante = 4 cr). Referințe: media 6e366244 (poza pe alb) + 5fcfdc35 (poza reală tăiată fără etichete). Identică cu poza reală (tavă printată 3D, puc rotund). B (7a504927) = unghi mai lateral, păstrată ca rezervă.
- Referință efect (doar pentru cum arată lumina pe perete): media 364f8a27 (`product/ref-perete-aprins.jpg`).

## Video1 — „Bunica și umbra de pe perete” (wan3_0_prime 480p 12 s, 15 cr, job 7fca707d)
- Hook WTF: bunica iese noaptea pe hol, vede umbra cu brațele deschise pe perete, „Lord have mercy...”, nepotul: „Grandma... it's a night light.” — „Hush.”
- Referințe: master (@Image1) + ref-perete-aprins (@Image2, doar pentru efect).

## Video2 — hook WOW + showcase (cerut de Szasz 27 dec)
- Hook 5 s (job 8ec92552, 6,25 cr) + showcase 12 s (job a2fee762, 15 cr), referințe master + ref-perete-aprins.
- Final: `video2/montaj/FINAL-video2-bubletemp.mp4` (muzică temporară Bublé). Muzica recomandată: „Hallelujah” / „O Holy Night” (Szasz trebuie să dea mp3-ul).

## Ce merge / ce nu merge
| Data | ✅/❌ | Ce a fost | Motiv | Formulare |
|---|---|---|---|---|
| 27 dec | ✅ | master A din 2 referințe reale | identic cu poza reală | `product/prompt-master.txt` |
| 27 dec | ✅ | video1: umbra lui Isus pe perete în prim-plan, cu @Image2 = poza reală aprinsă | identică cu produsul real | blocul „THE EFFECT AND WHERE IT IS (most important)” |
| 27 dec | ✅ | video1: replica bunicii + nepotului exactă (Whisper) | — | blocul SOUND cu „says ONLY” |
| 27 dec | ❌ | video1 prim-plan: crucea iese aurie-metalică (copiată din @Image2), nu neagră mat | nu e master-ul | de scris: „matte black cross, only its edges catch the light, never gold, never metallic” |
| 27 dec | ❌ | video1 ultimul plan: crucea mutată pe peretele lateral lângă bunică | continuitate | de scris: „the cross stays on the END wall behind her, far away” |

| 27 dec | ✅ | hook: degetul atinge pucul → tăietură → plan larg cu umbra uriașă, ea duce mâna la gură | WOW din produs | video2/hook.txt (2 părți, tăietură la 2,2 s) |
| 27 dec | ✅ | „It stays matte black at all times… Never gold, never metallic” | crucea a rămas neagră stinsă; aprinsă apare argintie (ca în pozele reale) | blocul THE PRODUCT din video2 |
| 27 dec | ❌ | showcase plan fetiță: umbra pe perete fără cruce | efect fără sursă | de scris „the black cross itself is clearly visible on the wall in the centre of the silhouette in EVERY shot” |
| 27 dec | ✅ | plan cuplu pe canapea sub umbră, brad + steag în cutie | frumos, real | video2/showcase.txt plan 3 |

| 28 dec | ❌ | wan3_0_prime cu video_references (reel IG, 16,6 s, 540x960) | „Something went wrong” de 2 ori | — de încercat reel tăiat ≤10 s sau fără |
| 28 dec | ✅ | unboxing ASMR de sus descris doar în text (pungă cu folie bleumarin + cruce albă, racletă, foarfecă) → perete → dormitor | stilul reel-ului Szasz (Dgxe_zVtJcY), produs identic | video3/prompt.txt (fără @Video1) |

## Direcția (Szasz, 28 dec)
- Videourile se fac ca reel-ul instagram.com/reel/Dgxe_zVtJcY: unboxing satisfying de sus + montaj pe perete + umbra noaptea, text „It's JUST a lamp👀”, muzica „Ordinary”.

## Costuri
- master: 4 cr
- video1: 15 cr
- video2: 21,25 cr
- video3 (test stil reel): 20 cr (+2 joburi picate, ar trebui returnate)
- TOTAL: 60,25 cr
