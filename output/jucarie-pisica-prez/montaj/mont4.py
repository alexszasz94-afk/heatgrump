# Montaj v2 Pounce Prez (29 dec, Szasz: „fără dead spaces, mai spectaculos”, piesa Free Bird – Ludo Ozka Remix):
# v3 (Szasz: „începutul piesei înainte de drop, apoi primul drop”): povestea pe intro (song de la 3,0 s), apoi lipitură la 19,82 s → drop-ul (20,76 s) cade fix pe planul cu săritura (DROP_SEG). Înainte: hook = cel mai spectaculos moment (cu zoom 1.12), apoi povestea; fiecare plan ține un număr întreg de bătăi (143,6 BPM) -> tăieturile cad pe beat.
import subprocess,os,sys
R="/home/user/heatgrump/output/jucarie-pisica-prez"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS=f"{R}/muzica/free-bird-ludo-ozka.mp3"; MS=22.01; BEAT=60/143.55
TMP="/tmp/claude-0/s/813095318018/scratchpad/txt2"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cMAGA\u201d if|you need it :1f1fa-1f1f8:"
V={ # (start,end, volum sunet clip)
1:([(0.3,1.5),(2.7,3.7),(3.8,4.7),(5.3,6.4),(7.35,8.1),(9.5,11.1),(12.5,14.3)],"Every cat mom|needs this\u2026 :1f602:",{},4),
2:([(0.3,1.6),(3.2,4.5),(5.2,6.2),(7.6,8.5),(9.2,11.2),(12.2,14.0)],"POV: your cat finally|picked a side :1f923::1f1fa-1f1f8:",{},3),
3:([(0.0,0.8),(1.2,2.0),(3.0,3.6),(4.0,5.0),(5.6,7.4),(7.5,8.6),(8.75,9.5),(10.4,11.9),(12.4,14.4)],"Don\u2019t show this to|a MAGA dad\u2026 :1f62d::1f1fa-1f1f8:",{0:0.2,1:0.2,7:1.5},4),
4:([(0.0,0.75),(0.75,2.0),(2.25,3.75),(3.9,4.9),(5.0,6.5),(7.0,9.6),(11.6,12.8),(13.3,14.6)],"Don\u2019t show this to|a MAGA dad\u2026 :1f62d::1f1fa-1f1f8:",{5:1.5},3),
5:([(0.0,1.25),(1.75,2.4),(2.9,3.6),(3.7,4.6),(5.0,6.3),(6.75,8.0),(10.0,10.8),(11.7,13.5)],"POV: your dog finally|picked a side :1f923::1f1fa-1f1f8:",{},3),
6:([(0.0,1.5),(1.75,2.4),(2.5,3.6),(3.75,4.4),(4.5,6.4),(6.75,7.6),(7.6,9.0),(10.0,11.0),(12.0,13.0)],"My husky has OPINIONS|about this guy :1f62d::1f923:",{4:1.4},4),
}
def snap(a,b):
    n=max(1,round((b-a)/BEAT)); return a,min(a+n*BEAT,15.04)
def run(n,segs,text,vols,ds):
    vid=f"{R}/video{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    os.makedirs(os.path.dirname(out),exist_ok=True)
    segs=[snap(a,b) for a,b in segs]; starts=[0]
    for a,b in segs: starts.append(starts[-1]+b-a)
    dur=starts[-1]; cta=dur-2.5; fc=[]; cat=""
    for i,(a,b) in enumerate(segs):
        z=",crop=iw/1.12:ih/1.12,scale=1080:1920" if i==ds else ""
        fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos{z},fps=30,setsar=1[sv{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=48000,volume={vols.get(i,0.9)},afade=t=in:d=0.03,afade=t=out:st={b-a-0.03:.3f}:d=0.03[sa{i}]")
        cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0]")
    ov=[(text,0,cta),(CTA,cta,dur+1)]
    D=starts[ds]; LA=D-0.84+0.1
    inputs=["-i",vid,"-i",MUS]; k=0
    for i,(txt,a,b) in enumerate(ov):
        p=f"{TMP}/v{n}_{i}.png"; subprocess.run(["python3",T,p,"0.20","41",txt,"center","0.135"],check=True)
        inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a:.3f},{b-0.001:.3f})'[v{k+1}]"); k+=1
    fc.append(f"[1:a]asplit[ma][mb];[ma]atrim=3.0:{3.0+LA:.3f},asetpts=PTS-STARTPTS[mA];[mb]atrim=19.82:{19.82+dur:.3f},asetpts=PTS-STARTPTS[mB];[mA][mB]acrossfade=d=0.2,aresample=48000,volume=0.85,afade=t=out:st={dur-0.8:.3f}:d=0.8[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),"s drop@",round(D,2),[round(s,2) for s in starts],flush=True)
if __name__=="__main__":
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n])
