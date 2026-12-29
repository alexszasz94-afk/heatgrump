# txt_serif.py out.png cy size "line1|line2"  — text alb MIC serif (EB Garamond), centrat, umbră fină (stilul reel-urilor de pălării). Emoji: :hex:
import sys,re,os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out,cy,S=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); lines=sys.argv[4].split("|")
W,H=1080,1920; D="/home/user/heatgrump/workflow-ugc/scripturi"
f=ImageFont.truetype(f"{D}/fonts/EBGaramond.ttf",S)
try: f.set_variation_by_axes([450])
except Exception: pass
asc,desc=f.getmetrics(); lh=int(S*1.22); es=int(S*0.95)
def emo(e):
    p=f"{D}/emoji_apple/{e}.png"; p=p if os.path.exists(p) else f"{D}/emoji/{e}.png"
    return Image.open(p).convert("RGBA").resize((es,es),Image.LANCZOS)
txt=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(txt); sh=Image.new("RGBA",(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh); ems=[]
y0=int(cy*H-lh*len(lines)/2)
for i,line in enumerate(lines):
    parts=[p for p in re.split(r"(:[0-9a-f-]+:)",line) if p]
    widths=[(es+int(S*.15)) if re.fullmatch(r":[0-9a-f-]+:",p) else f.getlength(p) for p in parts]
    x=int(W/2-sum(widths)/2); y=y0+i*lh
    for p,w in zip(parts,widths):
        if re.fullmatch(r":[0-9a-f-]+:",p): ems.append((p[1:-1],x+int(S*.1),int(y+asc*0.25)))
        else:
            ds.text((x,y+2),p,font=f,fill=(0,0,0,170),stroke_width=2,stroke_fill=(0,0,0,170))
            d.text((x,y),p,font=f,fill=(255,255,255,255))
        x+=int(w)
img=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)),txt)
for e,ex,ey in ems: img.alpha_composite(emo(e),(ex,ey))
img.save(out)
