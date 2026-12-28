# Robot de spălat geamuri — NOTE (ce merge / ce nu merge)

## Status 28 dec 2026
- Balance la start: 7.015,69 cr.
- Brand (propuneri, neverificate ca marcă): **PaneGlide** (ales implicit), ClimbClean, Shinebot.
- MASTER: `product/master.png` (gpt_image_2 2K high, job 93ffc547) — pastilă albă lucioasă, 3 LED-uri roșu/albastru/verde sus, buton gri rotund la mijloc, bandă gri pe margine, buclă neagră sus cu cablu de siguranță alb, cablu de alimentare alb.
- FIȘA: `product/fisa-unghiuri.png` (job 102efa4e) — față / spate cu 2 lavete rotunde gri + orificiu vacuum + 2 duze / profil / pe geam cu rama albă. Se dă MEREU ca @Image2 lângă master @Image1.
- Furnizor: vezi `SURSA.md` (de confirmat în Mutual: spray DA/NU, ștecher US, cablu siguranță).

## Regulile de fizică pentru produsul ăsta (scrise în blocul `blocks.txt`)
- Robotul curăță DOAR fața geamului pe care stă. Murdăria trebuie să fie pe aceeași față (ex. câinele ÎNĂUNTRU lasă urme înăuntru). Corectat în video1 înainte de generare.
- Mereu: cablul de siguranță spre un punct fix ÎNĂUNTRU + cablul de alimentare la priză, vizibile, slăbite.
- Merge încet (~10 cm/s) în benzi drepte zig-zag, se întoarce la ramă, urma curată rămâne în spate.
- Când e pe EXTERIORUL geamului (etaj), de pe gazon i se vede fața (LED-uri + buton).

## Lot 1 (28 dec) — wan3_0_prime 480p, 12 s, thinking, refs master+fișă (≈15 cr/clip)
- video1 „câinele vs ușa glisantă” — job 3aa918ab
- video2 „soțul pe scară vs robotul” — job 8628efc6
- video3 „bunica + telecomanda, geam mare” — job 6939d25c

## Ce merge
## Ce nu merge
