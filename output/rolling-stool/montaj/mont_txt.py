# mont_txt.py out.mp4 video.mp4 music.mp3 music_start mute(0/1) "t0;text;emo1,emo2" "t1;text;emo" ...
# text segments: each lasts until the next one starts (last one until end). Style = txt_original, one line, small, top.
import sys,subprocess,os,tempfile
out,vid,mus,ms,mute=sys.argv[1:6]; segs=[s.split(";") for s in sys.argv[6:]]
T="/home/user/heatgrump/workflow-ugc/scripturi/txt_original.py"; tmp=tempfile.mkdtemp()
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",vid]))
inputs=["-i",vid,"-ss",ms,"-i",mus]; fc=["[0:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1[v0]"]
for i,(t,txt,emo) in enumerate(segs):
    p=f"{tmp}/t{i}.png"; subprocess.run(["python3",T,"1080","1920",p,"0.1063","33","700",txt,emo],check=True,stdout=subprocess.DEVNULL)
    inputs+=["-i",p]; a=float(t); b=float(segs[i+1][0]) if i+1<len(segs) else dur+1
    fc.append(f"[v{i}][{i+2}:v]overlay=0:0:enable='between(t,{a},{b-0.001})'[v{i+1}]")
va="0" if mute=="1" else "1.4"
fc.append(f"[0:a]aresample=48000,volume={va}[a0];[1:a]aresample=48000,volume=0.55,afade=t=out:st={dur-1}:d=1[m];[a0][m]amix=inputs=2:duration=first:normalize=0[ao]")
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[v{len(segs)}]","-map","[ao]","-t",str(dur),"-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac",out],check=True)
print(out)
