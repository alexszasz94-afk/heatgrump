# Filtrul NSFW Higgsfield și greșeli deja plătite

## Filtrul de conținut sensibil
Higgsfield blochează unele rezultate cu mesajul „Output may contain sensitive content”. **Creditele se returnează** (verifică în `transactions`). Filtrul judecă rezultatul generat, nu doar cuvintele din prompt.

**Ce a fost blocat:**
- un corset sau o piesă mulată văzută din față, cu bustul sau decolteul în cadru;
- prim-planuri pe piept;
- o poză de referință a persoanei cu decolteu sau umeri goi;
- formulări de tip „hidden camera / filmed secretly / doesn't know she's filmed”;
- un manechin dat ca imagine de start.

**Ce a trecut:**
- produsul văzut din spate;
- o ținută complet acoperită, de exemplu „thick chunky black turtleneck sweater that covers her neck, chest and arms completely”, cu produsul purtat PESTE ea;
- cadre largi din față;
- o poză de referință tăiată strâns, doar pe față;
- formulări „candid, filmed by her friend / from across the street”;
- un magazin sau un manechin descrise în text, cu poza produsului ca singură referință.

**Dacă a fost blocat:**
- nu repeta același prompt;
- schimbă unghiul sau ținuta;
- taie poza de referință doar pe față.

## Greșeli și fix-uri
| Greșeală | Ce s-a întâmplat | Fix |
|---|---|---|
| 2 clipuri separate pentru hook | produsul diferă între clipuri | un singur clip cu 2 părți |
| Produsul ascuns în partea 2 | hook-ul nu mai are sens | „stays OPEN, clearly visible the whole time” |
| Bosumflare de desen animat | „disappointed + head shake” | „deadpan, still, lips relaxed, NOT a pout”, sau tai capătul |
| Logo glitchuit | prim-plan cu mișcare | logo doar în cadre medii, cu persoana nemișcată |
| Accesorii de marcă (cercei) copiate din poza de referință | AI-ul ia tot din poză | taie poza doar pe față, fără urechi, plus „bare ears, NO earrings” |
| Ținuta sau ideea schimbate de Claude | utilizatorul n-a cerut asta | se face doar ideea utilizatorului |
| Unghi frontal static | utilizatorul: „lumea o să dea scroll” | un unghi neobișnuit la fiecare tăietură |
| Acțiuni încetinite în clipuri lungi | Seedance comprimă 6 planuri în 14 s | clipuri scurte separate pentru momentele rapide |
| Holograma plată | „line outline” | „fully 3D, real volume, NOT a line outline” |
| Text inventat pe obiecte | AI-ul scrie „SUNCK”, „UNS” | ffmpeg `delogo` sau alt unghi |
| Detaliile produsului șterse | „nothing on the front” | descrii pozitiv fiecare detaliu |
| Credite cheltuite fără să întrebe | analiză de 6 cr pornită direct | spui mereu costul înainte |

## Statistica unui hook (ca să știi la ce să te aștepți)
Primul hook aprobat a avut nevoie de 8 generări (252 cr, din care 4 au fost blocate și returnate). Cu regulile de mai sus ar trebui să iasă din 1–2 încercări.

## Vocea inventată (10 dec, căni)
- Seedance 2.5 a pus vorbe fără sens în loc de „Three, two, one… let's see what comes out!” când promptul avea doar replica. Fix: blocul SOUND pe 3 straturi (VOICE cu fiecare cuvânt pe secunda lui + „She says ONLY these words…”, ACTION SOUNDS, BACKGROUND, cu „ABSOLUTELY NO MUSIC” primul). Verifici MEREU cu Whisper înainte de montaj.
- Textul pe ecran: copiezi stilul reel-ului original (mărime, contur, poziție, rânduri), nu stilul implicit al scriptului.
