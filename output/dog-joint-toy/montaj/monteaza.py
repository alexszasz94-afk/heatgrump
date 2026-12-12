# python3 monteaza.py sursa.mp4 iesire.mp4 "a-b:vol,a-b:vol,..."  (ultimul segment primește „Link In Bio”)
import sys,subprocess
src,out,segs=sys.argv[1],sys.argv[2],[s.split(':') for s in sys.argv[3].split(',')]
D="/home/user/heatgrump/output/dog-joint-toy/montaj"
W,H=720,1280
f=[];lab=''
for i,(r,v) in enumerate(segs):
    a,b=r.split('-')
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,fps=30[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,volume={v}[a{i}]")
    lab+=f"[v{i}][a{i}]"
f.append(f"{lab}concat=n={len(segs)}:v=1:a=1[v][a]")
tmp=out.replace('.mp4','_ft.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-c:a','aac','-ar','48000','-ac','2',tmp],check=True)
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',tmp]))
la,lb=segs[-1][0].split('-'); t5=dur-(float(lb)-float(la))
fc=(f"[0:v][1:v]overlay=enable='lt(t,{t5})':shortest=1[x];[x][2:v]overlay=enable='gte(t,{t5})':shortest=1[v];"
    f"[3:a]volume=0.55,afade=t=out:st={dur-0.6}:d=0.6[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-loop','1','-i',f'{D}/text_top.png','-loop','1','-i',f'{D}/text_linkinbio.png','-ss','0.4','-i',f'{D}/boombastic.mp3',
  '-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(dur),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print(round(dur,2))
