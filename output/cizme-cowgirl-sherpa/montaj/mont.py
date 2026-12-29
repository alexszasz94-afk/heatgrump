# snugspur montaj (29 dec): doar bucățile cu acțiune, hook-ul întreg; text ca reel-ul de referință
# (hook sus ~20%, CTA „Get yours on / My page 🤠” jos ~70% pe ultimele ~4 s); muzica = aceeași piesă ca referința
# (Choosin' Texas), „She's from Texas” (43,0 s) pe prima tăietură.
import subprocess,os,sys
R="/home/user/heatgrump/output/cizme-cowgirl-sherpa"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS="/home/user/heatgrump/heatgrump-studio/music/country/choosin-texas.mp3"; CH=43.0
TMP="/tmp/claude-0/s/745610734366/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
NV={1:0.35,2:1.1,3:0.6,4:0.9,5:1.0,6:0.8,7:0.8,8:1.0}
CTA="Get yours on|My page :1f920:"
V={
1:([("video1/raw.mp4",0,2.83),("video1/raw.mp4",2.9,4.75),("video1/raw.mp4",4.8,7.45),("video1/raw.mp4",7.6,8.8),("video1/raw.mp4",9.9,11.7),("video1/raw.mp4",12.7,14.7)],
   {0:"POV: if a cowgirl boot and|a slipper had a baby:1f979::1f90e:"}),
2:([("video2/store.mp4",0,2.5),("video2/store.mp4",2.5,5.0),("video2/store.mp4",5.0,6.6),("video2/raw.mp4",6.4,9.7),("video2/raw.mp4",9.9,11.8),("video2/raw.mp4",12.5,14.6)],
   {0:"When you find THE boots|for this winter:1f62d::1f90e:"}),
3:([("video3/shot1.mp4",0.2,2.8),("video3/raw_v1.mp4",2.6,5.0),("video3/raw_v1.mp4",5.1,7.7),("video3/raw_v1.mp4",8.1,10.0),("video3/raw_v1.mp4",10.6,12.3),("video3/raw_v1.mp4",13.1,14.7)],
   {0:"Cute but freezing:1f976:",1:"Warm but... not cute:1f610:",2:"Cute AND warm:1f920::1f90e:"}),
4:([("video4/raw.mp4",0,3.0),("video4/raw.mp4",3.0,5.3),("video4/raw.mp4",5.5,7.7),("video4/raw.mp4",7.9,9.6),("video4/raw.mp4",10.4,12.2),("video4/raw.mp4",12.9,14.6)],
   {0:"Don\u2019t show this to|your sister\u2026:1f62d::1f920:"}),
5:([("video5/raw.mp4",0,2.5),("video5/raw.mp4",2.5,5.58),("video5/raw.mp4",5.7,7.9),("video5/raw.mp4",8.1,10.0),("video5/raw.mp4",10.6,12.4),("video5/raw.mp4",13.1,14.9)],
   {0:"The perfect gift for her|doesn\u2019t exi\u2026:1f381::1f90e:"}),
6:([("video6/problem_mini.mp4",0,2.75),("video6/problem_mini.mp4",2.75,5.0),("video6/raw.mp4",5.4,7.6),("video6/raw.mp4",8.0,9.6),("video6/raw.mp4",9.9,11.4),("video6/raw.mp4",11.8,13.2),("video6/raw.mp4",13.6,14.5)],
   {0:"The problem:|snow gets in my slippers :1f976:",2:"Vs..",3:"The solution: :1f920:"},dict(cap=34,ty=0.108,cta_on=False)),
7:([("video7/problem_mini.mp4",0,2.83),("video7/problem_mini.mp4",2.83,5.0),("video7/raw.mp4",5.2,7.6),("video7/raw.mp4",7.9,9.9),("video7/raw.mp4",10.5,12.0),("video7/raw.mp4",12.3,14.0)],
   {0:"The problem:|slush soaks my slippers :1f976:",2:"Vs..",3:"The solution: :1f920:"},dict(cap=34,ty=0.108,cta_on=False)),
8:([("video8/raw.mp4",0,4.83),("video8/raw.mp4",4.9,7.8),("video8/raw.mp4",7.85,9.3),("video8/raw.mp4",10.0,12.0),("video8/raw.mp4",12.4,14.6)],
   {0:"POV: you went in for socks|and found THESE :1f62d::1f920:"},dict(cap=34,ty=0.108,cta_on=False)),
}
def run(n,segs,texts,cap=54,ty=0.20,cta_on=True):
    out=f"{R}/montaj/video{n}_FINAL.mp4"
    srcs=sorted(set(s for s,_,_ in segs)); idx={s:i for i,s in enumerate(srcs)}
    starts=[0]
    for _,a,b in segs: starts.append(starts[-1]+b-a)
    dur=starts[-1]; cta=(starts[4] if len(segs)>4 else dur-3.5) if cta_on else dur+5
    fc=[]; cat=""
    for i,(s,a,b) in enumerate(segs):
        k=idx[s]
        fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[sv{i}];[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.04,afade=t=out:st={b-a-0.04}:d=0.04[sa{i}]")
        cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0r]")
    ov=[]; keys=sorted(texts)
    for j,k in enumerate(keys):
        t0=starts[k]; t1=starts[keys[j+1]] if j+1<len(keys) else cta
        ov.append((texts[k],t0,t1,ty))
    if cta_on: ov.append((CTA,cta,dur+1,0.70))
    inputs=[]
    for s in srcs: inputs+=["-i",f"{R}/{s}"]
    m=len(srcs); inputs+=["-ss",str(max(0,CH-starts[1])),"-i",MUS]; k=0
    for i,(txt,a,b,y) in enumerate(ov):
        p=f"{TMP}/v{n}_{i}.png"; subprocess.run(["python3",T,p,str(y),str(cap),txt,"center"],check=True)
        inputs+=["-i",p]; fc.append(f"[v{k}][{m+1+i}:v]overlay=0:0:enable='between(t,{a:.3f},{b-0.001:.3f})'[v{k+1}]"); k+=1
    fc.append(f"[a0r]volume={NV[n]}[a0];[{m}:a]aresample=48000,volume=0.9,afade=t=out:st={dur-1}:d=1[mu];[a0][mu]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),"s",flush=True)
if __name__=="__main__":
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n][:2],**(V[n][2] if len(V[n])>2 else {}))
