# glintstar montaj: text serif alb mic centrat (stilul reel-urilor de pălării), CTA pe ultimele 2,6 s, muzica din reel-urile de referință.
import subprocess,os,sys
R="/home/user/heatgrump/output/palarii-cristale"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_serif.py"
TMP="/tmp/claude-0/s/472750745421/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
M=lambda i:f"{R}/montaj/muzica/{i}.m4a"
CTA='Comment "HAT"|if you want one'
V={
1:([(0,6.8),(7.1,10.3),(10.9,13.6)],"Brand so small if you send us this reel|we might send you a hat :1f920:",M("Dhc6P7eR9Dm")),
2:([(0,3.7),(3.95,7.6),(7.85,10.6),(10.85,14.0)],"The hat with|the secret sparkle :2728:",M("Dhg9tCEKrYZ")),
3:([(0,3.65),(3.9,6.75),(6.95,10.7),(10.95,13.8)],'"Nobody cares about that|sparkly hat" :1f60f:',M("Dhc5i6phpBQ")),
4:([(0,2.65),(2.9,5.7),(5.95,8.6),(8.8,11.55),(11.8,14.3)],'"But where would you|even wear it?" :1f644:',M("DhX06Upuhk2")),
5:([(0,4.6),(4.85,9.9),(10.1,12.8)],"POV: the sparkle only shows|when you tip your hat :2728::1f1fa-1f1f8:",M("Dhg9tCEKrYZ")),
6:([(0.3,3.1),(3.3,6.9),(7.2,8.8),(11.0,14.5)],"Cowgirls running to the|store rn :1f3c3-200d-2640-fe0f::1f4a8:",M("Dhc5i6phpBQ")),
7:([(0,6.9),(7.3,9.2),(11.0,14.5)],"DON\u2019T show this to a girl|who loves country music\u2026 :1f62d::1f496:",M("Dhg9tCEKrYZ")),
8:([(0.8,2.8),(3.0,7.1),(7.4,9.2),(10.7,14.5)],"The perfect gift for her|doesn\u2019t exi\u2026 :1f62d::1f381::1f496:",M("Dhc5i6phpBQ")),
9:([(0,2.8),(2.95,6.8),(7.0,10.1),(10.4,13.8)],"He said I have enough|cowboy hats\u2026 :1f644:",M("Dhc5i6phpBQ")),
10:([(0,3.8),(4.0,5.8),(6.0,11.0),(11.2,13.8)],{0:"The Problem :1f629:",1:"Vs\u2026",2:"Solution :1f60d::2728:"},M("Dhg9tCEKrYZ")),
11:([(0.4,3.2),(3.4,6.8),(7.0,10.7),(10.9,13.6)],"When the sparkly hats|finally restock :1f3c3-200d-2640-fe0f::1f4a8:",M("Dhc5i6phpBQ")),
13:([(0,2.8),(3.0,5.0),(6.9,10.6),(11.0,14.5)],"POV: the bride\u2019s|something sparkly :1f48d::2728:",M("Dhg9tCEKrYZ")),
12:([(0,2.8),(3.0,6.8),(7.0,9.7),(9.95,13.5)],"DON\u2019T send this|to your mom\u2026 :1f62d::1f496:",M("Dhc5i6phpBQ")),
14:([(0,12.5)],"Brand so small|if you send us this reel|we might send you a hat",M("Dhkxl61pu4E")),
15:([(0,4.0),(4.3,7.6),(7.9,10.8),(11.0,14.0)],{},M("Dhg9tCEKrYZ")),
16:([(0,1.7),(1.9,4.8),(5.0,7.8),(8.0,10.4),(10.6,13.2)],"\u201cIt\u2019s JUST a Cowgirl Hat\u201d :1f612:",M("DhgoUdVqtwy")),
}
CY={15:0.2,16:0.2}
SZ={14:72,15:74,16:74}  # mărime identică cu reel-urile lor
NOCTA={6,7,8,9,10,11,12,13}  # regula 24 dec: doar textul de început pe tot videoul
def run(n,segs,txt,mus,src=None,cta_on=True):
    vid=src or f"{R}/video/v{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    dur=sum(b-a for a,b in segs); cta=dur-2.6; fc=[]; cat=""
    for i,(a,b) in enumerate(segs):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[sv{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[sa{i}]"); cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0r]")
    if not cta_on: cta=dur+1
    texts=txt if isinstance(txt,dict) else {0:txt}
    starts=[0]
    for a,b in segs: starts.append(starts[-1]+b-a)
    keys=sorted(texts); ov=[]
    for j,k in enumerate(keys):
        t0=starts[k]; t1=starts[keys[j+1]] if j+1<len(keys) else cta
        ov.append((texts[k],t0,min(t1,cta)))
    if cta_on: ov.append((CTA,cta,dur+1))
    imgs=[]
    for i,(t,a,b2) in enumerate(ov):
        p=f"{TMP}/v{n}_{i}.png"; subprocess.run(["python3",T,p,str(CY.get(n,0.5)),str(SZ.get(n,46)),t],check=True); imgs.append(p)
    last="v0"
    for i,(t,a,b2) in enumerate(ov):
        fc.append(f"[{last}][{i+2}:v]overlay=0:0:enable='between(t,{a:.3f},{b2-0.001:.3f})'[o{i}]"); last=f"o{i}"
    fc.append(f"[{last}]null[v2]")
    fc.append(f"[a0r]volume=0.35[a0];[1:a]aresample=48000,volume=1.0,afade=t=in:d=0.3,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",vid,"-stream_loop","-1","-i",mus,*sum([["-i",p] for p in imgs],[]),"-filter_complex",";".join(fc),"-map","[v2]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart",out],check=True)
    print("ok",n,round(dur,2),"s",flush=True)
if __name__=="__main__":
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n],cta_on=n not in NOCTA)
