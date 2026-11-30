# IDEIAS 19 · regra de movimento (dono 30/11 01:16–01:18): abrir no lugar (tamanho ideal ⌄), páginas pela DIREITA (Comparar e Ver a peça) e voltar pela direita com "‹ destino"
# → ../esboco-B2-movimento-provador.mp4 · quadro a quadro, sobre as fotos paradas do esboço (fotos.py)
import os,subprocess; from PIL import Image, ImageDraw, ImageEnhance
AQ=os.path.dirname(os.path.abspath(__file__)); D='/tmp/mov'; os.makedirs(D,exist_ok=True)
for f in os.listdir(D): os.remove(os.path.join(D,f))
def bz(x1,y1,x2,y2):
  def f(x):
    lo,hi=0.,1.
    for _ in range(40):
      t=(lo+hi)/2; xt=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3
      lo,hi=(t,hi) if xt<x else (lo,t)
    return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3
  return f
E=bz(.165,.84,.44,1); cl=lambda x:max(0.,min(1.,x))
PV=Image.open(AQ+'/provador.png').convert('RGB'); MD=Image.open(AQ+'/medidas.png').convert('RGB'); CP=Image.open(AQ+'/comparar.png').convert('RGB'); PC=Image.open(AQ+'/peca.png').convert('RGB')
W,H=PV.size; S=W/390
p=[float(x) for x in open(AQ+'/pos.txt').read().split()]; cmp=(p[0],p[1]); fa=p[2]; tam=(p[3],p[4]); fb=p[5]; volc=(p[6],p[7])
vp=[float(x) for x in open(AQ+'/toque1.txt').read().split()]; vv=[float(x) for x in open(AQ+'/toque2.txt').read().split()]
def medidas(q):  # q 0 = combinam · 1 = tamanho aberto: só a folha troca, num esmaecer cruzado suave (sem passar por tela vazia)
  y0=int(min(fa,fb)*S); fr=PV.copy()
  A=PV.crop((0,y0,W,H)); B=MD.crop((0,y0,W,H))
  fr.paste(Image.blend(A,B,cl(q)),(0,y0)); return fr
def empurra(velha,nova,q,volta=False):  # página nova entra pela direita; a antiga anda 30% e escurece de leve · volta = mesma curva, mesmo tempo
  e=1-E(q) if volta else E(q); fr=Image.new('RGB',(W,H),'white')
  v=ImageEnhance.Brightness(velha).enhance(1-0.12*e); fr.paste(v,(int(-0.3*W*e),0))
  x=int(W*(1-e)); fr.paste(nova,(x,0))
  if 0<e<1: ImageDraw.Draw(fr).rectangle((x,0,x+int(2*S)-1,H),fill=(90,36,67))
  return fr
SEQ=[]  # (início, fim, função)
def toque(fr,t,t0,pos):
  if t0<=t<t0+0.5:
    q=(t-t0)/0.5; r=(10+30*q)*S; d=ImageDraw.Draw(fr,'RGBA'); X,Y=pos[0]*S,pos[1]*S; d.ellipse((X-r,Y-r,X+r,Y+r),fill=(42,31,39,int(46*(1-q))))
  return fr
fps=30; dur=11.0
for k in range(int(dur*fps)):
  t=k/fps
  if t<1.0: fr=medidas(0)
  elif t<1.45: fr=medidas(E((t-1.0)/0.45))
  elif t<2.8: fr=medidas(1)
  elif t<3.25: fr=medidas(1-E((t-2.8)/0.45))
  elif t<4.2: fr=medidas(0)
  elif t<4.9: fr=empurra(PV,CP,(t-4.2)/0.7)
  elif t<6.2: fr=CP.copy()
  elif t<6.9: fr=empurra(PV,CP,(t-6.2)/0.7,True)
  elif t<7.4: fr=PV.copy()
  elif t<8.1: fr=empurra(PV,PC,(t-7.4)/0.7)
  elif t<9.4: fr=PC.copy()
  elif t<10.1: fr=empurra(PV,PC,(t-9.4)/0.7,True)
  else: fr=PV.copy()
  for t0,pos in [(0.75,tam),(2.55,tam),(3.95,cmp),(5.95,volc),(7.15,vp),(9.15,vv)]: fr=toque(fr,t,t0,pos)
  fr.save(D+'/%05d.png'%k)
out=os.path.join(AQ,'..','esboco-B2-movimento-provador.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
