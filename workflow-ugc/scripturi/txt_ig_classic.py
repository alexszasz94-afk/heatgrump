# Text în stilul fontului „Classic” de Instagram (alb, contur negru subțire), măsurat pe reel-ul @lattelit.co (11 dec).
# python3 txt_ig_classic.py W H out.png top_y_1080 pitch_1080 ref_word ref_width_1080 "l1|l2|l3" emoline "emo1,emo2"
#   top_y_1080 = y-ul de sus al primului rând (la 1080x1920), pitch = distanța dintre rânduri,
#   ref_word + ref_width = cuvânt după care se calibrează mărimea (ex. Starbucks 323), emoline = rândul cu emoji (0 = primul)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
top,pitch,refw,refpx=float(sys.argv[4]),float(sys.argv[5]),sys.argv[6],float(sys.argv[7])
lines=sys.argv[8].split("|"); eline=int(sys.argv[9]); emos=[e for e in sys.argv[10].split(",") if e]
D="/home/user/heatgrump/workflow-ugc/scripturi"; k=W/1080
FONT="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f=ImageFont.truetype(FONT,100); size=int(round(100*refpx*k/f.getlength(refw))); f=ImageFont.truetype(FONT,size)
ct,cb=f.getbbox("S")[1],f.getbbox("S")[3]; ch=cb-ct
img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img); sw=max(2,int(round(4*k)))
sh=Image.new("RGBA",(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
es=int(ch*1.35); gap=int(size*0.22); epos=[]
for i,t in enumerate(lines):
    tw=f.getlength(t); ew=(gap+len(emos)*es) if (emos and i==eline) else 0
    x=int(W/2-(tw+ew)/2); y=int(top*k+i*pitch*k)-ct
    ds.text((x+1,y+2),t,font=f,fill=(0,0,0,140),stroke_width=sw+1,stroke_fill=(0,0,0,140))
    d.text((x,y),t,font=f,fill=(255,255,255,255),stroke_width=sw,stroke_fill=(0,0,0,255))
    if ew:
        ex=int(x+tw+gap)
        for e in emos: epos.append((e,ex,int(y+ct+ch/2-es/2))); ex+=es
img=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)),img)
for e,ex,ey in epos:
    em=Image.open(f"{D}/emoji/{e}.png").convert("RGBA").resize((es,es),Image.LANCZOS); img.alpha_composite(em,(ex,ey))
img.save(out); print(size)
