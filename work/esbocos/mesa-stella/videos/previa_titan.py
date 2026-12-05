# Prévia do Semp: cenas emendadas com pausa no quadro neutro e esmaecimento curto (camadas 1 e 5).
import subprocess
seq=[('parado','parado',1.2),('parado2','parado',0.6),('ouvindo','ouvindo (você falando)',0.4),('pensando','pensando',0.3),('satisfeito','satisfeito (as contas fecharam)',1.0),('parado','parado',0.8)]
F='/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf';X=0.4
ins=[];fl=[]
for i,(k,t,p) in enumerate(seq):
    ins+=['-i',k+'.mp4']
    fl.append(f"[{i}:v]tpad=stop_mode=clone:stop_duration={p},drawtext=fontfile={F}:text='{t}':x=(w-tw)/2:y=h-38:fontsize=22:fontcolor=white@0.85:box=1:boxcolor=black@0.45:boxborderw=8,settb=AVTB,fps=24[v{i}]")
dur=[8+p for _,_,p in seq];acc=dur[0];prev='v0'
for i in range(1,len(seq)):
    off=acc-X;fl.append(f"[{prev}][v{i}]xfade=transition=fade:duration={X}:offset={off:.2f}[x{i}]");prev=f'x{i}';acc=acc+dur[i]-X
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map',f'[{prev}]','-an','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart','previa-titan.mp4'],check=True)
