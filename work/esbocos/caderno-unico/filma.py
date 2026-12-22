import sys,os,subprocess; sys.path.insert(0,'/tmp'); from foto import abre
FPS=30; FIM=33.0
def f(g):
    fotos=sys.argv[1]=='fotos'
    for p in ('d','d4'): g.add_script_tag(path='/tmp/%s.js'%p)
    g.evaluate("()=>window.__LF.setView('central')"); g.evaluate('async()=>{await document.fonts.load("500 20px \\"Lápis da Stella\\"");await document.fonts.load("700 20px \\"Tinta da Stella\\"")}')
    g.evaluate("()=>window.__stellaEsboco(Object.assign(ESTADO(undefined),{caderno:CADERNO.slice(1),fora:'reviu 14 erros'}))"); g.wait_for_timeout(900)
    g.evaluate("""async()=>{ window.T=0; const P=document.querySelector('.stPalco'); window.IM={}; for(const c of ['planta','desenhando']){IM[c]=[];for(let i=1;i<=120;i++){const m=new Image();m.src='/f/'+c+'-'+String(i).padStart(3,'0')+'.jpg';await m.decode();IM[c].push(m.src)}}
      const mk=()=>{const im=document.createElement('img');im.style.cssText='position:absolute;inset:0;width:1280px;height:720px;max-width:none';P.insertBefore(im,P.querySelector('.stVidro'));return im}; window.A=mk();window.B=mk();
      const d=document.createElement('i');d.id='dedo';d.style.cssText='position:fixed;z-index:99999;width:44px;height:44px;margin:-22px;border-radius:50%;background:rgba(255,255,255,.35);border:2px solid rgba(255,255,255,.8);opacity:0;pointer-events:none';document.body.appendChild(d); const ex=document.createElement('div');ex.id='ex';ex.textContent='PROPOSTA · o desenho é um exemplo do Claudinho';ex.style.cssText='position:fixed;top:0;left:0;right:0;height:22px;font:600 11.5px/22px Inter,sans-serif;text-align:center;background:#e6c98a;color:#231a08;z-index:99998';document.body.appendChild(ex);
      const an=Element.prototype.animate; window.AN=[]; Element.prototype.animate=function(k,o){const a=an.call(this,k,o);a.pause();AN.push({a,t:T,d:(o&&o.duration)||o});return a};
      window.passo=(t,k,mix)=>{T=t*1000;AN=AN.filter(x=>{const u=T-x.t;if(u>=x.d){x.a.finish();return false}x.a.currentTime=u;return true});const i=Math.floor(k*24/30)%120;A.src=IM.planta[i];B.src=IM.desenhando[i];B.style.opacity=mix}}""")
    Q=g.evaluate("[CADERNO[0].quero.length,MAOLAPIS,MAOCOR]"); L0,L1,C1=2.0,(4.0,12.5),(13.0,21.5)
    def mao(t):
        if t<L0: return None
        if t<L1[0]: return min(Q[0],Q[0]*(t-L0)/1.7)
        if t<L1[1]: return Q[0]+Q[1]*(t-L1[0])/(L1[1]-L1[0])
        if t<C1[0]: return Q[0]+Q[1]
        return Q[0]+Q[1]+Q[2]*min(1,(t-C1[0])/(C1[1]-C1[0]))
    TOQUE=[(23.6,'[data-act=cdIr]'),(26.2,'.ljJn .nvL:nth-child(4)'),(28.6,'[data-act=cdVira][data-id="1"]')]
    out=None if fotos else subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','/tmp/tmp-v4.mp4'],stdin=-1)
    ded=None; F={int(x*FPS) for x in (1,3,8,17,22.5,25.2,27.6,30)}; ult=None
    for k in range(int(FIM*FPS)):
        t=k/FPS; m=mao(t)
        if t<22 and m is not None and m!=ult: g.evaluate("m=>window.__stellaEsboco(ESTADO(m))",m); ult=m
        g.evaluate("([t,k,m])=>passo(t,k,m)",[t,k,max(0,min(1,(t-L0)/.8))])
        for tt,a in TOQUE:
            u=t-tt
            if -.35<=u<=.45:
                if ded is None or ded[0]!=tt: ded=[tt,g.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+Math.min(r.width/2,120),r.top+r.height/2]}",a),False]
                g.evaluate("([x,y,o])=>{const d=document.getElementById('dedo');d.style.left=x+'px';d.style.top=y+'px';d.style.opacity=o}",ded[1]+[max(0,min(1,(u+.35)/.15,(.45-u)/.25))])
                if u>=0 and not ded[2]: ded[2]=True; g.evaluate("s=>document.querySelector(s).click()",a); print(round(t,1),a)
        if fotos:
            if k in F: g.screenshot(path='/tmp/fc/w-%04d.png'%k)
        else: out.stdin.write(g.screenshot(type='jpeg',quality=92))
    if out: out.stdin.close(); assert out.wait()==0; os.replace('/tmp/tmp-v4.mp4','/tmp/fo/o-caderno-unico-e-o-desenho.mp4')
abre('/tmp/cen/www',8812,f,s=2.8125)
