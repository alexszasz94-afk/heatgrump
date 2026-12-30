import base64,html,io,sys
NUMS=[int(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 else None
OUT=sys.argv[2] if len(sys.argv)>2 else "index.html"
H1=sys.argv[3] if len(sys.argv)>3 else None
from PIL import Image
R="/home/user/heatgrump/output/palarii-cristale"
GH="https://raw.githubusercontent.com/alexszasz94-afk/heatgrump/heatgrump-studio/output/palarii-cristale/"
e=html.escape
def b(path,w=360):
    im=Image.open(path).convert("RGB"); im.thumbnail((w,w*2)); bf=io.BytesIO(); im.save(bf,"JPEG",quality=78)
    return "data:image/jpeg;base64,"+base64.b64encode(bf.getvalue()).decode()
V=[(14,"Copie după Dhkxl61pu4E — călare la apus, „Brand so small…”","negru + roșu"),(15,"Copie după Dhg9tCEKrYZ — unboxing pe piele de vacă","negru + roșu"),(16,"Copie după DhgoUdVqtwy — POV la foc, „It’s JUST a Cowgirl Hat” 😒","negru + roșu"),(11,"Store reveal în superstore western (fără nume de magazin)","alb + roz"),(12,"„DON’T send this to your mom…”","alb + roz"),(13,"Mireasa: „the bride’s something sparkly”","alb + roz"),(9,"NOU · „He said I have enough cowboy hats…” 🙄","alb + roz"),(10,"NOU · Problem / Vs / Solution la concert","alb + roz"),(6,"Store reveal 3-2-1 — „Cowgirls running to the store rn”","alb + roz"),(7,"„DON’T show this to a girl who loves country music…”","alb + roz"),(8,"„The perfect gift for her doesn’t exi…”","alb + roz"),(1,"Rodeo noaptea — „Brand so small…”","alb + roz"),(2,"Unboxing de lux cutia glintstar","alb + roz"),(3,"„Nobody cares about that sparkly hat” 😏","alb + roz"),(4,"Depozit — „But where would you even wear it?” mama + fiica","alb + roz"),(5,"America 250 — concert de 4 iulie","alb + roz")]
if NUMS: V=[next(v for v in V if v[0]==k) for k in NUMS]
cards=""
for n,t,c in V:
    cap=open(f"{R}/montaj/caption_video{n}.txt").read().strip()
    cards+=f'''<article class="card"><img src="{b(f'{R}/board/v{n}.jpg')}" alt="Cadru din video {n}"><div class="body"><h3>Video {n}</h3><p class="t">{e(t)}<br><span>Culoare: {e(c)}</span></p>
<a class="dl" href="{GH}montaj/video{n}_FINAL.mp4">Descarcă MP4</a><p class="lbl">Caption</p><pre id="c{n}">{e(cap)}</pre><button data-c="c{n}">Copiază caption</button></div></article>'''
M=([("v3-negru-rosu/lateral","Negru + roșu: lateral"),("v3-negru-rosu/dedesubt","Negru + roșu: dedesubt")] if NUMS and NUMS[0]>=14 else [])+[("v2-alb-roz/lateral","Alb + roz: lateral"),("v2-alb-roz/dedesubt","Alb + roz: dedesubt"),("v2-alb-roz/fisa","Alb + roz: fișa")]
masters="".join(f'<figure><img src="{b(f"{R}/master/{f}.png",300)}" alt="Pălărie {e(l)}"><figcaption>{e(l)}</figcaption></figure>' for f,l in M)
KIT=[("k1","Nume pagină","glintstar"),("k2","Username (Facebook, Instagram, TikTok)","glintstar.hats"),("k3","Categorie Facebook","Clothing (Brand)"),
("k4","Intro Facebook (max 101 caractere)",'The cowgirl hat with a secret sparkle ✨ Pink crystals under the brim. Comment "HAT" 💗'),
("k5","About / Descriere Facebook",'glintstar is a small western hat brand. Our white felt cowgirl hat looks simple from the top, but tip the brim and the whole underside sparkles with pink crystals. Made for rodeos, country concerts, brunch, the 4th of July, or just a trip to the store. Every hat ships in our black glintstar gift box. Comment "HAT" on any reel or send us a message and we\'ll help you get yours.'),
("k6","Bio Instagram / TikTok",'The hat with the secret sparkle ✨\nWhite felt, pink crystals under the brim 💗🤠\nComment "HAT" for yours'),("k7","Buton pe pagină","Send Message")]
kits="".join(f'<div class="kv"><p class="lbl">{e(l)}</p><pre id="{i}">{e(v)}</pre><button data-c="{i}">Copiază</button></div>' for i,l,v in KIT)
wel="".join(f'<figure><img src="{b(f"{R}/brand/welcome/{f}.png",900)}" alt="{e(l)}"><a class="dl" href="{GH}brand/welcome/{f}.png">Descarcă poza ({e(l)})</a></figure>' for f,l in [("welcome","poza welcome")])
page=f'''<!DOCTYPE html><html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>glintstar reels</title>
<meta name="claude:search" content="A download board for a small western hat brand called glintstar: five finished vertical reels of cowgirl hats with sparkling crystals under the brim, each with a download button and an English caption to copy, plus a Facebook page kit with name, intro, about text and bio, and the white and pink hat product sheet. Black and pink boutique look.">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@500&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0e0c0d);--panel:light-dark(#f7f2f4,#1a1517);--ink:light-dark(#151214,#f4eef1);--mute:light-dark(#5f5559,#b3a7ac);--line:light-dark(#eadfe3,#2d2428);--p:#e0407f;--p2:light-dark(#b8245f,#ff8fbb)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(20px,4vw,48px) max(5vw,16px)}}.wrap{{max-width:1240px;margin:0 auto}}
.hero{{background:#0e0c0d;color:#f4eef1}}.top{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:center}}
@media(max-width:640px){{.top{{grid-template-columns:1fr}}}}
h1{{font:500 clamp(34px,5vw,52px)/1.05 "EB Garamond",Georgia,serif;margin:0}}h2{{font:500 30px/1.1 "EB Garamond",Georgia,serif;margin:0 0 14px}}h3{{margin:0;font-size:18px}}
.lede{{color:#c9bcc2;max-width:62ch;margin:10px 0 0}}.logo{{width:min(240px,60vw);border-radius:14px;display:block}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}}
.card img{{width:100%;aspect-ratio:9/16;object-fit:cover;display:block}}.body{{padding:14px;display:flex;flex-direction:column;gap:8px}}
.t{{margin:0;color:var(--mute)}}.t span{{font-size:14px}}
.dl{{display:flex;align-items:center;justify-content:center;background:var(--p);color:#fff;font-weight:700;text-decoration:none;padding:12px;border-radius:10px;min-height:44px}}
.lbl{{margin:6px 0 0;font-size:13px;color:var(--mute)}}
pre{{white-space:pre-wrap;margin:0;font:14px/1.45 Inter,system-ui,sans-serif;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px}}
button{{min-height:44px;border-radius:10px;border:1px solid var(--p2);background:transparent;color:var(--p2);font:600 15px Inter,system-ui,sans-serif;cursor:pointer}}
button:focus-visible,.dl:focus-visible{{outline:3px solid var(--p2);outline-offset:2px}}
.hats{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}}figure{{margin:0}}figure img{{width:100%;border-radius:12px;display:block}}figcaption{{font-size:14px;color:var(--mute);margin-top:6px}}
.kits{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}}.kv{{display:flex;flex-direction:column;gap:6px}}
.imgs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-bottom:14px}}.imgs .dl{{margin-top:8px}}.one{{max-width:520px}}
.alt{{background:var(--panel);border-top:1px solid var(--line)}}.note{{color:var(--mute);font-size:14px}}
</style></head><body>
<header class="band hero"><div class="wrap top"><div><h1>{e(H1 or "glintstar: reel-uri gata de postat")}</h1>
<p class="lede">Pălăria cowgirl cu sclipirea ascunsă sub bor. Fiecare video are 11–13 s, text alb mic în stilul reel-urilor de referință, muzică și caption cu „Comment HAT”.</p></div>
<img class="logo" src="{b(f'{R}/brand/logo-glintstar.png',480)}" alt="Logo glintstar"></div></header>
<section class="band"><div class="wrap"><h2>Videouri</h2><div class="grid">{cards}</div>
<p class="note">Muzica din montaj e sunetul reel-urilor de referință; la postare pe Instagram alege același sunet din aplicație.</p></div></section>
<section class="band"><div class="wrap"><h2>Welcome post Facebook</h2><div class="imgs one">{wel}</div><p class="lbl">Textul postării</p><pre id="wp">{e(open(R+'/brand/welcome/POST.txt').read().strip())}</pre><button data-c="wp">Copiază textul</button></div></section>
<section class="band"><div class="wrap"><h2>Kit pagină Facebook</h2><div class="kits">{kits}</div></div></section>
<section class="band alt"><div class="wrap"><h2>Fișa produsului (același design ca al lor)</h2><div class="hats">{masters}<figure><img src="{b(f'{R}/brand/cutie-glintstar.png',300)}" alt="Cutia glintstar"><figcaption>Cutia glintstar</figcaption></figure></div></div></section>
<script>{{document.querySelectorAll('button[data-c]').forEach(x=>x.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(x.dataset.c).textContent);x.textContent='Copiat ✓'}}catch(err){{x.textContent='Selectează textul și copiază'}}}}))}}</script>
</body></html>'''
if NUMS:
    import re
    page=re.sub(r'<section class="band"><div class="wrap"><h2>Welcome post Facebook</h2>.*?</section>\n','',page,flags=re.S)
    page=re.sub(r'<section class="band"><div class="wrap"><h2>Kit pagină Facebook</h2>.*?</section>\n','',page,flags=re.S)
open(f"{R}/board/{OUT}","w").write(page); print("ok",len(page))
