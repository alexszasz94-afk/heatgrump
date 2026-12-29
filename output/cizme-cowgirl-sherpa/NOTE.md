# Cizme cowgirl cu blană sherpa (brand: snugspur) — NOTE (ce merge / ce nu merge)

## Status 29 dec 2026
- Reel de referință FB descărcat direct: linkul `share/r/...` cere login, dar `https://www.facebook.com/reel/<id>` a mers cu yt-dlp. Analiza: `ANALIZA.md`. Muzica lui = „Choosin' Texas” (avem `heatgrump-studio/music/country/choosin-texas.mp3`, „She's from Texas” la 43,0 s).
- Sursa: Szasz: „nu trebe prin Mutual”, „văd eu după de unde îi dau fulfill” → `SURSA.md`.
- Brand **snugspur**, cuvânt **SPUR** (`brand/BRAND.md`). Master job aff1a048 (✅ identic cu cizma din reel), cutie job fc6e3063, logo job 4238c48c.
- Bloc produs: `product/BLOC-PRODUS.txt`. Cereri: `product/req-lot1.json`, `req-lot2.json`, `req-lot2b.json`.
- Model: Happy Wan 720p, 15 s, doar image_references (master; + cutia unde apare), ~30 cr/video.

## Videouri (finale în `montaj/videoN_FINAL.mp4`, montaj `montaj/mont.py`)
1. POV „if a cowgirl boot and a slipper had a baby” (stilul reel-ului) — job c8cf11be ✅ 12,3 s.
2. Store reveal „Wait… what?!” — magazin refăcut separat (job 6ad98811, 7 s) + acasă/zăpadă din job e69ed696 ✅ 13,9 s. Whisper ✅ „Wait, what?”.
3. Problem / Vs / Solution — plan 1 refăcut separat (job 0132ea73, 4 s, cizme subțiri de piele clar vizibile) + restul din job 310141d9 ✅ 12,8 s.
4. „Don't show this to your sister…” fără Crăciun — job 9681d710 ✅ 12,7 s. Whisper ✅ „No way!”.
5. „The perfect gift for her doesn't exi…” fără Crăciun — job 2d22f755 ✅ 13,3 s. Whisper ✅ „Oh, these are so soft.”
- Variante de rezervă (cu brad de Crăciun): `video4/raw_xmas.mp4` (b631805a), `video5/raw_xmas.mp4` (dd4e20a3); video 3 fără decorațiuni: `video3/raw_v2.mp4` (963327ce) — NEFOLOSIT: în planul 1 cizmele „subțiri” au ieșit cu blană, ca produsul.

## Ce merge
- Poza master din 2 cadre ale reel-ului → cizma identică în toate videourile (broderie, blană la gură, talpă lug).
- „Count of boots in frame: 3 (two on her feet, one in her hand)” → hook-ul ca în referință, fără cizme în plus.
- Cutia ca @Image2 → logo snugspur corect pe raft și la unboxing.
- Plan separat de 4 s, „FULL-BODY… boots clearly visible” → problema (cizme subțiri, frig) se înțelege.

## Ce nu merge
- ❌ Magazinul fără „no red / plain blank signs” → panou roșu cu scris inventat, look de Target. Cu „Absolutely NO red… blank white panels” → curat.
- ❌ La Problem/Vs/Solution în 15 s, primul plan „medium shot” nu arată cizmele; în varianta „FULL-BODY” cizmele (A) au ieșit cu blană ca produsul → planul cu încălțămintea greșită se face separat, fără referința produsului.
- (Szasz 29 dec) Logourile/scrisul din fundal NU sunt motiv de refacere. Fără Crăciun în idei noi (a trecut), dar brazii nu deranjează. Atenție la LOGICA videoului (aceeași persoană/haine, număr de cizme, de ce face ce face).

## Cost
Imagini 3 (~12 cr) + 8 × Happy Wan 15 s + 7 s + 4 s ≈ 283 cr (balanța 6142 → 5859).

## Lot 3 (29 dec, Szasz: „videouri mai bune… problem vs solution cu papuc tip UGG în care intră zăpada, Vs.. pe unboxing, solution showcase cum merge peste tot; un store hook bun; textul ca la salopetă”)
- Text ca la salopetă (lot-psol): TikTok Sans, CAP 34, sus la 10,8%, „The problem: …” → „Vs..” pe unboxing → „The solution: 🤠”, fără CTA pe ecran (verificat suprapus peste r28p.png: identic).
- Video 6 (job 2adf70a0) ✅ 12,4 s: papucii scurți se umplu de zăpadă la cutia poștală („Ugh, every time.”), unboxing pe canapea (1 cizmă în mână + 1 în cutie), apoi zăpadă adâncă, zloată, scări cu gheață, POV.
- Video 7 (job 36bf8231) ✅ 12,2 s: plimbarea cu golden retrieverul, papucul intră în zloată („Oh, no, no, no.”), unboxing în bucătărie, apoi aceeași trecere prin zloată + plimbare.
- Video 8 (job c3d78768) ✅ 13,4 s: store hook în raionul de încălțăminte: „Wait… these have fur inside?!”, probează o cizmă pe banca de probă (un pantof sport pe celălalt picior), „Get ’em!”, iese din parcare cu cizmele în picioare și cutia cu adidașii sub braț (după casă).
- Ce merge: „OTHER FOOTWEAR … clearly different from the product: short, smooth, no embroidery, no lug sole” + „never in the same shot as the product” → papucii nu mai seamănă cu produsul. „PERSON (the same woman in EVERY shot, same clothes in every shot)” → continuitate. „right after checkout … carrying the open box with her sneakers inside” → logica de magazin.
- Minor: la video 8, în oglindă are deja ambele cizme (pe bancă avea una) — se înțelege că a pus-o și pe a doua; la video 7 stă cu geaca pe ea în bucătărie (am cerut aceleași haine).
- Cost lot 3: 3 × ~30 = ~90 cr.
- (29 dec, Szasz: „la the problem să se vadă că sunt UGG-uri”) Refăcute separat primele 2 planuri la video 6 (job 1a8dab91) și 7 (job fdebda9a), 5 s fiecare, cu un cadru al aceleiași femei din video ca @Image1. Prompt: „the iconic classic short sheepskin boot everyone recognizes instantly: ankle-high, chestnut tan brushed suede, thick cream fleece rolled at the top edge, the typical vertical stitched seams… plain smooth suede heel with NO label, NO logo” → arată clar ca UGG Classic, fără etichetă (verificat mărit). Zăpada curge din papuc / zloata îl udă vizibil. Cuvântul „UGG” nu apare nicăieri în text sau caption. Cost ~20 cr.
- (29 dec, Szasz: „aia mai jos… ca în aia intră zăpada” → ales „Ultra Mini”) Refăcute din nou planurile problem: video 6 job 3e05cbe0, video 7 job edb46ebf. Prompt: „ULTRA-MINI… the top edge sits BELOW the ankle bone all the way around… her bare ankle visible above the low opening” → papuc foarte jos, zăpada intră peste margine lângă glezna goală; fără etichetă (verificat mărit). Cost ~20 cr. Varianta clasică (mai înaltă) rămâne în `videoN/problem.mp4`.
