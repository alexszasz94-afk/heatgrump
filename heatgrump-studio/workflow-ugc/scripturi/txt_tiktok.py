"""Text pe ecran în stil TikTok: alb, contur subțire închis, centrat, cu emoji după text (opțional).

Utilizare:
  python txt_tiktok.py W H out.png "text" "1f92e,1f60d" [centru_y=0.154] [înălțime_majuscule_la_1080=45]

  W H        = rezoluția video-ului (ex. 2160 3840 pentru 4K vertical, 1080 1920 pentru 1080p)
  "1f92e"    = codul emoji (numele fișierului PNG din folderul emoji/, fără .png); "-" = fără emoji
  centru_y   = poziția verticală a textului, ca fracție din înălțime (0.154 = 15,4% de sus)

Variabile opționale:
  TXT_FONT=TikTokSans.ttf   (implicit Montserrat.ttf, din folderul fonts/)
  TXT_WEIGHT=600            (grosimea pentru fonturile variabile)

Emoji: pune PNG-uri de emoji în folderul emoji/ lângă script, numite după codul unicode (ex. 1f92e.png = 🤮).
Le găsești ușor căutând „apple emoji png <cod>” sau folosind un set gratuit (ex. Twemoji, Noto Emoji).

Overlay pe video (ffmpeg):
  ffmpeg -i video.mp4 -i text.png -filter_complex "[0:v][1:v]overlay=0:0:enable='between(t,0,5)'" -c:a copy out.mp4
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

W, H, out, text = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
emos = [e for e in sys.argv[5].split(",") if e and e != "-"] if len(sys.argv) > 5 else []
cy = float(sys.argv[6]) if len(sys.argv) > 6 else 0.154
CAP = float(sys.argv[7]) if len(sys.argv) > 7 else 45
D = os.path.dirname(os.path.abspath(__file__))
k = W / 1080.0
FN = os.environ.get("TXT_FONT", "Montserrat.ttf")
WG = int(os.environ.get("TXT_WEIGHT", "600"))


def load(size):
    f = ImageFont.truetype(os.path.join(D, "fonts", FN), size)
    try:
        f.set_variation_by_axes([WG])
    except Exception:
        pass
    return f


f = load(100)
capr = (f.getbbox("H")[3] - f.getbbox("H")[1]) / 100.0
size = int(round(CAP * k / capr))
f = load(size)
ct, cb = f.getbbox("H")[1], f.getbbox("H")[3]
ch = cb - ct
es = int(ch * 1.45); gap = int(size * 0.28); egap = int(size * 0.02)
tw = f.getlength(text)
ew = (gap + len(emos) * es + (len(emos) - 1) * egap) if emos else 0
x = int(W / 2 - (tw + ew) / 2); y = int(cy * H - ch / 2) - ct
img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
sw = max(1, int(round(1.6 * k)))
d.text((x, y), text, font=f, fill=(255, 255, 255, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 200))
ex = int(x + tw + gap)
for e in emos:
    p = os.path.join(D, "emoji", e + ".png")
    if not os.path.exists(p):
        print("lipsește emoji:", p); continue
    em = Image.open(p).convert("RGBA").resize((es, es), Image.LANCZOS)
    img.alpha_composite(em, (ex, int(y + ct + ch / 2 - es / 2))); ex += es + egap
img.save(out); print(out, size)
