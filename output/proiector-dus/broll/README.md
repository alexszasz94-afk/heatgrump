# B-roll-uri refolosibile — proiector de duș (18 dec)
Szasz: „3 b-roll-uri bune și le tot folosim” + „b-roll include unboxing și showcase”.
Fiecare video nou = HOOK nou (~15 cr) lipit ÎN FAȚA unui B-roll. Fără text în B-roll (textul îl pui la montaj, același pe tot videoul).

| Fișier | Durată | Conținut |
|---|---|---|
| **BROLL1_recif.mp4** | 16,7 s | unboxing → ventuză → click + rotire cap → întrerupător → pornire (cascada) → showcase RECIF (apropiere lentă pe lângă eucalipt, țestoasă, raze) |
| **BROLL2_aurora.mp4** | 16,7 s | același unboxing → showcase AURORA (apropiere lentă, abur verde-violet) |
| **BROLL3_apus.mp4** | 16,7 s | același unboxing → showcase APUS pe plajă (de jos de lângă bancă, valuri spre cameră) |

- Muzica e DEJA în B-roll: Mariah „din boxă” pornește la 5,3 s (momentul apăsării): 1,5 s difuzor mic, apoi plin de la 6,8 s, fade la final.
- Primele 5,3 s ale B-roll-ului au doar sunete reale (satin, ventuză, click, întrerupător) — hook-ul își păstrează vocea lui.
- Surse: unboxing = video5/problem_solution.mp4 (job a2ce53db) 3,75–12,4 s; showcase = sc_recif (21e660e8), sc_aurora (76c60b9e), sc_apus (91cdfbe5).
- Vechi: broll1_unboxing_montaj_pornire.mp4, broll2_showcase.mp4 (showcase v1/v2).

Montaj rapid (hook.mp4 + B-roll + text constant):
ffmpeg -i hook.mp4 -i broll/BROLL2_aurora.mp4 -i text.png -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30[a];[a][0:a][1:v][1:a]concat=n=2:v=1:a=1[v0][au];[v0][2]overlay[v]" -map "[v]" -map "[au]" out.mp4
