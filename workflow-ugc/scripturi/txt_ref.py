# txt_ref.py out.png cy cap "line1|line2" [align=center|left] [xleft]
# Same look as txt_original (TikTok Sans, white, black outline + shadow). Inline Apple emoji with :hex: tokens, e.g. "my back is done :1f629:”"
import sys,re,os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out,cy,CAP=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); lines=sys.argv[4].split("|")
align=sys.argv[5] if len(sys.argv)>5 else "center"; xl=float(sys.argv[6]) if len(sys.argv)>6 else 0.13
W,H,WG=1080,1920,700; D="/home/user/heatgrump/workflow-ugc/scripturi"
def load(s):
    f=ImageFont.truetype(f"{D}/fonts/TikTokSans.ttf",s); f.set_variation_by_axes([36,104,WG,0]); return f
f=load(100); capr=(f.getbbox("H")[3]-f.getbbox("H")[1])/100; size=int(round(CAP/capr)); f=load(size)
ct,cb=f.getbbox("H")[1],f.getbbox("H")[3]; ch=cb-ct; lh=int(ch*1.55); es=int(ch*1.45); sw=5
def emo(e):
    p=f"{D}/emoji_apple/{e}.png"; p=p if os.path.exists(p) else f"{D}/emoji/{e}.png"
    return Image.open(p).convert("RGBA").resize((es,es),Image.LANCZOS)
txt=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(txt); sh=Image.new("RGBA",(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh); ems=[]
y0=int(cy*H-(lh*(len(lines)-1)+ch)/2)
for i,line in enumerate(lines):
    parts=[p for p in re.split(r"(:[0-9a-f-]+:)",line) if p]
    widths=[(es+int(size*.06)) if re.fullmatch(r":[0-9a-f-]+:",p) else f.getlength(p) for p in parts]
    tw=sum(widths); x=int(W/2-tw/2) if align=="center" else int(xl*W); y=y0+i*lh-ct
    for p,w in zip(parts,widths):
        if re.fullmatch(r":[0-9a-f-]+:",p): ems.append((p[1:-1],x+int(size*.03),int(y+ct+ch/2-es/2)))
        else:
            ds.text((x+2,y+3),p,font=f,fill=(0,0,0,150),stroke_width=sw,stroke_fill=(0,0,0,150))
            d.text((x,y),p,font=f,fill=(255,255,255,255),stroke_width=sw,stroke_fill=(0,0,0,255))
        x+=int(w)
img=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)),txt)
for e,ex,ey in ems: img.alpha_composite(emo(e),(ex,ey))
img.save(out)
