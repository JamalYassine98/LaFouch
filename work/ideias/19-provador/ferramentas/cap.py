import sys,json
A='/home/claude/lafouch/work/ideias/18-inicio-inteiro'; sys.path.insert(0,A)
import roda
from playwright.sync_api import sync_playwright
P='/home/claude/lafouch/work/ideias/19-provador/'
INV=open('/tmp/inv/inv.js').read()
out={}
with sync_playwright() as pw:
    b,pg=roda.abre(pw); pg.evaluate(open(A+'/atendente.js').read()); pg.evaluate(roda.FORCA)
    for y in range(0,4000,400): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
    pg.evaluate("([...document.querySelectorAll('#home .hc')].find(e=>/Céleste|AC1055/.test(e.textContent))||document.querySelector('#home .hc')).click()"); pg.wait_for_timeout(2500); pg.evaluate(roda.FORCA)
    pg.evaluate(open(P+'aprov-peca.js').read()); pg.evaluate(open(P+'part3b.js').read()+'(0)')
    pg.evaluate("window.__grauPerto=1"); pg.evaluate(open(P+'grau-peca.js').read())
    h=pg.evaluate("""(()=>{const s=[...document.querySelectorAll('.scrim.pg, .scrim.pg *')].find(e=>e.scrollHeight>e.clientHeight+20&&getComputedStyle(e).overflowY!='visible');window.__sc=s;return s?[s.className,s.scrollHeight]:null})()""")
    print('scroll',h)
    pg.set_viewport_size({'width':390,'height':h[1]+40}); pg.wait_for_timeout(800)
    pg.screenshot(path='/tmp/inv/peca-full.png')
    out['peca']=pg.evaluate(INV,'.scrim.pg')
    b.close()
    for st in ['lendo','provando','todas','medidas','giro','peca','comparar','galeria']:
        b,pg=roda.abre(pw); pg.evaluate(roda.FORCA); pg.evaluate(open(P+'provador.js').read())
        pg.evaluate(f"__estado('{st}',0)"); pg.wait_for_timeout(500)
        pg.screenshot(path=f'/tmp/inv/prv-{st}.png')
        out['prv-'+st]=pg.evaluate(INV,'#prv'); b.close()
json.dump(out,open('/tmp/inv/inv.json','w'),ensure_ascii=False,indent=0)
