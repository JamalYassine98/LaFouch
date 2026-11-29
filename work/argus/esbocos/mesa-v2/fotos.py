import sys;sys.argv=['x']
exec(open('/home/claude/lafouch/work/s435/desvios/esb_semp.py').read().split('CEN=')[0])
CEN={'1_mesa':[('t','Stella ·')],'2_todas':[('t','Stella ·'),('js',"()=>{document.querySelector('#v-mesa details').open=true}")],'3_semp':[('t','Stella ·'),('seat','semp')],'4_argus':[('t','Stella ·'),('seat','argus')]}
with sync_playwright() as pw:
  hoje=esboco.hoje();esboco.serve(hoje,8801);w=esboco.prepara('mesa-v2');esboco.serve(w,8802)
  for esc in (True,False):
    t='escuro' if esc else 'claro'
    b,pg,E=abre(pw,8801,esc,[('t','Titan ·')]);pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}');pg.screenshot(path='/tmp/eb/m2_0_hoje_%s.png'%t,full_page=True);b.close()
    for k,p in CEN.items():
      b,pg,E=abre(pw,8802,esc,p);pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}');pg.screenshot(path='/tmp/eb/m2_%s_%s.png'%(k,t),full_page=True);print(k,t,E);b.close()
