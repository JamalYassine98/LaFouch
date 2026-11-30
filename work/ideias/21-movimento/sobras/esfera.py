# Põe a animação APROVADA da esfera (v93, fios no sentido horário, contínua) em cada quadro de um vídeo de esboço.
# O navegador do kit não toca H.264, então a esfera aparecia parada; aqui cada quadro recebe o quadro certo do v93 (24 q/s → 30 q/s).
import sys,os,glob
from PIL import Image,ImageDraw
V93='/home/claude/lf-sync/work/ideias/18-inicio-inteiro/atendente-esfera/botao-final-v93-224.mp4'
def aplica(pasta,cx=695,cy=1604,d=108,fps=30,t0=0.0):
  tmp='/tmp/v93'; os.makedirs(tmp,exist_ok=True)
  if not os.path.exists(tmp+'/0001.png'): os.system(f"ffmpeg -loglevel error -y -i {V93} {tmp}/%04d.png")
  fr=sorted(glob.glob(tmp+'/*.png')); n=len(fr); S=4
  m=Image.new('L',(d*S,d*S),0); ImageDraw.Draw(m).ellipse((0,0,d*S-1,d*S-1),fill=255); m=m.resize((d,d),Image.LANCZOS)
  cache={}
  for k,f in enumerate(sorted(glob.glob(pasta+'/*.png'))):
    i=int(((t0+k/fps)*24))%n
    if i not in cache: cache[i]=Image.open(fr[i]).convert('RGB').resize((d,d),Image.LANCZOS)
    im=Image.open(f).convert('RGB'); im.paste(cache[i],(cx-d//2,cy-d//2),m); im.save(f)
if __name__=='__main__': aplica(sys.argv[1])
