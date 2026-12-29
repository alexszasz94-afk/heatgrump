# Robot geamuri: raw = clipuri lipite (planuri refacute), text stil Glidey (txt_ref, emoji Apple),
# muzica "This Will Be", refrenul (31.6 s) pe prima taietura dupa hook. Uz: python3 mont_all.py [1 2 3]
import subprocess,os,sys
R="/home/user/heatgrump/output/robot-geamuri"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS="/home/user/heatgrump/heatgrump-studio/music/other/this-will-be.mp3"; CH=31.6
TMP="/tmp/claude-0/s/027045259482/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cSHINE\u201d if|you want one! :1f49a:"
def T1(s,cy=0.20): return (s,cy,"center")
# raw: list of (file, ss, to)
RAW={
1:[("video1/v2.mp4",0,5.0),("video1/shot3_v2.mp4",0.2,4.2),("video1/v2.mp4",9.0,12.0)],
2:[("video2/v2.mp4",0,12.0)],
3:[("video3/v2.mp4",0,12.0)],
}
V={
1:(2.5,[(0,[T1("My Lab vs. our|patio door :1f436::1f629:")]),(2.5,[T1("So I got a robot|to fix it :1f440:")]),(5.0,[T1("So I got a robot|to fix it :1f440:",0.075)]),(9.0,[T1("So I got a robot|to fix it :1f440:")]),(9.5,[T1(CTA)])]),
2:(3.0,[(0,[T1("He said he\u2019d do the|windows himself :1f644:")]),(3.0,[T1("So I got a robot :1f602:")]),(6.0,[T1("So I got a robot :1f602:",0.42)]),(9.0,[T1("So I got a robot :1f602:")]),(9.5,[T1(CTA)])]),
3:(2.5,[(0,[T1("Wait for it... :1f440:")]),(2.5,[T1("Nana hasn\u2019t wiped a|window in months :1f60e:",0.13)]),(9.5,[T1(CTA)])]),
}
CAP=41
for n in [int(a) for a in sys.argv[1:]] or sorted(V):
    raw=f"{R}/video{n}/raw.mp4"; parts=[]
    for i,(f,a,b) in enumerate(RAW[n]):
        p=f"{TMP}/r{n}_{i}.mp4"; parts.append(p)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(b),"-i",f"{R}/{f}","-vf","scale=1080:1920:flags=lanczos,fps=30,setsar=1","-af","aresample=48000,aformat=channel_layouts=stereo","-c:v","libx264","-crf","16","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",p],check=True)
    open(f"{TMP}/l{n}.txt","w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{TMP}/l{n}.txt","-c","copy",raw],check=True)
    cut,segs=V[n]; out=f"{R}/montaj/video{n}_FINAL.mp4"
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",raw]))
    inputs=["-i",raw,"-ss",str(max(0,CH-cut)),"-i",MUS]; fc=["[0:v]null[v0]"]; k=0
    for i,(t,ovs) in enumerate(segs):
        a=t; b=segs[i+1][0] if i+1<len(segs) else dur+1
        for j,(txt,cy,al) in enumerate(ovs):
            p=f"{TMP}/v{n}_{i}_{j}.png"; subprocess.run(["python3",T,p,str(cy),str(CAP),txt,al,"0.135"],check=True)
            inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a},{b-0.001})'[v{k+1}]"); k+=1
    fc.append(f"[0:a]aresample=48000,volume=0.8[a0];[1:a]aresample=48000,volume=0.6,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",str(dur),"-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),flush=True)
