# Workflow UGC cu Claude + Higgsfield

Aici e tot workflow-ul cu care facem video-uri de produs (reels și TikTok-uri UGC) cu AI. Claude scrie prompturile și generează, prin conectorul Higgsfield, imaginile cu GPT Image 2.6 și video-urile cu Seedance 2.5. Tu îi arăți produsul și îi explici ideea.

Folderul are regulile, prompturile care au mers, greșelile pe care le-am plătit deja și pașii pentru un produs nou.

## Ce e în folder

| Fișier / folder | Ce conține |
|---|---|
| `CLAUDE.md` | **Instrucțiunile pentru Claude.** Claude Code le citește singur când deschizi folderul. |
| `reguli/` | Regulile pe teme: reguli de aur, pașii, realism, hook, try-on, montaj, filtrul NSFW și greșeli, strategie virală. |
| `sabloane/` | Șabloane de completat: brief de produs nou, analiza unui reel, prompturi (poză de produs, hook de 5 s, demo, try-on). |
| `exemple/` | Prompturi reale aprobate, cu ce a ieșit bine și ce a ieșit prost. |
| `scripturi/` | Scriptul pentru textul pe ecran în stil TikTok, cu fonturile, și comenzile ffmpeg folosite. |

## Ce îți trebuie

1. **Claude Code**: aplicația desktop Claude, tab-ul Code, sau `claude` în terminal.
2. **Conectorul Higgsfield** adăugat în Claude, cu un cont Higgsfield cu credite. Pașii de instalare sunt pe https://higgsfield.ai/mcp.
3. **ffmpeg** și **yt-dlp**, pentru analiza reelurilor și montaj. Pe Windows se instalează din PowerShell:
   ```powershell
   winget install Gyan.FFmpeg
   ```
   ```powershell
   winget install yt-dlp.yt-dlp
   ```
4. **Python 3 cu Pillow**, doar pentru textul pe ecran:
   ```powershell
   pip install pillow
   ```

## Cum începi un produs nou

1. Deschide folderul ăsta în Claude Code. E bine să faci un chat separat pentru fiecare produs.
2. Scrie-i lui Claude:
   > Produs nou: [nume]. Uite poze / link / reel: [...]. Vreau [ideea ta de video].
3. Claude face, în ordine:
   1. Află ce e produsul și îți cere să confirmi.
   2. Face poza master a produsului, după ce îți spune costul.
   3. Analizează reelul de referință cadru cu cadru.
   4. Scrie promptul după ideea ta și îți spune costul.
   5. Generează doar după ce zici „da”.
   6. Verifică rezultatul cadru cu cadru și ți-l deschide.
4. Când ceva iese bine sau prost, spune-i să noteze. Lecțiile noi intră în `reguli/` sau `exemple/`, ca data viitoare să fie mai precis.

## Cele mai importante reguli

- **Niciun credit cheltuit fără costul spus înainte și fără „da” de la tine.** Testele le faci la 720p, iar upscale-ul doar pe varianta finală.
- **Ideea e a ta.** Claude o transformă într-un prompt precis, nu o înlocuiește cu ce vrea el.
- **Realism de iPhone:** pori, imperfecțiuni, lumină doar din cameră, mână care tremură ușor. Fără piele de ceară și fără text fals.
- **Ritm rapid:** o tăietură la ~1–1,5 s și un unghi nou, neobișnuit, la fiecare tăietură.
- **Produsul identic în fiecare cadru** și vizibil în fiecare parte a hook-ului.

Detaliile sunt în `reguli/` și `CLAUDE.md`.
