# Pălării cowgirl cu cristale sub bor — brand glintstar — NOTE (29 dec 2026)

## Status
- Analiza reel-urilor de referință: `ANALIZA.md` (4 reel-uri descărcate cu yt-dlp în `original/`, cadre `*_cadre.jpg`).
- Sursa: `SURSA.md` — Mutual (căutarea automată nu merge, pagina e JS) și AliExpress NEGĂSITE automat; comparabile: Windsor 17,97 $, Faire „Olivia” (doar sub bor). **Szasz caută manual.**
- Brand: **glintstar HAT CO.** (`brand/BRAND.md`), logo job 362c1279, cutie neagră job 53dee41f (fără certificat).
- MASTER (gpt_image_2_6, 9:16, 4k): alb+roz 8a9f927d · negru+argintiu 1ee48e90 · camel+turcoaz baf1914d · alb+steag SUA d9855fb8→7dc4a43e · roz+roz d9855fb8. Bloc produs: `master/BLOC-PRODUS.txt`.

## Videouri — Happy Wan 720p, 15 s, 9:16, audio, doar image_references (~30 cr fiecare)
| # | Concept | Pălărie | Job | QA |
|---|---|---|---|---|
| 1 | „Brand so small…” rodeo noaptea, cal frizian + prietena dansează | alb+roz | 5b71384a | ✅ |
| 2 | Unboxing de lux cutia glintstar → prim-plan cristale → pe piele de vacă | negru+argintiu | d364c0a1 (refăcut) | ✅ ca referința: pălăria cu fața în jos în cutie |
| 3 | „"Nobody cares about that sparkly hat" 😏” terasă, doamnele se uită după ea | alb+roz | 28a05f00 | ✅ |
| 4 | „"But where would you even wear it?" 🙄” depozit, mama + fiica în cărucior | camel+turcoaz / roz+roz | ab150224 | ✅ |
| 5 | „POV: the sparkle only shows when you tip your hat 🇺🇸✨” concert 4 iulie (America 250) | alb+steag SUA | 7c5b1be1 | ⚠️ ultimul plan tăiat (borul arăta ca un disc plat); la primele planuri steagul se vede și pe partea de sus a borurilor laterale |

- ❌ V2 încercarea 1 (7dd6a05a, `video/v2/raw_incercarea1.mp4`): în cutie pălăria stătea cu fața în sus și cristalele erau pe partea de SUS a borului. ✅ Reparat cu: „The hat lies UPSIDE DOWN in the box: the crown points DOWN and we look straight INTO the round black head opening… TOP side ZERO stones”.

## Montaj
- `montaj/mont.py` (text `workflow-ugc/scripturi/txt_serif.py`: EB Garamond alb, mic, centrat, umbră fină = stilul lor). Text tot clipul, CTA „Comment "HAT" / if you want one” pe ultimele 2,6 s. Muzica = sunetul reel-urilor de referință (`montaj/muzica/`), clipul la 35 %.
- Finale: `montaj/videoN_FINAL.mp4` (10,3–13,5 s, 1080×1920). Caption-uri: `montaj/caption_videoN.txt` / `captions.md`.
- Board: https://claude.ai/artifact/K2zC82TNWMnco5GS9J9T5m (`board/index.html`, build `python3 board/build.py`).

## Ce merge
- Happy Wan 720p: aspect real de iPhone, culorile pălăriilor ținute din master; cristalele sub bor ies bine când promptul spune „UNDERSIDE… facing down toward her face”.
- Pentru unboxing: descrie exact poziția („crown points DOWN… look INTO the head opening”).

## Ce nu merge
- „close-up from below of the brim” → modelul face un disc plat (V5). Nu mai cere prim-plan doar pe bor fără cap/față.

## Cost
- 7 imagini + 6 videouri Happy Wan = **~203 cr** (balanța 5679,69 → 5476,94; workspace comun).
