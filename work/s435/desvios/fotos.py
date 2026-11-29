# ESBOCO 29/11 — fotos do app PUBLICADO (www/ do main, v641), celular 390×844, claro e escuro, nuvem ligada, dados de teste
import sys;ARGS=sys.argv[1:];from playwright.sync_api import sync_playwright;import ap2
def aba(pg,t):
  pg.evaluate("(t)=>{const e=[...document.querySelectorAll('nav button,nav a,.tabbar button,[data-tab]')].find(e=>e.textContent.trim()==t);e&&e.click()}",t);pg.wait_for_timeout(900)
R={
 'fornecedores':[('aba','Peças'),('t','Compras'),('t','Fornecedores')],
 'pendencias':[('t','Titan ·')],
 'regras':[('t','Preços'),('t','Regras')],
 'regras-taxas':[('t','Preços'),('t','Regras'),('t','Taxas da maquininha')],
 'copias':[('aba','Ajustes'),('t','Cópias e nuvem')],
 'backup':[('aba','Ajustes'),('t','Cópias e nuvem'),('t','Arquivo de backup')],
 'despesas':[('aba','Dinheiro'),('t','Despesas')],
 'caixa':[('aba','Dinheiro'),('t','Caixa')],
 'atacado':[('t','Atacado')],
 'inicio':[],
 'adicionar':[('aba','Peças'),('t','Inventário'),('css','#addMenu')],
}
alvo=ARGS or list(R)
if __name__!="__main__": alvo=[]
with sync_playwright() as pw:
  for esc in (True,False):
    for nome in alvo:
      b,pg,e=ap2.abre(pw,esc);log=[]
      for k,a in R[nome]:
        if k=='aba':aba(pg,a);r=1
        elif k=='css':
          r=pg.evaluate("s=>{const e=document.querySelector(s);if(!e)return 0;e.click();return 1}",a);pg.wait_for_timeout(900)
        else:r=ap2.toca(pg,a)
        log.append((a,r))
      pg.screenshot(path='pub_%s_%s.png'%(nome,'esc' if esc else 'cla'),full_page=True)
      if esc:print(nome,log,e[:1])
      b.close()
