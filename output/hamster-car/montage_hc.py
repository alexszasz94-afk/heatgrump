# usage: hcmontage.py <gen.mp4> <orig.mp4> <out.mp4> "<text>" [y] [size]
import sys, subprocess, tempfile, os
sys.path.insert(0,'/home/user/heatgrump/heatgrump-studio/engine'); import montage as m
g,o,out,text=sys.argv[1:5]; y=float(sys.argv[5]) if len(sys.argv)>5 else 0.085; size=int(sys.argv[6]) if len(sys.argv)>6 else 60
d=tempfile.mkdtemp(); png=os.path.join(d,'t.png'); m.text_png(text,png,size=size,y0=y)
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]))
subprocess.run(['ffmpeg','-v','error','-y','-i',g,'-i',o,'-i',png,'-filter_complex',
 f'[0:v]scale=1080:1920,fps=30,setsar=1[v];[v][2:v]overlay=0:0,trim=0:{dur:.3f},setpts=PTS-STARTPTS[vo];[1:a]atrim=0:{dur:.3f},afade=t=out:st={dur-0.4:.3f}:d=0.4[ao]',
 '-map','[vo]','-map','[ao]','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print(out)
