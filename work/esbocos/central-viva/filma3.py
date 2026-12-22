import sys,os,json,subprocess; sys.path.insert(0,'/tmp'); from foto import abre
Q=json.loads(open('/tmp/q.json',encoding='utf-8').read()); FPS=30; FIM=30.0
FEZ={'estudar':'Foi estudar','parar_estudos':'Parou os estudos','memoria':'Consultou a memória','maos':'Mexeu no celular','tela':'Olhou o que foi aprovado','confere_tela':'Conferiu a tela','andamento':'Olhou o andamento','esboco_montavel':'Foi fazer um esboço'}
# as mensagens que o PC mandaria, na hora em que ela de fato respondeu
M=[]; t=1.2
def base(i,c,b): return dict(aula='a fala montada',nome='Fazer o que foi mandado',faz='prova',rodada=2,total=64,certas=c,antes=b,feitas=i)
c0,b0=7,6
for i,de,f,e,r,fe,ti,s,ok,c,b,o in Q:
    M.append((t,dict(base(i,c0,b0),fase='pergunta',de=de,f=f))); t+=s
    fez=FEZ.get(fe) or ('Pediu ajuda ao motor' if ti=='subir' else 'Só respondeu')
    M.append((t,dict(base(i+1,c,b),fase='resposta',de=de,f=f,e=e,r=r,fez=fez,g=(o[:1].upper()+o[1:]+'.') if not ok else '',c=bool(ok),s=s))); c0,b0=c,b
TOQUE=[(14.0,'[data-act=cdErradas]'),(18.0,'swipe'),(22.0,'[data-act=cdErradas]'),(25.6,'.cdVivo')]
def f(g):
    fotos=sys.argv[1]=='fotos'
    g.add_script_tag(path='/tmp/d.js'); g.evaluate("()=>window.__LF.setView('central')"); g.wait_for_timeout(300); g.evaluate("()=>window.__stellaEsboco(Object.assign({},D.livre,{estudo:null}))"); g.wait_for_timeout(800)
    g.evaluate("""async(n)=>{ await document.fonts.load('500 20px "Lápis da Stella"'); await document.fonts.load('700 20px "Tinta da Stella"');
      window.T=0; Date.now=()=>1e12+T; window.setInterval=(f,ms)=>{const o={f,ms,p:T};(window.IV=window.IV||new Map()).set(++window.IVn||(window.IVn=1e6),o);return window.IVn}; const ci=window.clearInterval; window.clearInterval=i=>{IV&&IV.delete(i)||ci(i)}; window.IV=new Map(); window.IVn=1e6;
      const P=document.querySelector('.stPalco'); window.IM=[]; for(const c of ['planta','anotando'])for(let i=1;i<=120;i++){const m=new Image();m.src='/f/'+c+'-'+String(i).padStart(3,'0')+'.jpg';await m.decode();IM.push(m.src)}
      const im=document.createElement('img');im.id='qd';im.style.cssText='position:absolute;inset:0;width:1280px;height:720px;max-width:none';P.insertBefore(im,P.querySelector('.stVidro'));
      const d=document.createElement('i');d.id='dedo';d.style.cssText='position:fixed;z-index:99999;width:44px;height:44px;margin:-22px;border-radius:50%;background:rgba(255,255,255,.35);border:2px solid rgba(255,255,255,.8);opacity:0;pointer-events:none';document.body.appendChild(d);
      const an=Element.prototype.animate; window.AN=[]; Element.prototype.animate=function(k,o){const a=an.call(this,k,o);a.pause();AN.push({a,t:T,d:(o&&o.duration)||o});return a};
      window.passo=(dt,k,livre)=>{T+=dt;for(const [i,o] of [...IV]){if(T-o.p>=o.ms-1){o.p=T;o.f()}}AN=AN.filter(x=>{const u=T-x.t;if(u>=x.d){x.a.finish();return false}x.a.currentTime=u;return true});im.src=IM[(livre?0:120)+Math.floor(k*24/30)%120]}}""",1)
    out=None
    if not fotos: out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','/tmp/tmp-v.mp4'],stdin=-1)
    mi=0; ti=0; dedo=None; F={int(x*FPS) for x in (2.0,3.9,7.0,14.6,18.6,22.6,26.5)}
    for k in range(int(FIM*FPS)):
        t=k/FPS
        while mi<len(M) and M[mi][0]<=t: g.evaluate("d=>window.__stellaChegou(d)",M[mi][1]); mi+=1
        g.evaluate("([a,b,l])=>passo(a,b,l)",[1000/FPS,k,t<1.2])
        for tt,alvo in TOQUE:
            u=t-tt
            if -.35<=u<=.45:
                if dedo is None or dedo[0]!=tt:
                    r=g.evaluate("s=>{const r=document.querySelector(s=='swipe'?'.cdTx':s).getBoundingClientRect();return [r.left+(s=='swipe'?r.width*.2:r.width/2),r.top+r.height/2,r.width]}",alvo); dedo=(tt,r,False)
                x,y,w=dedo[1]
                if alvo=='swipe': x+=w*.6*max(0,min(1,(u+.25)/.35))
                g.evaluate("([x,y,o])=>{const d=document.getElementById('dedo');d.style.left=x+'px';d.style.top=y+'px';d.style.opacity=o}",[x,y,max(0,min(1,(u+.35)/.15,(.45-u)/.25))])
                if u>=(.1 if alvo=='swipe' else 0) and not dedo[2]:
                    dedo=(tt,dedo[1],True)
                    if alvo=='swipe': g.evaluate("""()=>{const L=document.querySelector('.cdTx'),r=L.getBoundingClientRect(),m=(x)=>new Touch({identifier:1,target:L,clientX:x,clientY:r.top+60});L.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,touches:[m(r.left+40)],changedTouches:[m(r.left+40)]}));L.dispatchEvent(new TouchEvent('touchend',{bubbles:true,touches:[],changedTouches:[m(r.left+220)]}))}""")
                    else: g.evaluate("s=>document.querySelector(s).click()",alvo)
                    print(round(t,2),alvo,g.evaluate("document.querySelector('.cdPe span,.cdPe .cdVivo').textContent+' | '+document.querySelector('.cdPg:not(.vira) .cdQ').textContent"))
        if fotos:
            if k in F: g.screenshot(path='/tmp/fc/v-%04d.png'%k)
        else: out.stdin.write(g.screenshot(type='jpeg',quality=92))
    print('no fim',g.evaluate("[S=document.querySelector('.stConta').textContent,document.querySelector('.cdQ').textContent]"),'chegaram',mi)
    if out: out.stdin.close(); assert out.wait()==0; os.replace('/tmp/tmp-v.mp4','/tmp/fo/caneta-no-tempo-dela.mp4')
ln='/tmp/cen/www/f'
if not os.path.lexists(ln): os.symlink('/tmp/vid/f',ln)
abre('/tmp/cen/www',8805,f,s=2.8125)
