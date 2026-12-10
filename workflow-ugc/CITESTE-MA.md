# Workflow: sari pe un produs + video-uri UGC cu Claude și Higgsfield

Aici e toată metoda. Găsești un produs care a mers, îl faci în varianta ta, pe o nișă cu bani, și faci pentru el video-uri realiste cu AI. Claude scrie prompturile și generează prin conectorul Higgsfield. Tu îi arăți produsul și îi explici ideea.

În folder sunt regulile, rețetele aprobate și toate greșelile plătite deja, de la 4 produse reale.

## Ce e în folder

| Fișier / folder | Ce conține |
|---|---|
| `CLAUDE.md` | Instrucțiunile pentru Claude. Claude Code le citește singur când deschizi folderul. |
| `reguli/00-metoda-sar-pe-produs.md` | **Metoda:** de la reelul viral la nișă, brand și poza master. |
| `reguli/01` → `08` | Reguli de aur, pașii, realism, hook, try-on, montaj, filtrul NSFW și greșeli, strategie virală. |
| `reguli/09-video-dupa-reel.md` | **Rețeta de video** care merge, cu verificarea cadru cu cadru. |
| `reguli/10-organizare.md` | Un chat pe produs, notițele „ce merge / ce nu merge”, livrarea, bugetul. |
| `sabloane/` | Brief pentru produs nou, analiza unui reel, prompturi (poză produs, hook de 5 s, video pe planuri). |
| `exemple/` | Prompturile aprobate și rețetele finale ale celor 4 produse. |
| `scripturi/` | Textul pe ecran în stil TikTok, fonturile și comenzile ffmpeg. |

## Ce îți trebuie

1. **Claude Code**: aplicația desktop Claude, tab-ul Code.
2. **Conectorul Higgsfield** adăugat în Claude, cu un cont Higgsfield cu credite. Pașii sunt pe https://higgsfield.ai/mcp.
3. **ffmpeg** și **yt-dlp**:
   ```powershell
   winget install Gyan.FFmpeg
   ```
   ```powershell
   winget install yt-dlp.yt-dlp
   ```
4. **Python 3 cu Pillow**, pentru textul pe ecran:
   ```powershell
   pip install pillow
   ```
5. **Emoji de iPhone ca PNG**, în `scripturi/emoji/`. Detaliile sunt în `txt_tiktok.py`.
6. Un cont „burner” de Instagram sau TikTok, doar pentru research de produse.

## Cum lucrezi, pe scurt

1. **Găsești produsul** pe contul de research: multe vizualizări și multe comentarii de tip „unde îl cumpăr?”.
2. Deschizi folderul ăsta în Claude Code și scrii:
   > Vreau să sar pe produsul ăsta: [link reel] [link magazin]. Dă-mi 20 de nișe cu putere de cumpărare.
3. **Filtrezi nișele:** cine ar folosi sau purta DE FAPT produsul? Alegi una în care produsul e natural.
4. **Faci un chat separat pentru produs.** În el:
   1. Alegi designul și numele de brand.
   2. Claude face poza master: doar produsul, pe fundal simplu, ~2 credite.
   3. Îi trimiți reelul de referință și ideea ta. Claude îl analizează și scrie promptul.
   4. Îți spune costul, iar tu zici „da”.
   5. Claude generează și verifică video-ul cadru cu cadru.
   6. Montează cu text, muzică și 4K și îți dă caption-ul.
5. **Spune-i mereu „e bine” sau „nu e bine”, cu motivul.** Claude notează și nu mai repetă greșeala. Așa devine tot mai precis.

## Cele mai importante reguli
- **Niciun credit cheltuit fără costul spus înainte și fără „da” de la tine.**
- **Ideea e a ta.** Când ideile noi nu merg, revii la formatele dovedite.
- **Hook cu un moment WTF venit din produs**, în primele secunde.
- **Produsul identic în fiecare cadru**, iar poza master e singura referință.
- **Realism de iPhone:**
  - oameni obișnuiți, branduri și magazine reale;
  - tăieturi rapide, cu unghiuri neobișnuite.
- **Muzică reală în trend**, la volum constant.

Costuri orientative:
- un video de 12 s: 84 de credite;
- refacerea unui plan: 28;
- upscale 4K: ~20;
- un video final: de obicei 100–250 de credite.
