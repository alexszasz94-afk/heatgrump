# Montaj v5 (30 dec, Szasz: „tăieturi aiurea, fără logică”): planurile rămân în ORDINEA din clip (cronologic),
# tăiem doar începutul/sfârșitul fiecărui plan natural (nu tăiem acțiunea la mijloc, nu reordonăm).
# Muzica se potrivește pe video: intro-ul piesei (de la 3,0 s), lipit la 19,82 s, ca primul drop (20,76 s) să cadă fix pe săritura mare (DROP = secunda din montaj).
import subprocess,os,sys
R="/home/user/heatgrump/output/jucarie-pisica-prez"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS=f"{R}/muzica/free-bird-ludo-ozka.mp3"
TMP="/tmp/claude-0/s/813095318018/scratchpad/txt5"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cMAGA\u201d if|you need it :1f1fa-1f1f8:"
# n: (planuri (start,end) cronologic, text sus, volum sunet clip pe plan, (plan, secunda din clip) unde cade drop-ul)
V={}
def run(n,segs,text,vols,drop):
    vid=f"{R}/video{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    starts=[0]
    for a,b in segs: starts.append(starts[-1]+b-a)
    dur=starts[-1]; cta=dur-2.5; di,dt=drop; D=starts[di]+(dt-segs[di][0]); LA=max(0.5,D-0.84+0.1)
    fc=[]; cat=""
    for i,(a,b) in enumerate(segs):
        fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[sv{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=48000,volume={vols.get(i,0.9)},afade=t=in:d=0.03,afade=t=out:st={b-a-0.03:.3f}:d=0.03[sa{i}]")
        cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0]")
    ov=[(text,0,cta),(CTA,cta,dur+1)]
    inputs=["-i",vid,"-i",MUS]; k=0
    for i,(txt,a,b) in enumerate(ov):
        p=f"{TMP}/v{n}_{i}.png"; subprocess.run(["python3",T,p,"0.20","41",txt,"center","0.135"],check=True)
        inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a:.3f},{b-0.001:.3f})'[v{k+1}]"); k+=1
    fc.append(f"[1:a]asplit[ma][mb];[ma]atrim=3.0:{3.0+LA:.3f},asetpts=PTS-STARTPTS[mA];[mb]atrim=19.82:{19.82+dur:.3f},asetpts=PTS-STARTPTS[mB];[mA][mB]acrossfade=d=0.2,aresample=48000,volume=0.85,afade=t=out:st={dur-0.8:.3f}:d=0.8[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),"s drop@",round(D,2),[round(s,2) for s in starts],flush=True)
if __name__=="__main__":
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"plan5.py")).read())
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n])
