# glintstar montaj: text serif alb mic centrat (stilul reel-urilor de pălării), CTA pe ultimele 2,6 s, muzica din reel-urile de referință.
import subprocess,os,sys
R="/home/user/heatgrump/output/palarii-cristale"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_serif.py"
TMP="/tmp/claude-0/s/472750745421/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
M=lambda i:f"{R}/montaj/muzica/{i}.m4a"
CTA='Comment "HAT"|if you want one'
V={
1:([(0,7.0),(7.4,10.6),(11.0,13.6)],"Brand so small if you send us this reel|we might send you a hat :1f920:",M("Dhc6P7eR9Dm")),
2:([(0,3.6),(4.0,7.6),(7.9,10.7),(11.0,14.3)],"The hat with|the secret sparkle :2728:",M("Dhg9tCEKrYZ")),
3:([(0,3.7),(3.95,6.6),(6.9,10.7),(11.0,14.0)],'"Nobody cares about that|sparkly hat" :1f60f:',M("Dhc5i6phpBQ")),
4:([(0,2.7),(2.95,5.6),(5.9,8.5),(8.8,11.7),(12.0,14.6)],'"But where would you|even wear it?" :1f644:',M("DhX06Upuhk2")),
5:([(0,3.9),(4.15,7.7),(8.0,10.8)],"POV: the sparkle only shows|when you tip your hat :1f1fa-1f1f8::2728:",M("Dhg9tCEKrYZ")),
}
def run(n,segs,txt,mus,src=None):
    vid=src or f"{R}/video/v{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    dur=sum(b-a for a,b in segs); cta=dur-2.6; fc=[]; cat=""
    for i,(a,b) in enumerate(segs):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[sv{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[sa{i}]"); cat+=f"[sv{i}][sa{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v0][a0r]")
    p1,p2=f"{TMP}/v{n}_h.png",f"{TMP}/v{n}_c.png"
    subprocess.run(["python3",T,p1,"0.5","46",txt],check=True); subprocess.run(["python3",T,p2,"0.5","46",CTA],check=True)
    fc.append(f"[v0][2:v]overlay=0:0:enable='lt(t,{cta:.3f})'[v1];[v1][3:v]overlay=0:0:enable='gte(t,{cta:.3f})'[v2]")
    fc.append(f"[a0r]volume=0.35[a0];[1:a]aresample=48000,volume=1.0,afade=t=in:d=0.3,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",vid,"-stream_loop","-1","-i",mus,"-i",p1,"-i",p2,"-filter_complex",";".join(fc),"-map","[v2]","-map","[ao]","-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart",out],check=True)
    print("ok",n,round(dur,2),"s",flush=True)
if __name__=="__main__":
    for n in [int(a) for a in sys.argv[1:]] or sorted(V): run(n,*V[n])
