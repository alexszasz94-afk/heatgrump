# Jucărie pisici „hop” — variația caricatură președinte — NOTE

## 29 dec 2026
- Reel referință: https://www.instagram.com/reel/DgiNT97h3uK/ → `original/reel.mp4` (13 s, 1080×1920), cadre în `original/frames/`.
- **Cum e produsul real (studiat cadru cu cadru):** NU e pluș. E o minge-ou de ~12 cm din 6 segmente de plastic dur, maro, cu striații fine; jumătatea de jos crem. Pe 2 segmente din față e fața veveriței (ochi mari). Fante cu LED galben la mijloc = gura. Sus: coadă și urechi de pluș. Mecanism: mingea se deschide ca o FLOARE (6 petale cad plat pe podea, LED-uri galbene la vârful fiecărei petale), apoi se închide brusc și țopăie / sare în aer, se rostogolește.
- ❌ v1 (pluș pe bază de petale, `product/respinse/`) — greșit, nu respecta mecanismul. Szasz: „trebuie să fie în varianta închisă și cea deschisă, studiază mai bine produsul”.
- ✅ v2 cu referințele din reel (media 20c904fb închis, eeba8f83 deschis pe podea):
  - închis: `product/inchis-A.png` (job 8a5c3185), `product/inchis-B.png` (job 77bd2d15)
  - deschis: `product/deschis-A.png` (job 8b7a9014 — are nas/dinți de veveriță ⚠️), `product/deschis-B.png` (job b731575b — cel mai fidel: 6 petale, butuc central)
- Design: segmente bleumarin (costum), fața caricaturală pe cele 2 segmente din față, guler alb + cravată roșie, steag mic pe o petală, păr de pluș blond-auriu în val pe vârf. Fără text/logo.
- Cost până acum: 6 imagini gpt_image_2_6 4k ≈ 12 cr.

## Video test 1 (29 dec, Szasz: „fă un video de test”) — job da3a994e, Happy Wan 720p, 15 s, ~30 cr
- Referințe: închis B (77bd2d15) + deschis B (b731575b). Prompt: `video1/prompt.txt`. Rezultat: `video1/raw.mp4` (720×1280, cu sunet).
- QA cadre la 2 fps: ✅ unboxing din pungă pe canapea cu pisica tabby; ✅ jucăria se deschide în mână ca floarea (LED-uri la vârfuri); ✅ pisica neagră pe parchet, petalele deschise pe podea, labă pe petală; ✅ țopăie, se rostogolește, pisica o vânează lângă covor; ✅ săritura în aer după jucărie (12-13 s). Jucăria rămâne aceeași (păr blond, costum bleumarin, cravată, steag). Fără text.
- ⚠️ minore: la ~2 s se vede spatele mingii (bleumarin cu fantele LED) — normal; în cadrul cu săritura jucăria e cam sus (~60 cm), puțin exagerat.

## v3 — caricatură mai recognoscibilă (Szasz: „mi-ar plăcea să se vadă mai mult că e Trump”)
- Același mecanism (ref. v2 + cadrele din reel), doar fața: ten bronzat-portocaliu, ochi mijiți, sprâncene încruntate, buze țuguiate, obraji plini, moț blond uriaș. Tot desen animat imprimat pe plastic, fără scris.
- închis: `product/inchis-v3-A.png` (job cbc8feef), `product/inchis-v3-B.png` (job a3f034fd)
- deschis: `product/deschis-v3-A.png` (job dcbe6549), `product/deschis-v3-B.png` (job f7084144)
- Cost: +4 imagini ≈ 8 cr. Total ≈ 50 cr.

## Video 2 + 3 cu fața v3 (Szasz: „îmi place așa, fă 2 videouri”) — ❌ BLOCATE
- Video 2 (job c68cb6c0, `video2/prompt.txt`) și video 3 „tata MAGA în fotoliu” (job dab19223, `video3/prompt.txt`), referințe închis-v3-A + deschis-v3-A.
- Amândouă respinse de filtrul de siguranță Higgsfield („Content was flagged”); creditele s-au returnat (refund 2 × 30).
- Testul cu fața v2 (mai puțin recognoscibilă) a trecut. Concluzie: fața v3, prea apropiată de o persoană reală, e blocată la video. NU încercăm ocolirea filtrului.
