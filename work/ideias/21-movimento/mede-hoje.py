# IDEIAS 21 · Movimento — mede no site real (simulador do kit) cada animação que roda ao abrir e rolar a página da peça.
import sys,json; sys.path.insert(0,'/home/claude/lafouch/work/ideias/18-inicio-inteiro'); import roda
from playwright.sync_api import sync_playwright
J="""()=>document.getAnimations().map(a=>{const t=a.effect&&a.effect.getTiming?a.effect.getTiming():{};const el=a.effect&&a.effect.target;
 return {nome:a.animationName||a.transitionProperty||(a.constructor.name),tipo:a.constructor.name,dur:t.duration,ease:t.easing,iter:t.iterations,el:el?(el.tagName.toLowerCase()+(el.id?'#'+el.id:'')+(typeof el.className=='string'&&el.className?'.'+el.className.trim().split(/\\s+/).slice(0,2).join('.'):'')):''}})"""
out={}
with sync_playwright() as pw:
  for rm in ['no-preference','reduce']:
    b,pg=roda.abre(pw); pg.emulate_media(reduced_motion=rm); vis={}
    pg.goto('http://localhost:8811/?kit=1'); pg.wait_for_timeout(1500)
    def junta(tag):
      for a in pg.evaluate(J): vis[(a['nome'],a['el'])]=dict(a,quando=tag)
    junta('início')
    for y in range(0,4000,300): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(120); junta('início rolando')
    pg.goto('http://localhost:8811/?kit=1&ref=SL2290'); 
    for i in range(12): pg.wait_for_timeout(100); junta('abrir a peça')
    for y in range(0,2600,250): pg.evaluate(f"(()=>{{const p=document.querySelector('.scrim.pg .pgm');if(p)p.scrollTop={y}}})()"); pg.wait_for_timeout(120); junta('peça rolando')
    out[rm]=list(vis.values()); b.close()
json.dump(out,open('/tmp/inv/mov-hoje.json','w'),ensure_ascii=False,indent=0)
for rm,l in out.items():
  print(rm,len(l)); import collections
  print(' curvas:',collections.Counter(a['ease'] for a in l).most_common(8))
  print(' tempos:',collections.Counter(a['dur'] for a in l).most_common(10))
  print(' infinitas:',[ (a['nome'],a['el']) for a in l if a['iter'] in (None,float('inf')) or str(a['iter'])=='Infinity'][:12])
