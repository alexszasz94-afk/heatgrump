import base64,html,re,subprocess,os
R="/home/user/heatgrump/output/jucarie-pisica-prez"; S="/tmp/claude-0/s/813095318018/scratchpad"
GH="https://raw.githubusercontent.com/alexszasz94-afk/heatgrump/heatgrump-studio/output/jucarie-pisica-prez/"
def jpg(src,w,name,ss=None):
    out=f"{S}/b_{name}.jpg"; a=["ffmpeg","-v","error","-y"]+(["-ss",str(ss)] if ss is not None else [])+["-i",src,"-frames:v","1","-vf",f"scale={w}:-1","-q:v","4",out]
    subprocess.run(a,check=True); return "data:image/jpeg;base64,"+base64.b64encode(open(out,'rb').read()).decode()
e=html.escape
md=open(f"{R}/montaj/captions.md").read(); caps={}
for blk in re.split(r"\n## ",md)[1:]:
    n=int(re.match(r"Video (\d+)",blk).group(1)); L=[l for l in blk.split("\n")[1:] if l.strip()]
    caps[n]=dict(t=blk.split("\n")[0].split("— ",1)[1],a="\n".join(l for l in L if not l.startswith("Split")),b=next(l for l in L if l.startswith("Split B")).replace("Split B: ",""))
cards=""
NUMS=tuple(int(x) for x in os.environ.get("NUMS","7,8,9,4,5,6,3,2,1").split(","))
for n in NUMS:
    c=caps[n]; th=jpg(f"{R}/montaj/video{n}_FINAL.mp4",360,f"v{n}",1.2)
    cards+=f'<article class="card"><img src="{th}" alt="Cadru din video {n}"><div class="body"><h3>Video {n}</h3><p class="t">{e(c["t"])}</p><a class="dl" href="{GH}montaj/video{n}_FINAL.mp4">Descarcă MP4</a><p class="lbl">Caption</p><pre id="c{n}">{e(c["a"])}</pre><button data-c="c{n}">Copiază caption</button><p class="lbl">Varianta B</p><pre id="b{n}">{e(c["b"])}</pre><button data-c="b{n}">Copiază varianta B</button></div></article>'
imgs=[("brand/logo-alb.png","Logo / poză de profil",400),("brand/cover.png","Copertă Facebook",900),("product/inchis-B.png","Produs închis (ca în videouri)",360),("product/deschis-B.png","Produs deschis",360),("product/inchis-v3-A.png","Față caricatură v3 (doar poze, nu trece la video)",360),("product/deschis-v3-A.png","Deschis v3 (doar poze)",360)]
gal="".join(f'<figure><img src="{jpg(f"{R}/{p}",w,os.path.basename(p))}" alt="{e(l)}"><figcaption>{e(l)} · <a href="{GH}{p}">descarcă originalul</a></figcaption></figure>' for p,l,w in imgs)
about="Pounce Prez is the hopping cat toy that turns your living room into a chase. The ball pops open like a flower, lights up, snaps shut and hops around the floor, so your dog or cat stalks it, pounces and jumps for it. A goofy cartoon president look with a blond swoop, navy suit and long red tie. Just for laughs: a parody toy, not affiliated with any politician or campaign."
kit=[("Nume pagină","Pounce Prez"),("Username (Facebook, Instagram, TikTok)","pounceprez"),("Categorie Facebook","Pet Supplies"),("Intro Facebook (max 101 caractere)","The hopping toy that pops open, lights up and makes your dog or cat chase the Prez. 🐾🇺🇸"),("About / Descriere",about),("Bio Instagram / TikTok",'Your pet vs. the Prez 🐾🇺🇸\nIt opens, it lights up, it HOPS 😂\nComment "MAGA" for yours'),("Buton pe pagină","Send Message"),("Cuvânt de comentariu","MAGA")]
kits="".join(f'<div class="kv"><p class="lbl">{e(l)}</p><pre id="k{i}">{e(v)}</pre><button data-c="k{i}">Copiază</button></div>' for i,(l,v) in enumerate(kit))
tpl=open(f"{R}/board/"+os.environ.get("TPL","tpl.html")).read()
OUT=os.environ.get("OUT","index.html")
open(f"{R}/board/"+OUT,"w").write(tpl.replace("%CARDS%",cards).replace("%GAL%",gal).replace("%KIT%",kits).replace("%LOGO%",jpg(f"{R}/brand/logo-alb.png",300,"logo_s")))
print("ok",os.path.getsize(f"{R}/board/"+OUT))
