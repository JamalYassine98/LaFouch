# IDEIAS 19 · "Rosto oval · tamanho ideal ⌄" ABRE NO LUGAR (dono 30/11 01:27–01:28): a folha cresce por cima da foto (a foto não mexe),
# a fileira continua, o ⌄ gira, a régua se desenha e o ponto desliza até "Ideal", a frase por último; fecha no mesmo tempo. → ../esboco-B2-tamanho-ideal.mp4 · com MEDIDAS ⌄ abrindo dentro (dono 01:31–01:32)
import sys,base64,os,subprocess,shutil; AQ0=os.path.dirname(os.path.abspath(__file__))
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A); import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'; L=P+'luxo/'
F3=base64.b64encode(open('/home/claude/lafouch/work/ideias/21-movimento/fraunces-latin-400-normal.woff2','rb').read()).decode()
def _b(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(P+p,'rb').read()).decode()
FIL=[dict(src=_b('p-GR3340.jpg'),g='Você viu'),dict(src=_b('p-SL2300.jpg')),dict(src=_b('p-AC1050.jpg'),g='Combinam com você',div=1,ok=1),dict(src=_b('p-AC1055.jpg'),ok=1),dict(src=_b('p-GR3350.jpg'),ok=1),dict(src=_b('p-SL2250.jpg'),ok=1),dict(src=_b('p-GR3345.jpg'),ok=1),dict(src=_b('p-SL2290.jpg'),g='Outras peças',div=1),dict(src=_b('p-SL2270.jpg'))]
JS=r"""(()=>{const s=document.querySelector('#prv'),sub=s.querySelector('.lxp-sub'),sp=sub.querySelector('span');
sp.innerHTML='Rosto <b>oval</b> · tamanho <b>ideal</b> <i id=tch style="display:inline-block;font-style:normal">⌄</i>';
const st=document.createElement('style');st.textContent=`#tam{overflow:hidden;height:0}
#tam .rg{position:relative;height:1px;margin:24px 0 10px}#tam .rg .bs{position:absolute;left:0;top:0;height:1px;background:#e0d5d2}
#tam .rg .pt{position:absolute;top:-4px;width:9px;height:9px;margin-left:-4.5px;border-radius:50%;background:#2A1F27;box-shadow:0 0 0 3px #F9F6F5}
#tam .lb{display:flex;justify-content:space-between;font:400 13px Inter;color:#72656D}#tam .lb span:nth-child(2){color:#2A1F27}
#tam p{margin:12px 0 0;font:400 15px/1.5 Inter;color:#72656D}
#tam .md{display:flex;justify-content:space-between;margin-top:16px;padding:14px 0;border-top:1px solid #e0d5d2;font:400 15px Inter;color:#2A1F27}#tam .md span{color:#72656D}
#med{overflow:hidden;height:0}#med .nm{display:flex;gap:28px;padding-top:4px}#med .nm span{display:block;font:400 13px Inter;color:#72656D}#med .nm b{display:block;font:400 24px/1.15 Fraunces,serif;color:#2A1F27;font-variant-numeric:tabular-nums}#med p.mh{margin:12px 0 4px;font:400 15px/1.5 Inter;color:#72656D}
#rp{position:absolute;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:#2A1F27;opacity:0;pointer-events:none;z-index:99}`;document.head.appendChild(st);
sub.insertAdjacentHTML('afterend','<div id=tam><div class=in><div class=rg><i class=bs></i><i class=pt></i></div><div class=lb><span>Justa</span><span>Ideal</span><span>Larga</span></div><p>Fica firme sem apertar as têmporas.</p><div class=md>Medidas<span id=mch style="display:inline-block">⌄</span></div><div id=med><div class=mi><div class=nm><span><b>53</b>aro</span><span><b>18</b>ponte</span><span><b>140</b>haste</span><span><b>136</b>frente (mm)</span></div><p class=mh>Os mesmos números vêm gravados na haste dos óculos.</p></div></div></div></div>');
s.insertAdjacentHTML('beforeend','<div id=rp></div>');
const med0=s.querySelector('#med'),mi=med0.querySelector('.mi'),HM=mi.offsetHeight+8,mch=s.querySelector('#mch'),nums=[...s.querySelectorAll('#med .nm span')],mh=s.querySelector('#med .mh');med0.style.height='0px';
const tam=s.querySelector('#tam'),inn=tam.querySelector('.in'),HT=inn.offsetHeight+14,bs=tam.querySelector('.bs'),pt=tam.querySelector('.pt'),lb=tam.querySelector('.lb'),p=tam.querySelector('p'),md=tam.querySelector('.md'),ch=s.querySelector('#tch'),rp=s.querySelector('#rp');
const bz=(x1,y1,x2,y2)=>x=>{let lo=0,hi=1,t=.5;for(let i=0;i<40;i++){t=(lo+hi)/2;const xt=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3;if(xt<x)lo=t;else hi=t}return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3};
const E=bz(.165,.84,.44,1),cl=x=>Math.max(0,Math.min(1,x));
const r=ch.getBoundingClientRect(),TX=r.left+r.width/2,TY=r.top+r.height/2;
/* abrir: 1,0 s · fechar: 3,4 s — o MESMO tempo e a MESMA curva nos dois sentidos */
const fase=(t,t0)=>({h:E(cl((t-t0)/0.45)),l:E(cl((t-t0-0.15)/0.45)),d:E(cl((t-t0-0.25)/0.45)),x:E(cl((t-t0-0.55)/0.3))});
const mr0=s.querySelector('#tam .md').getBoundingClientRect();
window.TF=t=>{
  /* 1,0 abre o tamanho · 2,6 abre as medidas · 5,0 fecha tudo (as medidas primeiro, depois o tamanho) — o mesmo tempo e a mesma curva */
  let f,m;
  if(t<5.0){f=fase(t,1.0);const q=t-2.6;m={h:E(cl(q/0.45)),n:i=>E(cl((q-0.2-i*0.06)/0.35)),x:E(cl((q-0.5)/0.3))}}
  else{/* fechar: o conteúdo some junto em 0,2 s e a folha desce UMA vez só, inteira (dono 01:36) */
    const g=t-5.0,o=1-E(cl(g/0.2)),h=1-E(cl((g-0.12)/0.5));
    med0.style.height=HM+'px';tam.style.height=((HT+HM)*h).toFixed(1)+'px';mch.style.transform='rotate('+(180*h).toFixed(1)+'deg)';ch.style.transform='rotate('+(180*h).toFixed(1)+'deg)';
    nums.forEach(e=>{e.style.opacity=o.toFixed(3);e.style.transform='none'});mh.style.opacity=o.toFixed(3);[bs,pt,lb,p,md].forEach(e=>e.style.opacity=o.toFixed(3));
    const tp=t>=4.75&&t<5.25?(t-4.75)/0.5:null;if(tp!=null){const r=ch.getBoundingClientRect();rp.style.left=(r.left+r.width/2)+'px';rp.style.top=(r.top+r.height/2)+'px';rp.style.opacity=(0.18*(1-tp)).toFixed(3);rp.style.transform='scale('+(0.3+1.4*tp)+')'}else rp.style.opacity=0;
    return}
  med0.style.height=(HM*m.h).toFixed(1)+'px';mch.style.transform='rotate('+(180*m.h).toFixed(1)+'deg)';
  nums.forEach((e,i)=>{const v=m.n(i);e.style.opacity=v.toFixed(3);e.style.transform='translateY('+((1-v)*6).toFixed(1)+'px)'});mh.style.opacity=m.x.toFixed(3);
  tam.style.height=(HT*f.h+HM*m.h).toFixed(1)+'px';ch.style.transform='rotate('+(180*f.h).toFixed(1)+'deg)';
  bs.style.width=(100*f.l).toFixed(1)+'%';pt.style.left=(50*f.d).toFixed(2)+'%';pt.style.opacity=f.d>0?1:0;lb.style.opacity=f.l.toFixed(3);p.style.opacity=f.x.toFixed(3);md.style.opacity=f.x.toFixed(3);
  const TQ=[[0.75,()=>[TX,TY]],[2.35,()=>{const r=mch.getBoundingClientRect();return [r.left-150,r.top+r.height/2]}],[4.75,()=>{const r=ch.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}]];
  const tp=TQ.find(a=>t>=a[0]&&t<a[0]+0.5);if(tp){const q=(t-tp[0])/0.5,[x,y]=tp[1]();rp.style.left=x+'px';rp.style.top=y+'px';rp.style.opacity=(0.18*(1-q)).toFixed(3);rp.style.transform='scale('+(0.3+1.4*q)+')'}else rp.style.opacity=0};
TF(0);return HT})()"""
D='/tmp/tam'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
with sync_playwright() as pw:
  b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
  pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",F3)
  pg.evaluate(open(P+'provador.js').read()); pg.evaluate('y=>{window.__CMPX=[];window.__FIL=y}',FIL); pg.evaluate(open(L+'b2-prop.js').read())
  pg.evaluate("__estado('todas',6)"); pg.evaluate("__prop('todas')"); pg.wait_for_timeout(400)
  pg.evaluate("(()=>{const f=document.querySelectorAll('#prv .fil span');f.forEach(x=>x.classList.remove('on'));f[7].classList.add('on');const pc=document.querySelector('#prv .pc span');if(pc)pc.innerHTML='<b>Lucien</b> · Âmbar · R$ 95'})()")
  print('altura',pg.evaluate(JS)); fps=30
  for k in range(int(7.0*fps)): pg.evaluate('TF(%f)'%(k/fps)); pg.screenshot(path=D+'/%05d.png'%k)
  b.close()
out=os.path.join(AQ0,'..','esboco-B2-tamanho-ideal.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',D+'/%05d.png','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(os.path.getsize(out))
