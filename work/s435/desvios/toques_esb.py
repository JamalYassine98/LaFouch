import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/lafouch/work/kit');sys.path.insert(0,'/home/claude/lafouch/work/argus/motor');import kit,esboco,esb
from playwright.sync_api import sync_playwright
JAN="()=>[...document.querySelectorAll('.sheet,.bsheet,[role=dialog],.lfJn,.modal')].filter(e=>{const r=e.getBoundingClientRect();return r.height>60&&getComputedStyle(e).visibility!='hidden'&&getComputedStyle(e).display!='none'}).map(e=>(e.querySelector('h2,h3,b')||e).textContent.trim().slice(0,40))"
VIEW="()=>{const v=[...document.querySelectorAll('.view:not([hidden])')].pop();const h=v&&v.querySelector('h1');return (v&&v.id)+' | '+(h?h.textContent.trim():'')}"
with sync_playwright() as pw:
  for id_,passos,alvos in (('pendencias',esb.CAM['pendencias'],['Contas de casa','10 preços para corrigir','Conferir o caixa','Fechar o dia?','Backup']),('gerenciar-grupo',esb.CAM['gerenciar-grupo'],['Gerenciar grupo']),('backup-janela',esb.CAM['backup-janela'],['Importar'])):
    w=esboco.prepara(id_);esboco.serve(w,8802)
    for a in alvos:
      b,pg,E=esb.abre(pw,8802,True,passos);r=pg.evaluate(esb.TOCA,a);pg.wait_for_timeout(1000)
      print(id_,'·',a,'→',pg.evaluate(VIEW),'· janela:',pg.evaluate(JAN),'· erros:',E[:1]);b.close()
