exec(open('/home/claude/lafouch/work/s435/desvios/esb_semp.py').read().split('CEN=')[0])
import math
def ang(n,r1,r2,cls=''):
    a=(n*60-90)*math.pi/180;return '<line class="%s" x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f"/>'%(cls,12+r1*math.cos(a),12+r1*math.sin(a),12+r2*math.cos(a),12+r2*math.sin(a))
def curtos(r1,r2):
    out=''
    for n in range(6):
        a=(n*60-60)*math.pi/180;out+='<line class="stCu" x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f"/>'%(12+r1*math.cos(a),12+r1*math.sin(a),12+r2*math.cos(a),12+r2*math.sin(a))
    return out
R=lambda r1,r2:''.join(ang(n,r1,r2,'stRa'+(' stU' if n==1 else '')) for n in range(6))
DOT='<circle cx="20" cy="4.2" r="1.4" class="stPt"/>'
V={
 'A · Resplendor': '<circle class="stBr" cx="12" cy="12" r="5.6"/><circle class="stCe" cx="12" cy="12" r="2"/>'+R(7,11.8)+curtos(8,10.2),
 'B · Chama': '<circle class="stBr" cx="12" cy="14" r="8.6" style="fill-opacity:.09"/><path d="M12 2.8c-.4 2.2-1.6 3.4-2.8 4.8C7.9 9.1 7 10.6 7 12.9a5 5 0 0 0 10 0c0-2.4-1.1-3.9-2.3-5.5.1 1.5-.4 2.6-1.3 3.2.2-3-.4-5.4-1.4-7.8z"/><path class="stCe" d="M12 11.4c-1.2 1.4-2 2.3-2 3.5a2 2 0 0 0 4 0c0-1.2-.8-2.1-2-3.5z"/>'+DOT,
 'C · Resplendor com a cruz': '<circle cx="12" cy="12" r="5.8"/><path d="M12 8.7v6.6M9.7 11h4.6"/>'+R(7.8,11.8)+curtos(8.6,10.4),
 'D · Monograma na luz': '<circle class="stBr" cx="12" cy="12" r="8.6"/><circle cx="12" cy="12" r="8.6" style="stroke-width:1"/><text x="12" y="16.2" text-anchor="middle" style="font:500 12.5px Fraunces,Georgia,serif;fill:currentColor;stroke:none">S</text>'+DOT,
 'E · Brilho': '<path d="M12 2.6c.7 5.2 2.9 8.1 9.4 9.4-6.5 1.3-8.7 4.2-9.4 9.4-.7-5.2-2.9-8.1-9.4-9.4 6.5-1.3 8.7-4.2 9.4-9.4z"/><path class="stCe" d="M19 3.2c.2 1.4.8 2 2.2 2.2-1.4.2-2 .8-2.2 2.2-.2-1.4-.8-2-2.2-2.2 1.4-.2 2-.8 2.2-2.2z" style="opacity:.0"/>'+DOT,
}
CSS='.stCu{opacity:.55}.stPt{fill:var(--bad);stroke:none}'
from PIL import Image
with sync_playwright() as pw:
  esboco.serve(esboco.prepara('inicio-stella-luz'),8803)
  for esc in (False,True):
    t='escuro' if esc else 'claro'
    b,pg,E=abre(pw,8803,esc,[]);pg.add_style_tag(content=CSS)
    for k,(nome,svg) in enumerate(V.items()):
      pg.evaluate("(s)=>{document.querySelector('.stLuz').innerHTML=s}",svg);pg.wait_for_timeout(200)
      r=pg.evaluate("()=>{const r=document.querySelector('.stC').getBoundingClientRect();return [r.x,r.y,r.width,r.height]}")
      pg.screenshot(path='/tmp/eb/ic_%d_%s.png'%(k,t),clip={'x':0,'y':r[1]-8,'width':407,'height':r[3]+16})
      pg.evaluate("()=>{const s=document.querySelector('.stLuz');s.style.width=s.style.height='160px'}")
      r2=pg.evaluate("()=>{const r=document.querySelector('.stLuz').getBoundingClientRect();return [r.x,r.y,r.width,r.height]}")
      pg.screenshot(path='/tmp/eb/icg_%d_%s.png'%(k,t),clip={'x':r2[0]-12,'y':r2[1]-12,'width':184,'height':184})
      pg.evaluate("()=>{const s=document.querySelector('.stLuz');s.style.width=s.style.height=''}")
    print(t,E);b.close()
import json;json.dump(list(V),open('/tmp/eb/ic_nomes.json','w'),ensure_ascii=False)
