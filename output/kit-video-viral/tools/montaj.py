"""Montaj final: video generat (fara sunet) + sunetul original + text pe ecran (stil Reels, cu emoji).
Folosire:
  python3 tools/montaj.py <generat.mp4> <original.mp4> <iesire.mp4> "<text, \\n = rand nou>" [y=0.085] [marime=64]
  python3 tools/montaj.py <generat.mp4> <original.mp4> <iesire.mp4> ""        -> varianta FARA text
- durata = durata originalului; sunetul = al originalului, sincron, cu fade de 0,4 s la final
- textul e sus (y = 8,5% din inaltime), centrat, alb cu contur negru, font TikTok Sans
- emoji: font Noto Color Emoji (sudo apt-get install -y fonts-noto-color-emoji daca lipseste)
"""
import sys, os, subprocess, tempfile, unicodedata
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "fonts", "TikTokSans-w700-semicond.ttf")
EMOJI_FONTS = ["/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "/usr/share/fonts/noto/NotoColorEmoji.ttf"]
W, H, STROKE = 1080, 1920, 6

def is_emoji(ch):
    o = ord(ch)
    return o >= 0x2190 and (unicodedata.category(ch) in ("So", "Sk") or o >= 0x1F000)

def clusters(t):
    out, i = [], 0
    while i < len(t):
        ch = t[i]
        if is_emoji(ch):
            seq = ch; i += 1
            while i < len(t) and (t[i] == "️" or 0x1F3FB <= ord(t[i]) <= 0x1F3FF or (t[i] == "‍" and i + 1 < len(t))):
                if t[i] == "‍": seq += t[i:i+2]; i += 2
                else: seq += t[i]; i += 1
            out.append((True, seq))
        elif ch in "️‍":
            i += 1
        else:
            if out and not out[-1][0]: out[-1] = (False, out[-1][1] + ch)
            else: out.append((False, ch))
            i += 1
    return out

APPLE_CDN = "https://cdn.jsdelivr.net/npm/emoji-datasource-apple@15.1.2/img/apple/64/"
APPLE_CACHE = os.path.expanduser("~/.cache/apple-emoji")

def apple_emoji(seq):
    """Regula 9 dec: mereu emoji de iPhone (Apple). PNG 64px din emoji-datasource-apple, cache local."""
    import urllib.request
    cps = [f"{ord(c):x}" for c in seq]
    names = ["-".join(cps), "-".join(c for c in cps if c != "fe0f")]
    os.makedirs(APPLE_CACHE, exist_ok=True)
    for n in dict.fromkeys(names):
        p = os.path.join(APPLE_CACHE, n + ".png")
        if not os.path.exists(p):
            try:
                urllib.request.urlretrieve(APPLE_CDN + n + ".png", p)
            except Exception:
                if os.path.exists(p): os.remove(p)
                continue
        try:
            return Image.open(p).convert("RGBA")
        except Exception:
            continue
    return None

def emoji_img(seq, size):
    im = apple_emoji(seq)
    if im is not None:
        s = int(size * 1.1)
        return im.resize((s, s), Image.LANCZOS)
    for f in EMOJI_FONTS:
        if os.path.exists(f):
            ef = ImageFont.truetype(f, 109)
            im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((0, 0), seq, font=ef, embedded_color=True)
            bb = im.getbbox()
            if not bb: return None
            im = im.crop(bb); s = int(size * 1.1)
            return im.resize((int(im.width * s / im.height), s), Image.LANCZOS)
    return None

def line_img(line, size):
    font = ImageFont.truetype(FONT, size); parts = []
    for e, s in clusters(line):
        if e:
            im = emoji_img(s, size)
            if im: parts.append(im)
        else:
            s = s.strip()
            if not s: continue
            w = int(font.getlength(s)) + STROKE * 2 + 4
            im = Image.new("RGBA", (w, int(size * 1.3)), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((STROKE, int(size * 0.04)), s, font=font, fill="white", stroke_width=STROKE, stroke_fill="black")
            parts.append(im)
    gap = max(4, size // 8)
    w = sum(p.width for p in parts) + gap * (len(parts) - 1); h = max(p.height for p in parts)
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); x = 0
    for p in parts: L.paste(p, (x, (h - p.height) // 2), p); x += p.width + gap
    return L

def text_png(text, path, y0, size):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); y = int(H * y0)
    for l in text.split("\n"):
        L = line_img(l, size); c.paste(L, ((W - L.width) // 2, y), L); y += int(size * 1.1)
    c.save(path)

def main():
    g, o, out, text = sys.argv[1:5]
    y = float(sys.argv[5]) if len(sys.argv) > 5 else 0.085
    size = int(sys.argv[6]) if len(sys.argv) > 6 else 64
    text = text.replace("\\n", "\n")
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", o]))
    vf = f"[0:v]scale={W}:{H},fps=30,setsar=1[v0]"
    inputs = ["-i", g, "-i", o]
    if text.strip():
        png = os.path.join(tempfile.mkdtemp(), "t.png"); text_png(text, png, y, size)
        inputs += ["-i", png]; vf += ";[v0][2:v]overlay=0:0[v1]"; last = "v1"
    else:
        last = "v0"
    vf += f";[{last}]trim=0:{dur:.3f},setpts=PTS-STARTPTS[vo];[1:a]atrim=0:{dur:.3f},afade=t=out:st={max(0,dur-0.4):.3f}:d=0.4[ao]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", vf, "-map", "[vo]", "-map", "[ao]",
                    "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(out)

if __name__ == "__main__":
    main()
