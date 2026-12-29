# Montaj Pounce Prez (29 dec): taie spațiile moarte, text sus în stil TikTok (txt_ref), CTA pe ultimele 2,6 s, muzică sub sunetul clipului.
import subprocess,os,sys
R="/home/user/heatgrump/output/jucarie-pisica-prez"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
M="/home/user/heatgrump/heatgrump-studio/music"
TMP="/tmp/claude-0/s/813095318018/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cPREZ\u201d if|you need it :1f602:"
V={ # n: (segmente din clipul brut, text pe segment, muzica, start muzica, volum sunet clip pe primul segment)
1:([(0.3,4.83),(5.2,8.83),(9.2,15.0)],{0:"Every cat mom|needs this\u2026 :1f602:"},f"{M}/other/this-will-be.mp3",31.6,1.0),
2:([(0.3,4.7),(5.1,8.9),(9.3,15.0)],{0:"POV: your cat finally|picked a side :1f923::1f1fa-1f1f8:"},f"{M}/other/this-will-be.mp3",31.6,1.0),
3:([(0,2.83),(3.0,8.83),(8.9,11.87),(11.9,15.0)],{0:"Don\u2019t show this to|a MAGA dad\u2026 :1f62d::1f1fa-1f1f8:"},f"{M}/country/choosin-texas.mp3",45.0,0.25),
}
def run(n,segs,texts,mus,ms,v0):
    vid=f"{R}/video{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    starts=[0]
    for a,b in segs: starts.append(starts[-1]+b-a)
    dur=starts[-1]; cta=dur-2.6; fc=[]; cat=""
    for i,(a,b) in enumerate(segs):
        vol=v0 if i==0 else 1.0
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[sv{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={vol},afade=t=in:d=0.04,afade=t=out:st={b-a-0.04}:d=0.04[sa{i}]")
        cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0r]")
    ov=[]; keys=sorted(texts)
    for j,k in enumerate(keys):
        t1=starts[keys[j+1]] if j+1<len(keys) else cta; ov.append((texts[k],starts[k],min(t1,cta)))
    ov.append((CTA,cta,dur+1))
    inputs=["-i",vid,"-ss",str(ms),"-i",mus]; k=0
    for i,(txt,a,b) in enumerate(ov):
        p=f"{TMP}/v{n}_{i}.png"; subprocess.run(["python3",T,p,"0.20","41",txt,"center","0.135"],check=True)
        inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a:.3f},{b-0.001:.3f})'[v{k+1}]"); k+=1
    fc.append(f"[a0r]volume=1.2[a0];[1:a]aresample=48000,volume=0.55,afade=t=in:d=0.3,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),"s",flush=True)
if __name__=="__main__":
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n])
