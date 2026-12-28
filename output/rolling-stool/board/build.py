import base64,html,re,sys
NUMS=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else list(range(1,9))
OUT=sys.argv[2] if len(sys.argv)>2 else 'index.html'
H1=sys.argv[3] if len(sys.argv)>3 else '8 reels glidey, gata de postat'
b=lambda f:"data:image/jpeg;base64,"+base64.b64encode(open(f,'rb').read()).decode()
e=html.escape
GH="https://raw.githubusercontent.com/alexszasz94-afk/heatgrump/heatgrump-studio/output/rolling-stool/"
md=open("../montaj/captions.md").read()
caps={}
for blk in re.split(r"\n## ",md)[1:]:
    n=int(re.match(r"Video (\d+)",blk).group(1)); lines=[l for l in blk.split("\n")[1:] if l.strip()]
    caps[n]=dict(a="\n".join(l for l in lines if not l.startswith("—")),b=next((l[2:] for l in lines if l.startswith("—")),"").replace("Split B: ",""),t=blk.split("\n")[0].split("— ",1)[1])
cards=""
for n in NUMS:
    c=caps[n]
    cards+=f'''<article class="card"><img src="{b(f'v{n}.jpg')}" alt="Video {n}"><div class="body"><h3>Video {n}</h3><p class="t">{e(c['t'])}</p>
<a class="dl" href="{GH}montaj/video{n}_FINAL.mp4">Descarcă MP4</a>
<p class="lbl">Caption</p><pre id="c{n}">{e(c['a'])}</pre><button data-c="c{n}">Copiază caption</button>
<p class="lbl">Varianta B</p><pre id="b{n}">{e(c['b'])}</pre><button data-c="b{n}">Copiază varianta B</button></div></article>'''
about="Glidey is a low rolling seat built for everything that happens close to the floor: baseboards, lower cabinets, under the sink, the car's wheels, the garden beds. Sit down, roll along, and get it done without kneeling or bending. Light enough to carry with one hand, with a soft cushion and a little backrest. Made for real homes and real backs."
kit=[("n1","Nume pagină Facebook","Glidey Home"),("n2","Username (Facebook, Instagram, TikTok)","glidey.home"),("n3","Categorie Facebook","Home Goods Store"),
("n4","Intro Facebook (max 101 caractere)","The low rolling seat that makes floor-level cleaning easy on your back and knees. 🧼"),("n5","About / Descriere Facebook",about),
("n6","Bio Instagram / TikTok",'Clean low without the back pain 🧼\nSit. Roll. Done. ✨\nComment "GLIDE" for yours 🤍'),("n7","Buton pe pagină","Send Message")]
kits="".join(f'<div class="kv"><p class="lbl">{e(l)}</p><pre id="{i}">{e(v)}</pre><button data-c="{i}">Copiază</button></div>' for i,l,v in kit)
page=f'''<!DOCTYPE html><html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Glidey board</title>
<meta name="claude:search" content="A download board for a low rolling cleaning stool brand called glidey: finished vertical reels with download buttons and English captions to copy, plus a page kit with the logo, profile picture, Facebook cover, page name, category, intro, about text and bio. Clean white and sage-green look, like a social media posting kit.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1412);--panel:light-dark(#f2f7f3,#17201c);--ink:light-dark(#1d2421,#eef3f0);--mute:light-dark(#5b6762,#a8b5af);--line:light-dark(#dfe8e2,#26322d);--g:#4f9e6b;--g2:light-dark(#2f7d4c,#8fd3a6)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(20px,4vw,48px) max(5vw,16px)}}.wrap{{max-width:1240px;margin:0 auto}}
h1{{font-size:clamp(32px,4.6vw,48px);line-height:1.05;margin:0}}h2{{font-size:26px;margin:0 0 14px}}h3{{margin:0;font-size:18px}}
.hero{{background:var(--panel);border-bottom:1px solid var(--line)}}
.top{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:center}}
@media(max-width:600px){{.top{{grid-template-columns:1fr}}}}
.logo{{width:min(260px,60vw);border-radius:14px;background:#fff;display:block}}
.lede{{color:var(--mute);max-width:62ch;margin:10px 0 0}}
.nav{{display:flex;gap:16px;flex-wrap:wrap;margin-top:14px}}.nav a{{color:var(--g2);font-weight:600}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:18px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}}
.card img{{width:100%;aspect-ratio:9/16;object-fit:cover;display:block}}
.body{{padding:14px;display:flex;flex-direction:column;gap:8px}}.t{{margin:0;color:var(--mute)}}
.dl{{display:block;text-align:center;background:var(--g);color:#fff;font-weight:700;text-decoration:none;padding:12px;border-radius:10px;min-height:44px}}
.lbl{{margin:6px 0 0;font-size:13px;color:var(--mute)}}
pre{{white-space:pre-wrap;margin:0;font:14px/1.45 Inter,system-ui,sans-serif;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px}}
button{{min-height:44px;border-radius:10px;border:1px solid var(--g2);background:transparent;color:var(--g2);font:600 15px Inter,system-ui,sans-serif;cursor:pointer}}
button:focus-visible,.dl:focus-visible{{outline:3px solid var(--g2);outline-offset:2px}}
.imgs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-bottom:22px}}
.im{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:10px}}
.im img{{width:100%;border-radius:10px;background:#fff;display:block}}.round{{border-radius:50%!important;max-width:200px;margin:0 auto}}
.kits{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}}.kv{{display:flex;flex-direction:column;gap:6px}}
.note{{font-size:14px;color:var(--mute);margin:0}}
.box{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px}}.box p{{margin:6px 0}}
</style></head><body>
<header class="band hero"><div class="wrap top"><div><h1>{e(H1)}</h1>
<p class="lede">Scaunul jos pe roți. Fiecare video are text, muzică, caption cu „Comment GLIDE” și o variantă B. Mai jos ai kitul complet pentru paginile de Facebook, Instagram și TikTok.</p>
<div class="nav"><a href="#videouri">Videouri</a><a href="#pagini">Kit pagini</a><a href="#sursa">Sursă</a></div></div>
<img class="logo" src="{b('logo.jpg')}" alt="Logo glidey"></div></header>
<section class="band" id="videouri"><div class="wrap"><h2>Videouri</h2><div class="grid">{cards}</div></div></section>
<section class="band hero" id="pagini"><div class="wrap"><h2>Kit pagini (Facebook, Instagram, TikTok)</h2>
<div class="imgs">
<div class="im"><h3>Poza de profil</h3><img class="round" src="{b('pp.jpg')}" alt="Poza de profil glidey"><p class="note">Pătrată, 760×760. Facebook și Instagram o taie rotund, iconul încape.</p><a class="dl" href="{GH}brand/poza-profil.png">Descarcă poza de profil</a></div>
<div class="im"><h3>Copertă Facebook</h3><img src="{b('cov.jpg')}" alt="Coperta Facebook glidey"><p class="note">1640×624, mărimea recomandată de Facebook.</p><a class="dl" href="{GH}brand/coperta-facebook.png">Descarcă coperta</a></div>
<div class="im"><h3>Logo complet</h3><img src="{b('logo.jpg')}" alt="Logo glidey complet"><p class="note">2048×2048, fundal alb. Există și varianta transparentă.</p><a class="dl" href="{GH}brand/logo-glidey-alb.png">Descarcă logo (alb)</a><a class="dl" href="{GH}brand/logo-glidey.png">Descarcă logo (transparent)</a></div>
</div>
<p class="note" style="margin-bottom:14px">Butoanele deschid imaginea pe GitHub. Pe telefon ții apăsat pe ea, apoi „Salvează imaginea”. Pe calculator: click dreapta, apoi „Save image as”.</p>
<div class="kits">{kits}</div></div></section>
<section class="band" id="sursa"><div class="wrap"><div class="box"><h3>Sursă și preț</h3>
<p>AliExpress „Low Rolling Seat, Pedicure Stool with Backrest”: ~$9,79 + livrare (de verificat).</p>
<p>Preț propus: <b>$49,95</b> cu livrare gratuită (tăiat $89,95). Marjă ≈ $25–30/buc.</p>
<p class="note">Comandă modelul din videouri: spătar jos, bază în X, 4 roți. Scaunul Rolli e alt model.</p>
<a href="https://www.aliexpress.us/item/3256812294052081.html">Deschide furnizorul</a></div></div></section>
<script>{{document.querySelectorAll('button[data-c]').forEach(x=>x.addEventListener('click',async()=>{{const t=document.getElementById(x.dataset.c).textContent,o=x.textContent;try{{await navigator.clipboard.writeText(t);x.textContent='Copiat ✓'}}catch(err){{x.textContent='Selectează textul manual'}}setTimeout(()=>x.textContent=o,1800)}}))}}</script>
</body></html>'''
open(OUT,"w").write(page); print(len(page), sorted(caps))
