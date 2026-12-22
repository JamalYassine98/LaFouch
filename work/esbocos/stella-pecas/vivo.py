"""O ritmo do celular: passos irregulares; acha o quadro que aparece diferente e volta (o pisca-pisca que o video nao mostra).   python3 vivo.py quadros_por_segundo semente inicio fim pagina.html folha.jpg [chamar_aos,chamar_aos]"""
import sys,base64,numpy as np,cv2,random
from playwright.sync_api import sync_playwright
hz,seed,t0,t1=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); random.seed(seed); CH=[float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else []
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport=dict(width=960,height=540)); g.goto('file://'+sys.argv[5]+''); g.wait_for_timeout(2500)
    g.evaluate("""()=>{const e=document.querySelector('openbone-player'); document.body.replaceChildren(e); document.body.style.cssText='margin:0'; e.style.cssText='position:fixed;left:0;top:0;width:960px;height:540px;max-width:none;border:0'}"""); g.wait_for_timeout(2500); g.evaluate("()=>{window.P=document.querySelector('openbone-player').player;P.pause();window.ela=vida(P.instance,MEDIDAS)}")
    t=0; F=[]; T=[]
    while t<t1:
        if CH and t>=CH[0]: CH.pop(0); g.evaluate("()=>ela.chamar()")
        d=1/hz*(random.choice([1,1,1,1,1.3,.7,2]) if seed else 1); g.evaluate("(d)=>P.instance.advance(d)",d); t+=d
        if t>=t0: F.append(cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate("()=>{P.draw();return P.opts.canvas.toDataURL('image/jpeg',.92)}").split(',')[1]),np.uint8),1)); T.append(t)
    b.close()
G=[cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.2).astype(np.float32) for f in F]; R=[]
for i in range(1,len(G)-1):
    e=np.minimum(np.abs(G[i]-G[i-1]),np.abs(G[i]-G[i+1])); e*=((G[i]-G[i-1])*(G[i]-G[i+1])>0); R.append((float((e>14).sum()),i))
R.sort(reverse=True); print(hz,seed,'quadros',len(F),'piores:',[(int(a),round(T[i],3)) for a,i in R[:12]])
o=[np.hstack([cv2.resize(F[i+k][20:480,250:760],(360,325)) for k in(-1,0,1)]) for a,i in R[:5]]; cv2.imwrite(sys.argv[6],np.vstack(o))
