# python3 build.py 1,2,3,4,5  -> board/index.html (thumbnails + MP4 links from GitHub + captions)
import base64,html,sys,subprocess,os
R="/home/user/heatgrump/output/cizme-cowgirl-sherpa"
GH="https://raw.githubusercontent.com/alexszasz94-afk/heatgrump/heatgrump-studio/output/cizme-cowgirl-sherpa/"
NUMS=[int(x) for x in sys.argv[1].split(',')]
TIT={6:"Problem / Vs / Solution: zăpada intră în papuci",7:"Problem / Vs / Solution: zloată la plimbarea cu câinele",8:"Store hook: „Wait… these have fur inside?!”",1:"POV: cowgirl boot + slipper (stilul reel-ului)",2:"Store reveal: „Wait… what?!”",3:"Problem / Vs / Solution",4:"Don't show this to your sister…",5:"The perfect gift for her doesn't exi…"}
e=html.escape
def b64(p,mime): return f"data:{mime};base64,"+base64.b64encode(open(p,'rb').read()).decode()
cards=""
for n in NUMS:
    th=f"{R}/board/v{n}.jpg"
    subprocess.run(["ffmpeg","-v","error","-y","-ss","1.2","-i",f"{R}/montaj/video{n}_FINAL.mp4","-frames:v","1","-vf","scale=360:-1","-q:v","4",th],check=True)
    lines=open(f"{R}/montaj/caption_video{n}.txt").read().strip().split("\n")
    main="\n".join(l for l in lines if not l.startswith("Split")); sb="\n".join(l for l in lines if l.startswith("Split"))
    cards+=f'''<article><img src="{b64(th,'image/jpeg')}" alt="Video {n}"><div class="b"><h3>Video {n}</h3><p class="t">{e(TIT[n])}</p>
<a class="dl" href="{GH}montaj/video{n}_FINAL.mp4">Descarcă MP4</a>
<p class="l">Caption</p><pre id="c{n}">{e(main)}</pre><button data-c="c{n}">Copiază caption</button>
<p class="l">Variante split test</p><pre id="s{n}">{e(sb)}</pre><button data-c="s{n}">Copiază variantele</button></div></article>'''
logo=b64(f"{R}/brand/logo-snugspur.png","image/png") if os.path.getsize(f"{R}/brand/logo-snugspur.png")<900000 else ""
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{R}/brand/logo-snugspur.png","-vf","scale=360:-1","-q:v","4",f"{R}/board/logo.jpg"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{R}/brand/cutie-snugspur.png","-vf","scale=300:-1","-q:v","4",f"{R}/board/box.jpg"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{R}/product/master.png","-vf","scale=300:-1","-q:v","4",f"{R}/board/master.jpg"],check=True)
kit=[("Nume brand / username","snugspur  ·  @snugspur"),("Cuvânt de comentariu","SPUR"),("Bio Instagram / TikTok","Cowgirl boots that feel like slippers 🤠☁️\nSherpa-lined • Shop 👇"),("Intro Facebook","Western boots with a cozy sherpa lining. Cute enough for town, warm enough for winter. 🤠")]
kits="".join(f'<div class="k"><p class="l">{e(a)}</p><pre id="k{i}">{e(v)}</pre><button data-c="k{i}">Copiază</button></div>' for i,(a,v) in enumerate(kit))
page=f'''<!DOCTYPE html><html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>snugspur board</title>
<meta name="claude:search" content="A download board for snugspur, a brand of sherpa-lined western cowgirl boots: finished vertical reels with download buttons and English captions to copy, plus the logo, the box and a small page kit. Warm caramel and cream look, like a social media posting kit.">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fffaf3,#17120d);--p:light-dark(#f4e8d8,#241c14);--ink:light-dark(#2a1d12,#f6ecdf);--m:light-dark(#6e5a47,#c2ad96);--ln:light-dark(#e6d5bf,#3a2d20);--a:#b5733a;--a2:light-dark(#8d5422,#e0a46b)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Figtree,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(20px,4vw,44px) max(5vw,16px)}}.w{{max-width:1240px;margin:0 auto}}
header{{background:var(--a);color:#fff8ef}}header .w{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px;align-items:center}}
@media(max-width:640px){{header .w{{grid-template-columns:1fr}}}}
h1{{font:800 clamp(32px,5vw,50px)/1.05 Figtree,sans-serif;margin:0}}h2{{font-size:26px;margin:0 0 14px}}h3{{margin:0;font-size:18px}}
header p{{max-width:62ch;margin:10px 0 0}}.lg{{width:min(220px,55vw);border-radius:14px;display:block}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:18px}}
article{{background:var(--p);border:1px solid var(--ln);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}}
article img{{width:100%;aspect-ratio:9/16;object-fit:cover;display:block}}.b{{padding:14px;display:flex;flex-direction:column;gap:8px}}
.t{{margin:0;color:var(--m)}}.l{{margin:6px 0 0;font-size:13px;color:var(--m)}}
.dl{{display:block;text-align:center;background:var(--a);color:#fff;font-weight:800;text-decoration:none;padding:12px;border-radius:10px}}
pre{{white-space:pre-wrap;margin:0;font:14px/1.45 Figtree,system-ui,sans-serif;background:var(--bg);border:1px solid var(--ln);border-radius:10px;padding:10px;overflow-x:auto}}
button{{min-height:44px;border-radius:10px;border:1px solid var(--a2);background:transparent;color:var(--a2);font:600 15px Figtree,sans-serif;cursor:pointer}}
button:focus-visible,.dl:focus-visible{{outline:3px solid var(--a2);outline-offset:2px}}
.im{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px;margin-bottom:20px}}.im img{{width:100%;border-radius:12px;display:block;background:#fff}}
.ks{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}.k{{display:flex;flex-direction:column;gap:6px}}
</style></head><body>
<header class="band"><div class="w"><div><h1>snugspur: reel-uri gata de postat</h1>
<p>Cizma western cu blană sherpa înăuntru. Fiecare video are textul pe ecran, muzica (Choosin’ Texas) și caption cu „Comment SPUR”. Descrierile încep cu Shop 👉 www.heatsnug.com.</p></div>
<img class="lg" src="{b64(R+'/board/logo.jpg','image/jpeg')}" alt="Logo snugspur"></div></header>
<section class="band"><div class="w"><h2>Videouri</h2><div class="g">{cards}</div></div></section>
<section class="band" style="background:var(--p)"><div class="w"><h2>Brand și pagini</h2>
<div class="im"><figure style="margin:0"><img src="{b64(R+'/board/master.jpg','image/jpeg')}" alt="Poza master"><figcaption class="l">Poza master (produsul)</figcaption></figure>
<figure style="margin:0"><img src="{b64(R+'/board/box.jpg','image/jpeg')}" alt="Cutia snugspur"><figcaption class="l">Cutia de brand</figcaption></figure></div>
<div class="ks">{kits}</div></div></section>
<script>{{document.addEventListener('click',async ev=>{{const b=ev.target.closest('button[data-c]');if(!b)return;const t=document.getElementById(b.dataset.c).textContent;const o=b.textContent;try{{await navigator.clipboard.writeText(t);b.textContent='Copiat ✓'}}catch(x){{b.textContent='Selectează și copiază manual'}}setTimeout(()=>b.textContent=o,1600)}})}}</script>
</body></html>'''
open(f"{R}/board/index.html","w").write(page); print("ok",len(page))
