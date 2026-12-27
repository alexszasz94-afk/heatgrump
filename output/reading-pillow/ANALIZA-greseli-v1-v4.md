# Analiza greșelilor video1–video4 (24 dec)
Regula corectă (din master): stând în pernă, SUPORTUL DE PAHAR e pe brațul STÂNG al persoanei (în cadrul frontal = în DREAPTA imaginii); BUZUNARUL e pe exteriorul brațului DREPT al persoanei (în cadrul frontal = în STÂNGA imaginii).

| Video | Greșeală | Unde |
|---|---|---|
| video1 | Doza stă în suportul de pe brațul DREPT al soțului (8 s, perna goală: suport în stânga imaginii), apoi cana ei intră în suportul de pe brațul STÂNG → practic 2 suporturi | 2–8 s vs 10–12 s |
| video1 | La 12 s (încă plan 720p) suportul de pe brațul stâng e GOL: cana dispare | 12–12,5 s |
| video2 | La final cana nu se mai vede pe brațul stâng (dispare după ce o pune la loc) | 12–15 s |
| video3 | La final brațul stâng (dreapta imaginii) nu mai are cana în suport | 13–15 s |
| video4 | Hook: doza în suportul de pe brațul DREPT al soțului (stânga imaginii) = partea greșită | 2–5 s |
| video4 | Final: cana stă pe brațul DREPT, lângă buzunar, nu în suportul de pe stânga | 13–15 s |
| toate | Buzunarul apare uneori și pe brațul cu suport (nedefinit în master) | — |

## Cauza
1. „LEFT/RIGHT” e ambiguu pentru model (stânga cui? a ei sau a cadrului?).
2. Master-ul arată doar o parte; brațul cu suport n-are lateralul vizibil.
3. Cana nu e „ținută în viață” în planurile de după ce e pusă.

## Fix (de acum)
- **FIȘA produsului** `product/fisa-produs.png` = 4 vederi (față, latura cu suport, latura cu buzunar, spate) ca `@Image2`, lângă master `@Image1`.
- Blocul PRODUCT scrie și latura și poziția în cadru: „cup holder ONLY on the sitter's LEFT armrest = on the RIGHT side of the frame when the camera faces her; pocket ONLY on the outer side of the sitter's RIGHT armrest = LEFT side of the frame; the left armrest has NO pocket”.
- După ce pune cana: „from now on the mug stays in the cup holder in every following shot where that armrest is visible”.
- Bărbații / alte persoane pun doza tot în suportul de pe brațul STÂNG.
