# IDEIAS 19 · "Ver a peça" SOBE de baixo (o par da camada que desce do topo, aprovada 29/11) e "‹ Provador" desce de volta → ../esboco-B2-ver-a-peca-sobe.mp4
import os,subprocess; from PIL import Image, ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__)); D='/tmp/sobe'; os.makedirs(D,exist_ok=True)
for f in os.listdir(D): os.remove(os.path.join(D,f))
def bz(x1,y1,x2,y2):
  def f(x):
    lo,hi=0.,1.
    for _ in range(40):
      t=(lo+hi)/2; xt=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3
      lo,hi=(t,hi) if xt<x else (lo,t)
    return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3
  return f
E=bz(.165,.84,.44,1)
A=Image.open(AQ+'/provador.png').convert('RGB'); B=Image.open(AQ+'/peca.png').convert('RGB'); W,H=A.size; S=W/390
bg=B.getpixel((10,int(H*.55))); FUNDO=Image.new('RGB',(W,H),bg)
t1=[float(x) for x in open(AQ+'/toque1.txt').read().split()]; t2=[float(x) for x in open(AQ+'/toque2.txt').read().split()]
fps=30; dur=6.0
def cl(x): return max(0.,min(1.,x))
for k in range(int(dur*fps)):
  t=k/fps
  if t<1.3: y=H; c=0
  elif t<2.0: p=E(cl((t-1.3)/0.7)); y=round(H*(1-p)); c=cl((t-1.55)/0.45)
  elif t<3.8: y=0; c=1
  elif t<4.0: y=0; c=1-cl((t-3.8)/0.2)
  elif t<4.7: p=E(cl((t-4.0)/0.7)); y=round(H*p); c=0
  else: y=H; c=0
  fr=A.copy()
  if y<H:
    sh=Image.blend(FUNDO,B,c) if c<1 else B
    fr.paste(sh.crop((0,0,W,H-y)),(0,y))
    lin=1-cl((t-2.0)/0.2) if t<3.8 else (1 if t<4.7 else 0)
    if lin>0 and y>0 or (1.3<=t<2.2):
      d=ImageDraw.Draw(fr,'RGBA'); a=int(255*(lin if t<3.8 else 1)); d.rectangle((0,y,W,y+int(2*S)-1),fill=(90,36,67,a))
  for (tt,(x0,y0)) in [(1.0,t1),(3.55,t2)]:
    if tt<=t<tt+0.5:
      q=(t-tt)/0.5; r=(10+30*q)*S; d=ImageDraw.Draw(fr,'RGBA'); X,Y=x0*S,y0*S; d.ellipse((X-r,Y-r,X+r,Y+r),fill=(42,31,39,int(46*(1-q))))
  fr.save(D+'/%05d.png'%k)
out=os.path.join(AQ,'..','esboco-B2-ver-a-peca-sobe.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
