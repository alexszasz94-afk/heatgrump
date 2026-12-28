# Problem vs Solution: hook (problema) -> unboxing de sus ("Vs...") -> solutia -> CTA.
# Uz: python3 mont_pvs.py 1 2
import subprocess,os,sys
R="/home/user/heatgrump/output/robot-geamuri"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS="/home/user/heatgrump/heatgrump-studio/music/other/this-will-be.mp3"; CH=31.6
TMP="/tmp/claude-0/s/027045259482/pvs"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cSHINE\u201d if|you want one! :1f49a:"
# (fisier, ss, to)
RAW={1:[("pvs1/hook_v2.mp4",0,5.0),("pvs1/unbox.mp4",0.2,3.9),("pvs1/solution_v3.mp4",0,4.5),("pvs1/solution_v3.mp4",8.0,10.0)],
     2:[("pvs2/hook_v2.mp4",0,5.0),("pvs2/unbox.mp4",0.2,3.9),("pvs2/solution_v3.mp4",0,4.5),("pvs2/ending.mp4",0,4.0)]}
CY={1:0.198,2:0.198}
for n in [int(a) for a in sys.argv[1:]] or [1,2]:
    parts=[];durs=[]
    for i,(f,a,b) in enumerate(RAW[n]):
        p=f"{TMP}/r{n}_{i}.mp4"; parts.append(p); durs.append(b-a)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(b),"-i",f"{R}/{f}","-vf","scale=1080:1920:flags=lanczos,fps=30,setsar=1","-af","aresample=48000,aformat=channel_layouts=stereo","-c:v","libx264","-crf","16","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",p],check=True)
    open(f"{TMP}/l{n}.txt","w").write("".join(f"file '{p}'\n" for p in parts))
    raw=f"{R}/pvs{n}/raw.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{TMP}/l{n}.txt","-c","copy",raw],check=True)
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",raw]))
    c1=durs[0]; c2=c1+durs[1]; cy=CY[n]
    segs=[(0,"The Problem :1f616:"),(c1,"Vs..."),(c2,"The Solution :1f60d::1f44c:"),(dur-2.8,CTA)]
    inputs=["-i",raw,"-ss",str(max(0,CH-c1)),"-i",MUS]; fc=["[0:v]null[v0]"]
    for k,(t,txt) in enumerate(segs):
        b=segs[k+1][0] if k+1<len(segs) else dur+1
        p=f"{TMP}/t{n}_{k}.png"; subprocess.run(["python3",T,p,str(cy),"41",txt,"center","0.135"],check=True)
        inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{t},{b-0.001})'[v{k+1}]")
    k=len(segs)
    fc.append(f"[0:a]aresample=48000,volume=0.9[a0];[1:a]aresample=48000,volume=0.6,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    out=f"{R}/montaj/pvs{n}_v2_FINAL.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",str(dur),"-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,round(dur,2),flush=True)
