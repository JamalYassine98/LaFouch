# IDEIAS 24 · Guias e Dúvidas: fotos de HOJE sobre o site com o Início aprovado (atendente.js), para o mapa
import sys,os; A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A); import roda
from playwright.sync_api import sync_playwright
AQ=os.path.dirname(os.path.abspath(__file__))
AT=open(A+'/atendente.js').read(); i=AT.find("\n(()=>{const st=document.createElement('style')")
ROL="(()=>{let m=null,d=0;for(const e of document.querySelectorAll('.scrim, .scrim *, #layer, #layer *')){const k=getComputedStyle(e).overflowY;if(!/auto|scroll/.test(k))continue;if(e.offsetParent!==null||getComputedStyle(e).position=='fixed'){if(e.scrollHeight>d){d=e.scrollHeight;m=e}}}return d})()"
def foto(pg,nome):
  pg.wait_for_timeout(1200); h=pg.evaluate("(()=>{const s=[...document.querySelectorAll('section.sec.pop, .scrim, #layer')].filter(e=>e.getClientRects().length&&getComputedStyle(e).position=='fixed').map(e=>e.scrollHeight+e.getBoundingClientRect().top);return Math.max(844,...s)})()"); pg.set_viewport_size({'width':390,'height':max(844,min(int(h)+80,3000))}); pg.wait_for_timeout(600)
  pg.screenshot(path=os.path.join(AQ,nome)); pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(300)
with sync_playwright() as pw:
  for nome,js in [('hoje-central.png',"location.hash='#como'"),('hoje-ajuda.png',"document.querySelector('a[data-ajp=\"duvidas\"]').click()"),('hoje-dicas.png',"document.querySelector('a[data-ajp=\"dicas\"]').click()"),('hoje-guia-tipos.png',"document.querySelector('[data-guia=\"tipos\"]').click()")]:
    b,pg=roda.abre(pw); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[:i]); pg.evaluate("s=>{try{eval(s)}catch(e){}}",AT[i:]); pg.wait_for_timeout(400); pg.evaluate(roda.FORCA); pg.wait_for_timeout(500)
    print(nome,pg.evaluate("(()=>{try{"+js+";return 'ok'}catch(e){return e.message}})()")); foto(pg,nome)
    print(pg.evaluate("(()=>{const h=[...document.querySelectorAll('.scrim h2, #layer h2')].filter(e=>e.offsetParent||1).map(e=>e.textContent.trim());return h.slice(0,4).join(' | ')})()"))
    b.close()
