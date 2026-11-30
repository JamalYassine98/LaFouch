# IDEIAS 21 · três fundos para o topo e as camadas sobre a página da peça (dono 15:49: 'a transição entre o creme rosé da peça e o branco do menu tem certos conflitos')
import sys,os,importlib.util
AQ='/home/claude/lafouch/work/ideias/21-movimento'
import base64,importlib.util; I='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,I); import roda
sp=importlib.util.spec_from_file_location('ra','/home/claude/lafouch/work/ideias/20-avaliacoes/roda-aval.py'); ra=importlib.util.module_from_spec(sp); sp.loader.exec_module(ra)
h=open(AQ+'/video.py').read(); h=h[h.index('FR=base64'):h.index('def grava')]; RM=False; exec(h)
from playwright.sync_api import sync_playwright
import json
for nome,cor in [('A','#FFFCFB'),('B',sys.argv[1]),('C','#F4EEEC')]:
  with sync_playwright() as pw:
    b,pg=ra.pagina(pw,'pagina')
    pg.evaluate("([f,g])=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;font-weight:500 700;src:url(data:font/woff2;base64,'+f+')}@font-face{font-family:Fraunces;font-weight:100 400;src:url(data:font/woff2;base64,'+g+')}';document.head.appendChild(s)}",[FR,F3])
    pg.evaluate(TOPO); pg.evaluate(f"window.__lxcBR='{cor}'"); pg.evaluate(open(AQ+'/camada-desce.js').read()); pg.evaluate(roda.FORCA); pg.wait_for_timeout(800)
    pg.screenshot(path=f'/tmp/inv/o{nome}-0.png')
    n=pg.evaluate("document.getAnimations().length"); pg.tap('#mnb'); pg.wait_for_timeout(30)
    pg.evaluate("n=>{window.__an=document.getAnimations().slice(n);window.__an.forEach(a=>{a.pause();a.currentTime=380})}",n); pg.screenshot(path=f'/tmp/inv/o{nome}-1.png')
    pg.evaluate("window.__an.forEach(a=>{try{a.finish()}catch(e){}})"); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/inv/o{nome}-2.png'); b.close()
