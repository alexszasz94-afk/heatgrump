# Perchy montaj v2 (29 dec, Szasz: "taie dead spaces"): păstrează doar bucățile cu acțiune (SEG, în secundele clipului brut),
# hook-ul (seg 0) rămâne întreg, replicile întregi; textul e legat de segmente; CTA pe ultimele 2,6 s; refrenul pe prima tăietură.
import subprocess,os,sys
R="/home/user/heatgrump/output/baston-scaunel"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS="/home/user/heatgrump/heatgrump-studio/music/other/this-will-be.mp3"; CH=31.6
TMP="/tmp/claude-0/s/497056354635/scratchpad/txt2"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cPERCH\u201d if|you need one! :1f49a:"
H={"wait":"Wait for it... :1f440:","prep":"Grandma came prepared :1f60f::1f9af:","prob":"The Problem :1f616:","vs":"Vs...","sol":"Solution :1f60d::1f44c:"}
V={
6:([(0,2.75),(3.0,4.83),(4.83,9.0),(9.08,11.0),(12.12,14.5)],{0:"Grandpa vs. the 40-minute|checkout line :1f62e-200d-1f4a8:",1:H["wait"],2:"His cane is a CHAIR :1f923::1fa91:"}),
7:([(0,2.87),(3.2,5.6),(5.83,7.5),(8.54,11.0),(11.7,14.9)],{0:"POV: you got grandpa|a cane for Christmas :1f381:",1:"Then we did this :1f440:",3:"Now he won\u2019t|give it back :1f602::1fa91:"}),
8:([(0,2.75),(2.95,4.67),(4.67,8.62),(8.62,11.2),(11.87,14.0)],{0:"Hour 1 waiting|for the parade :1f62e-200d-1f4a8:",1:H["prep"],3:"Grandpa is jealous :1f923:"}),
9:([(0,2.83),(3.1,4.96),(4.96,7.2),(8.71,13.2)],{0:"Hour 2 in line at|the theme park :1f62e-200d-1f4a8:",1:H["prep"],3:"No sharing :1f923::1fa91:"}),
10:([(0,2.67),(2.9,4.83),(4.83,7.0),(7.54,9.5),(10.83,12.4),(12.83,14.3)],{0:H["prob"],1:H["vs"],2:H["sol"],3:"Sit anywhere :1f60c::1fa91:"}),
12:([(0,3.58),(3.58,6.0),(6.0,8.6),(10.0,11.6),(12.54,14.2)],{0:"Don\u2019t show this to a grandpa|who hates waiting\u2026 :1f62d::1f602::1f9af:"},"Comment \u201cPERCH\u201d if|he needs one :2764-fe0f::1f97a:"),
13:([(0,4.75),(4.75,7.6),(7.92,10.0),(11.75,13.4)],{0:"The perfect gift for dad|doesn\u2019t exi\u2026 :1f62d::1f381::2764-fe0f:"},"Comment \u201cPERCH\u201d if|he needs one :2764-fe0f::1f97a:"),
11:([(0,2.83),(3.15,4.75),(4.75,6.6),(7.71,9.2),(10.62,12.58),(12.58,14.6)],{0:H["prob"],1:H["vs"],2:H["sol"],3:"Front row, every game :26be::1fa91:"}),
}
CY={H["prob"]:0.198,H["vs"]:0.198,H["sol"]:0.198}
def run(n,segs,texts,cta_txt=CTA):
    vid=f"{R}/video{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    starts=[0];
    for a,b in segs: starts.append(starts[-1]+b-a)
    dur=starts[-1]; cta=dur-2.6
    fc=[]; cat=""
    for i,(a,b) in enumerate(segs):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[sv{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.04,afade=t=out:st={b-a-0.04}:d=0.04[sa{i}]")
        cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0r]")
    ov=[]; keys=sorted(texts)
    for j,k in enumerate(keys):
        t0=starts[k]; t1=starts[keys[j+1]] if j+1<len(keys) else cta
        ov.append((texts[k],t0,min(t1,cta)))
    ov.append((cta_txt,cta,dur+1))
    inputs=["-i",vid,"-ss",str(max(0,CH-starts[1])),"-i",MUS]; k=0
    for i,(txt,a,b) in enumerate(ov):
        p=f"{TMP}/v{n}_{i}.png"; subprocess.run(["python3",T,p,str(CY.get(txt,0.20)),"41",txt,"center","0.135"],check=True)
        inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a:.3f},{b-0.001:.3f})'[v{k+1}]"); k+=1
    fc.append(f"[a0r]volume=1.3[a0];[1:a]aresample=48000,volume=0.6,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),"s",flush=True)
if __name__=="__main__":
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n])
