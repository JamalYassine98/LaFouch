# IDEIAS 19 · "Ver a peça" sobe de baixo: fotos paradas (provador com o Lucien + página da peça aprovada com "‹ Provador")
import sys,base64,os; AQ0=os.path.dirname(os.path.abspath(__file__)); A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A); import roda
sys.path.insert(0,'/home/claude/lafouch/work/ideias/20-avaliacoes'); import importlib
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'; L=P+'luxo/'
sys.argv=['x','pagina']; ra=importlib.import_module('roda-aval') if False else None
exec(open('/home/claude/lafouch/work/ideias/20-avaliacoes/roda-aval.py').read().split("if __name__=='__main__':")[0])
F3=base64.b64encode(open('/home/claude/lafouch/work/ideias/21-movimento/fraunces-latin-400-normal.woff2','rb').read()).decode()
def _b(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(P+p,'rb').read()).decode()
def _c(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(P+p,'rb').read()).decode()
CMPX=[dict(src=_c('cmp-AC1055.jpg'),n='Céleste',c='Rosé',p='R$ 100'),dict(src=_c('cmp-GR3340.jpg'),n='Bastien',c='Ônix',p='R$ 95'),dict(src=_c('cmp-AC1050.jpg'),n='Élise',c='Ametista',p='R$ 40'),dict(src=_c('cmp-GR3345.jpg'),n='Gaspard',c='Conhaque',p='R$ 90'),dict(src=_c('cmp-BR44145.jpg'),n='Aurèle',c='Ouro',p='R$ 115',prov=1)]
FIL=[dict(src=_b('p-GR3340.jpg'),g='Você viu'),dict(src=_b('p-SL2300.jpg')),dict(src=_b('p-AC1050.jpg'),g='Combinam com você',div=1,ok=1),dict(src=_b('p-AC1055.jpg'),ok=1),dict(src=_b('p-GR3350.jpg'),ok=1),dict(src=_b('p-SL2250.jpg'),ok=1),dict(src=_b('p-GR3345.jpg'),ok=1),dict(src=_b('p-SL2290.jpg'),g='Outras peças',div=1),dict(src=_b('p-SL2270.jpg'))]
with sync_playwright() as pw:
  b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
  pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",F3)
  pg.evaluate(open(P+'provador.js').read()); pg.evaluate('([x,y])=>{window.__CMPX=x;window.__FIL=y}',[CMPX,FIL]); pg.evaluate(open(L+'b2-prop.js').read())
  pg.evaluate("__estado('todas',6)"); pg.evaluate("__prop('todas')"); pg.wait_for_timeout(300)
  pg.evaluate("(()=>{const f=document.querySelectorAll('#prv .fil span');f.forEach(x=>x.classList.remove('on'));f[7].classList.add('on');const pc=document.querySelector('#prv .pc span');if(pc)pc.innerHTML='<b>Lucien</b> · Âmbar · R$ 95'})()")
  pg.wait_for_timeout(500); pg.screenshot(path=AQ0+'/provador.png')
  r=pg.evaluate("(()=>{const a=[...document.querySelectorAll('#prv .pc a')].pop().getBoundingClientRect();return [a.left+a.width/2,a.top+a.height/2]})()"); open(AQ0+'/toque1.txt','w').write('%f %f'%tuple(r))
  r3=pg.evaluate("(()=>{const a=document.querySelector('#prv .lxp-cmp').getBoundingClientRect(),f=document.querySelector('#prv .folha').getBoundingClientRect(),t=document.querySelector('#prv .lxp-sub span').getBoundingClientRect();return [a.left+a.width/2,a.top+a.height/2,f.top,t.left+t.width/2,t.top+t.height/2]})()")
  b.close()
  def novo():
    b,pg=roda.abre(pw); pg.evaluate(roda.FORCA)
    pg.evaluate("f=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+f+')}';document.head.appendChild(s)}",F3)
    pg.evaluate(open(P+'provador.js').read()); pg.evaluate('([x,y])=>{window.__CMPX=x;window.__FIL=y}',[CMPX,FIL]); pg.evaluate(open(L+'b2-prop.js').read()); return b,pg
  b,pg=novo(); pg.evaluate("__estado('medidas',0)"); pg.evaluate("__prop('medidas')"); pg.wait_for_timeout(500)
  fm=pg.evaluate("document.querySelector('#prv .folha').getBoundingClientRect().top"); pg.screenshot(path=AQ0+'/medidas.png'); b.close()
  b,pg=novo(); pg.evaluate("__estado('comparar',0)"); pg.evaluate("__prop('comparar')"); pg.evaluate("(()=>{const t=document.querySelector('#prv .lxp-toast');if(t)t.remove()})()"); pg.wait_for_timeout(500)
  r4=pg.evaluate("(()=>{const a=document.querySelector('#prv .topo span').getBoundingClientRect();return [a.left+a.width/2,a.top+a.height/2]})()"); pg.screenshot(path=AQ0+'/comparar.png'); b.close()
  open(AQ0+'/pos.txt','w').write(' '.join('%f'%x for x in list(r3)+[fm]+list(r4)))
  b,pg=pagina(pw,'pagina')
  pg.set_viewport_size({'width':390,'height':918}); pg.wait_for_timeout(500)
  r=pg.evaluate("(()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,best=null,bt=1e9;while(n=w.nextNode()){if(n.nodeValue.includes('Solar')&&n.parentElement.getClientRects().length){const b=n.parentElement.getBoundingClientRect();if(b.top<bt&&b.top>60){bt=b.top;best=[n,b]}}}if(!best)return null;best[0].nodeValue=best[0].nodeValue.replace('Solar','Provador');const b=best[1];return [b.left+b.width/2,b.top+b.height/2-74]})()")
  print('voltar',r); open(AQ0+'/toque2.txt','w').write('%f %f'%tuple(r or (60,110)))
  pg.wait_for_timeout(400); pg.screenshot(path=AQ0+'/peca.png',clip={'x':0,'y':74,'width':390,'height':844}); b.close()
