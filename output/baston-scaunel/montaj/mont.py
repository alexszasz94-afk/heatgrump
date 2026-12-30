# Perchy finals: TikTok Sans text (txt_ref.py), Apple emoji, music "This Will Be" (chorus 31.6 s on first cut).
import subprocess,os,sys
R="/home/user/heatgrump/output/baston-scaunel"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS="/home/user/heatgrump/heatgrump-studio/music/other/this-will-be.mp3"; CH=31.6
TMP="/tmp/claude-0/s/497056354635/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
CTA="Comment \u201cPERCH\u201d if|you need one! :1f49a:"
def T1(s,cy=0.20): return (s,cy,"center")
V={
7:(3.0,[(0,[T1("POV: you got grandpa|a cane for Christmas :1f381:")]),(3.0,[T1("Then we did this :1f440:")]),(9,[T1("Now he won\u2019t|give it back :1f602::1fa91:")]),(12.5,[T1(CTA)])]),
8:(3.0,[(0,[T1("Hour 1 waiting|for the parade :1f62e-200d-1f4a8:")]),(3.0,[T1("Grandma came prepared :1f60f::1f9af:")]),(9,[T1("Grandpa is jealous :1f923:")]),(12.5,[T1(CTA)])]),
9:(3.0,[(0,[T1("Hour 2 in line at|the theme park :1f62e-200d-1f4a8:")]),(3.0,[T1("Grandma came prepared :1f60f::1f9af:")]),(9,[T1("No sharing :1f923::1fa91:")]),(12.5,[T1(CTA)])]),
10:(2.5,[(0,[T1("The Problem :1f616:",0.198)]),(2.5,[T1("Vs...",0.198)]),(5.0,[T1("Solution :1f60d::1f44c:",0.198)]),(8,[T1("Sit anywhere :1f60c::1fa91:",0.198)]),(12.5,[T1(CTA)])]),
11:(3.0,[(0,[T1("The Problem :1f616:",0.198)]),(3.0,[T1("Vs...",0.198)]),(5.0,[T1("Solution :1f60d::1f44c:",0.198)]),(8,[T1("Front row, every game :26be::1fa91:",0.198)]),(12.5,[T1(CTA)])]),
1:(3.5,[(0,[T1("Grandpa vs. the 40-minute|checkout line :1f62e-200d-1f4a8:")]),(3.5,[T1("Wait for it... :1f440:")]),(5.5,[T1("His cane is a CHAIR :1f923::1fa91:")]),(12.5,[T1(CTA)])]),
2:(3.5,[(0,[T1("POV: you got grandpa|a cane for Christmas :1f381:")]),(3.5,[T1("Then we did this :1f440:")]),(9,[T1("Now he won\u2019t|give it back :1f602::1fa91:")]),(12.5,[T1(CTA)])]),
3:(3.0,[(0,[T1("Hour 1 waiting|for the parade :1f62e-200d-1f4a8:")]),(3.0,[T1("Grandma came prepared :1f60f::1f9af:")]),(9,[T1("Grandpa is jealous :1f923:")]),(12.5,[T1(CTA)])]),
6:(3.5,[(0,[T1("Grandpa vs. the 40-minute|checkout line :1f62e-200d-1f4a8:")]),(3.5,[T1("Wait for it... :1f440:")]),(5.5,[T1("His cane is a CHAIR :1f923::1fa91:")]),(12.5,[T1(CTA)])]),
5:(3.5,[(0,[T1("Grandpa vs. the 40-minute|checkout line :1f62e-200d-1f4a8:")]),(3.5,[T1("Wait for it... :1f440:")]),(5.5,[T1("His cane is a CHAIR :1f923::1fa91:")]),(12.5,[T1(CTA)])]),
4:(3.0,[(0,[T1("Hour 2 in line at|the theme park :1f62e-200d-1f4a8:")]),(3.0,[T1("Grandma came prepared :1f60f::1f9af:")]),(9,[T1("No sharing :1f923::1fa91:")]),(12.5,[T1(CTA)])]),
}
CAP=41
for n in [int(a) for a in sys.argv[1:]] or sorted(V):
    cut,segs=V[n]; vid=f"{R}/video{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",vid]))
    inputs=["-i",vid,"-ss",str(max(0,CH-cut)),"-i",MUS]; fc=["[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[v0]"]; k=0
    for i,(t,ovs) in enumerate(segs):
        a=t; b=segs[i+1][0] if i+1<len(segs) else dur+1
        for j,(txt,cy,al) in enumerate(ovs):
            p=f"{TMP}/v{n}_{i}_{j}.png"; subprocess.run(["python3",T,p,str(cy),str(CAP),txt,al,"0.135"],check=True)
            inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a},{b-0.001})'[v{k+1}]"); k+=1
    fc.append(f"[0:a]aresample=48000,volume=1.3[a0];[1:a]aresample=48000,volume=0.6,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",str(dur),"-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,flush=True)
