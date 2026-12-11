import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
# txt3.py W H out cy cap weight "l1|l2" "emo,.."
W,H,out,cy,CAP,WG=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
lines=sys.argv[7].split("|"); emos=[e for e in sys.argv[8].split(",") if e]
D="/home/user/heatgrump/workflow-ugc/scripturi"; k=W/1080
def load(s):
    f=ImageFont.truetype(f"{D}/fonts/TikTokSans.ttf",s); f.set_variation_by_axes([36,float(sys.argv[10]) if len(sys.argv)>10 else 104,WG,0]); return f
f=load(100); capr=(f.getbbox("H")[3]-f.getbbox("H")[1])/100; size=int(round(CAP*k/capr)); f=load(size)
ct,cb=f.getbbox("H")[1],f.getbbox("H")[3]; ch=cb-ct; lh=int(ch*1.7)
txt=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(txt); sw=max(1,int(round(float(sys.argv[9]) if len(sys.argv)>9 else 5)*k))
sh=Image.new("RGBA",(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
es=int(ch*1.55); gap=int(size*0.2); y0=int(cy*H-(lh*(len(lines)-1)+ch)/2); emo_pos=[]
for i,t in enumerate(lines):
    tw=f.getlength(t); last=(i==len(lines)-1)
    ew=(gap+len(emos)*es+(len(emos)-1)*int(size*.04)) if (emos and last) else 0
    x=int(W/2-(tw+ew)/2); y=y0+i*lh-ct
    ds.text((x+2,y+3),t,font=f,fill=(0,0,0,150),stroke_width=sw,stroke_fill=(0,0,0,150))
    d.text((x,y),t,font=f,fill=(255,255,255,255),stroke_width=sw,stroke_fill=(0,0,0,255))
    if ew:
        ex=int(x+tw+gap)
        for e in emos: emo_pos.append((e,ex,int(y+ct+ch/2-es/2))); ex+=es+int(size*.04)
img=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)),txt)
for e,ex,ey in emo_pos:
    em=Image.open(f"{D}/emoji/{e}.png").convert("RGBA").resize((es,es),Image.LANCZOS); img.alpha_composite(em,(ex,ey))
img.save(out); print(size)
