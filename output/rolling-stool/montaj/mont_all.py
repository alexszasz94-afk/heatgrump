# Rebuilds the 8 finals: Apple emoji, music "This Will Be", chorus (31.6 s) on the first cut.
import subprocess,os,sys
R="/home/user/heatgrump/output/rolling-stool"; T="/home/user/heatgrump/workflow-ugc/scripturi/txt_ref.py"
MUS="/home/user/heatgrump/heatgrump-studio/music/other/this-will-be.mp3"; CH=31.6
TMP="/tmp/claude-0/s/162322088676/scratchpad/txt"; os.makedirs(TMP,exist_ok=True)
CTA=["Comment \u201cGLIDE\u201d if|you want one! :1f49a:"]
def T1(s,cy=0.205): return (s,cy,"center")
# each video: cut time, list of (start, [overlays]); overlay=(text,cy,align)
V={
1:(2.5,[(0,[T1("\u201cI can\u2019t clean anymore..|my back is done :1f616:\u201d",0.178),("Me:",0.328,"left")]),(10,[T1("No more back pain :1f979::2728:",0.20)]),(12.5,[T1(CTA[0])])]),
8:(2.5,[(0,[T1("\u201cI can\u2019t clean anymore..|my back is done :1f616:\u201d",0.178),("Me:",0.328,"left")]),(10,[T1("No more back pain :1f979::2728:",0.20)]),(12.5,[T1(CTA[0])])]),
7:(3,[(0,[T1("The Problem :1f616:",0.198)]),(3,[T1("Vs...",0.198)]),(4.5,[T1("Solution :1f60d::1f44c:",0.198)]),(10.5,[T1("No more kneeling :1f64c::1f9fd:",0.198)]),(13,[T1(CTA[0])])]),
2:(3,[(0,[T1("Found this in the|cleaning aisle... :1f440:",0.20)]),(8,[T1("Now I clean|sitting down :1f62e-200d-1f4a8::1f9fc:",0.20)]),(12.5,[T1(CTA[0])])]),
3:(3,[(0,[T1("Cleaning under the table|with a toddler :1f629:",0.20)]),(3,[T1("Mom hack I wish|I knew sooner :1f9fc:",0.20)]),(12.5,[T1(CTA[0])])]),
4:(3.5,[(0,[T1("Grandpa\u2019s knees vs.|washing the truck :1f629:",0.20)]),(3.5,[T1("He hasn\u2019t kneeled since :1f602:",0.20)]),(13.2,[T1(CTA[0])])]),
5:(2,[(0,[T1("POV: all the baseboards|in 5 minutes :1f9fc:",0.20)]),(12.5,[T1(CTA[0])])]),
6:(2.1,[(0,[T1("Cleaning enthusiasts|running to the store rn :1f3c3-200d-2640-fe0f::1f4a8:",0.20)]),(11.6,[T1(CTA[0])])]),
9:(2.5,[(0,[T1("\u201cI can\u2019t clean anymore..|my back is done :1f616:\u201d",0.178),("Me:",0.328,"left")]),(10,[T1("No more back pain :1f979::2728:",0.20)]),(12.5,[T1(CTA[0])])]),
10:(3,[(0,[T1("The Problem :1f616:",0.198)]),(3,[T1("Vs...",0.198)]),(4.5,[T1("Solution :1f60d::1f44c:",0.198)]),(10.5,[T1("No more kneeling :1f64c::1f9fd:",0.198)]),(13,[T1(CTA[0])])]),
11:(3,[(0,[T1("Grandma\u2019s knees vs.|her flower garden :1f629:",0.20)]),(3,[T1("Now she gardens|sitting down :1f33a::1f60c:",0.20)]),(13,[T1(CTA[0])])]),
12:(3,[(0,[T1("Bought this for cleaning... :1f9fc:",0.20)]),(3,[T1("he had other plans :1f644::1f602:",0.20)]),(12.5,[T1(CTA[0])])]),
13:(3,[(0,[T1("Got my mom the|weirdest gift :1f381::1f602:",0.20)]),(5,[T1("Now she won\u2019t|stop cleaning :1f62d:",0.20)]),(12.8,[T1(CTA[0])])]),
14:(3,[(0,[T1("Cleaning the bathroom|at 50 be like :1f629:",0.20)]),(3,[T1("Vs. now :1f60c::1f9fd:",0.20)]),(12.5,[T1(CTA[0])])]),
15:(3,[(0,[T1("Painting baseboards on|your knees be like :1f629:",0.20)]),(3,[T1("Work smarter|not harder :1f60e::1f3a8:",0.20)]),(12.5,[T1(CTA[0])])]),
16:(3,[(0,[T1("Brushing my dog|on the floor :1f629:",0.20)]),(3,[T1("Now we both|love brush day :1f436::1f49b:",0.20)]),(12.5,[T1(CTA[0])])]),
17:(3,[(0,[T1("The Problem :1f616:",0.198)]),(3,[T1("Vs...",0.198)]),(4.5,[T1("Solution :1f60d::1f44c:",0.198)]),(10.5,[T1("No more kneeling :1f64c::1f9fd:",0.198)]),(13,[T1(CTA[0])])]),
18:(4.5,[(0,[T1("I can\u2019t clean anymore..|my back is done :1f616:",0.189)]),(4.5,[T1("My sister: :1f923::1f6de:",0.17)]),(8.5,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.189)])]),
19:(4.5,[(0,[T1("I can\u2019t clean anymore..|my back is done :1f616:",0.189)]),(4.5,[T1("My sister: :1f923::1f6de:",0.17)]),(8.5,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.189)])]),
20:(2.1,[(0,[T1("Cleaning enthusiasts|running to the store rn :1f3c3-200d-2640-fe0f::1f4a8:",0.20)]),(11.6,[T1(CTA[0])])]),
21:(2.1,[(0,[T1("Cleaning enthusiasts|running to the store rn :1f3c3-200d-2640-fe0f::1f4a8:",0.20)]),(11.6,[T1(CTA[0])])]),
22:(3,[(0,[T1("Store employees when|the new stock arrives :1f602::1f6de:",0.20)]),(12.5,[T1(CTA[0])])]),
23:(2,[(0,[T1("DON\u2019T show this|to your mom :1f62d:",0.20)]),(12,[T1(CTA[0])])]),
24:(2,[(0,[T1("The perfect gift for moms|with back pain doesn\u2019t exi\u2014 :1f381::1f62d:",0.20)]),(12.3,[T1(CTA[0])])]),
25:(2.5,[(0,[T1("He walked in on me|cleaning like this :1f62d::1f602:",0.20)]),(12.3,[T1(CTA[0])])]),
26:(3,[(0,[T1("Bought it for cleaning..|he bought it for THIS :1f62d::1f602:",0.20)]),(12.3,[T1(CTA[0])])]),
27:(2.3,[(0,[T1("My dog does the|cleaning now :1f62d::1f436:",0.20)]),(8.8,[T1(CTA[0])])]),
28:(4,[(0,[T1("Me cleaning during my|husband\u2019s work call :1f62d::1f602:",0.20)]),(12.5,[T1(CTA[0])])]),
29:(3,[(0,[T1("\u201cI can\u2019t clean anymore my|back is done :1f616:\u201d",0.212),("Me:",0.343,"left")])]),
30:(3,[(0,[T1("\u201cI can\u2019t clean anymore my|back is done :1f616:\u201d",0.212),("Me:",0.343,"left")])]),
31:(3.8,[(0,[T1("Daughters DON\u2019T walk...|RUN to Target! :1f602::1f9fd:",0.184)]),(3.8,[T1("Jk! We actually|make them! :1f49a:",0.184)]),(6.95,[T1("It\u2019s a rolling stool designed|to clean low places :1f49a:",0.184)]),(9.55,[T1("Comment \u201cGLIDE\u201d to get|yours! :1f60d::1f9fd:",0.184)])]),
32:(4,[(0,[T1("Daughters DON\u2019T walk...|RUN to Target! :1f602::1f9fd:",0.184)]),(4,[T1("Jk! We actually|make them! :1f49a:",0.184)]),(7,[T1("It\u2019s a rolling stool designed|to clean low places :1f49a:",0.184)]),(9.5,[T1("Comment \u201cGLIDE\u201d to get|yours! :1f60d::1f9fd:",0.184)])]),
33:(3.3,[(0,[T1("Every mom over 50|NEEDS this :1f62d:",0.22)]),(5.2,[T1("No more back pain :1f9fd::1f60c:",0.22)]),(8,[T1("Comment \u201cGLIDE\u201d for|the link :1f970:",0.22)])]),
34:(4.5,[(0,[T1("I can\u2019t clean anymore..|my back is done :1f616:",0.189)]),(4.5,[T1("My sister: :1f923::1f6de:",0.17)]),(8.5,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.189)])]),
35:(4.5,[(0,[T1("I can\u2019t clean anymore..|my back is done :1f616:",0.189)]),(4.5,[T1("My wife: :1f923::1f6de:",0.17)]),(8.5,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.189)])]),
36:(4.5,[(0,[T1("I can\u2019t clean anymore..|my back is done :1f616:",0.189)]),(4.5,[T1("My mom: :1f923::1f6de:",0.17)]),(8.5,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.189)])]),
37:(2.1,[(0,[T1("Cleaning enthusiasts|running to the store rn :1f3c3-200d-2640-fe0f::1f4a8:",0.20)]),(11.6,[T1(CTA[0])])]),
38:(2.1,[(0,[T1("Cleaning enthusiasts|running to the store rn :1f3c3-200d-2640-fe0f::1f4a8:",0.20)]),(11.6,[T1(CTA[0])])]),
39:(3.6,[(0,[T1("Painting baseboards|to save $900 :1f629:",0.283)]),(3.6,[T1("My back got wheels :1f602::1f6de:",0.19)]),(7.2,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.184)])]),
40:(3.6,[(0,[T1("Painting baseboards|to save $900 :1f629:",0.283)]),(3.6,[T1("My back got wheels :1f602::1f6de:",0.19)]),(7.2,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.184)])]),
41:(3.6,[(0,[T1("Painting baseboards|to save $900 :1f629:",0.283)]),(3.6,[T1("My back got wheels :1f602::1f6de:",0.19)]),(7.2,[T1("Comment \u201cGLIDE\u201d|if you need one! :1f9fd::1f49a:",0.184)])]),
}
# per-video overrides: (music, start, cap, music_vol, raw_vol, max_dur)
OVR={39:("/home/user/heatgrump/heatgrump-studio/music/other/paint900-reel-audio.mp3",0,50,1.0,0.3,10.2),40:("/home/user/heatgrump/heatgrump-studio/music/other/paint900-reel-audio.mp3",0,50,1.0,0.3,10.2),41:("/home/user/heatgrump/heatgrump-studio/music/other/paint900-reel-audio.mp3",0,50,1.0,0.3,10.2),34:("/home/user/heatgrump/heatgrump-studio/music/other/scoot-reel-audio.mp3",0,50,1.0,0.4,10.46),35:("/home/user/heatgrump/heatgrump-studio/music/other/scoot-reel-audio.mp3",0,50,1.0,0.4,10.46),36:("/home/user/heatgrump/heatgrump-studio/music/other/scoot-reel-audio.mp3",0,50,1.0,0.4,10.46),33:("/home/user/heatgrump/heatgrump-studio/music/other/mom50-reel-audio.mp3",0,50,1.0,0.4,9.64),31:("/home/user/heatgrump/heatgrump-studio/music/other/ride-reel-audio.mp3",0,41,1.0,0.4,13.3),32:("/home/user/heatgrump/heatgrump-studio/music/other/ride-reel-audio.mp3",0,41,1.0,0.4,13.3),29:("/home/user/heatgrump/heatgrump-studio/music/other/glidella-reel-audio.mp3",0,48,1.0,0.4,13.07),30:("/home/user/heatgrump/heatgrump-studio/music/other/glidella-reel-audio.mp3",0,48,1.0,0.4,13.07),18:("/home/user/heatgrump/heatgrump-studio/music/other/scoot-reel-audio.mp3",0,50,1.0,0.4,10.46),19:("/home/user/heatgrump/heatgrump-studio/music/other/scoot-reel-audio.mp3",0,50,1.0,0.4,10.46)}
CAP=41
for n in [int(a) for a in sys.argv[1:]] or sorted(V):
    cut,segs=V[n]; vid=f"{R}/video{n}/raw_cut.mp4" if os.path.exists(f"{R}/video{n}/raw_cut.mp4") else f"{R}/video{n}/raw.mp4"; out=f"{R}/montaj/video{n}_FINAL.mp4"
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",vid]))
    mus,ms,cap,mv,rv,md=OVR.get(n,(MUS,max(0,CH-cut),41,0.6,1.3,999)); dur=min(dur,md)
    inputs=["-i",vid,"-ss",str(ms),"-i",mus]; fc=["[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[v0]"]; k=0
    for i,(t,ovs) in enumerate(segs):
        a=t; b=segs[i+1][0] if i+1<len(segs) else dur+1
        for j,(txt,cy,al) in enumerate(ovs):
            p=f"{TMP}/v{n}_{i}_{j}.png"; subprocess.run(["python3",T,p,str(cy),str(cap),txt,al,"0.17" if n in (29,30) else "0.135"],check=True)
            inputs+=["-i",p]; fc.append(f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a},{b-0.001})'[v{k+1}]"); k+=1
    fc.append(f"[0:a]aresample=48000,volume={rv}[a0];[1:a]aresample=48000,volume={mv},afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{k}]","-map","[ao]","-t",str(dur),"-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
    print("ok",n,flush=True)
