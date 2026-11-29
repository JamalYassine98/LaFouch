# ESBOCO 29/11 — confere no app PUBLICADO (v641) cada item da reclamação de 24/11 e da lista de erros (partes 1–5), pelo DOM
import sys,json;ARGS=sys.argv[1:];from playwright.sync_api import sync_playwright;import ap2,fotos
R={
 'inicio':[],'pendencias':[('t','Titan ·')],'precos':[('t','Preços')],'regras':[('t','Preços'),('t','Regras')],
 'ofertas':[('t','Preços'),('t','Ofertas')],'clientes':[('t','Clientes')],'atacado':[('t','Atacado')],
 'site':[('t','Site')],'marketing':[('t','Marketing')],
 'pecas':[('aba','Peças')],'inventario':[('aba','Peças'),('t','Inventário')],'compras':[('aba','Peças'),('t','Compras')],
 'fornecedores':[('aba','Peças'),('t','Compras'),('t','Fornecedores')],
 'adicionar':[('aba','Peças'),('t','Inventário'),('css','#addMenu')],
 'chegou':[('aba','Peças'),('t','Inventário'),('css','#addMenu'),('t','Chegou mercadoria')],
 'caixa':[('aba','Dinheiro'),('t','Caixa')],'reservas':[('aba','Dinheiro'),('t','Reservas')],
 'despesas':[('aba','Dinheiro'),('t','Despesas')],'cambio':[('aba','Dinheiro'),('t','Câmbio')],
 'ajustes':[('aba','Ajustes')],'copias':[('aba','Ajustes'),('t','Cópias e nuvem')],
 'backup':[('aba','Ajustes'),('t','Cópias e nuvem'),('t','Arquivo de backup')],
 'seguranca':[('aba','Ajustes'),('t','Segurança')],'atualizacao':[('aba','Ajustes'),('t','Atualização')],
 'catalogo':[('aba','Vender')],'resultados':[('t','Resultados')],'historico':[('t','Resultados'),('t','Histórico')],
}
JS=r"""()=>{const v=[...document.querySelectorAll('.view:not([hidden])')].pop();const sh=[...document.querySelectorAll('.sheet,.bsheet,[role=dialog],.modal')].filter(e=>{const r=e.getBoundingClientRect();return r.height>60&&getComputedStyle(e).visibility!='hidden'&&getComputedStyle(e).display!='none'});
const raiz=sh.length?sh[sh.length-1]:v;const n=s=>(s||'').trim().replace(/\s+/g,' ');
const vis=e=>{const r=e.getBoundingClientRect();return r.height>0&&r.width>0&&getComputedStyle(e).visibility!='hidden'};
const linhas=e=>{const lh=parseFloat(getComputedStyle(e).lineHeight)||parseFloat(getComputedStyle(e).fontSize)*1.25;return Math.round((e.getBoundingClientRect().height-parseFloat(getComputedStyle(e).paddingTop)-parseFloat(getComputedStyle(e).paddingBottom))/lh)};
const h1=[...v.querySelectorAll('h1,h2.ti,.tiT')].filter(vis).map(e=>n(e.textContent));
const crumb=[...v.querySelectorAll('.crumb,.tiSub,.sub')].filter(vis).map(e=>n(e.textContent)).filter(Boolean);
const seta=[...v.querySelectorAll('[data-act=nvVolta],.nvVolta,.voltar')].filter(vis).map(e=>n(e.textContent));
const btnQuebra=[...raiz.querySelectorAll('button')].filter(vis).filter(b=>n(b.textContent).length<30&&n(b.textContent)&&linhas(b)>=2).map(b=>n(b.textContent));
const largos=[...raiz.querySelectorAll('button')].filter(vis).filter(b=>/^\+\s*\S/.test(n(b.textContent))).map(b=>n(b.textContent)+' w'+Math.round(b.getBoundingClientRect().width));
const txt=n(raiz.innerText);
const plural=(txt.match(/\d+ [a-zçãé]+\(s\)/gi)||[]);const ano=(txt.match(/\d\d\/\d\d\/20\d\d/g)||[]).slice(0,3);
const quebraLinha=[...raiz.querySelectorAll('small,.sub,.lkS,span')].filter(vis).filter(e=>e.children.length==0&&n(e.textContent).length>12&&n(e.textContent).length<60&&linhas(e)>=2).map(e=>n(e.textContent)).slice(0,6);
const fechar=[...raiz.querySelectorAll('button')].filter(vis).filter(b=>/^(Fechar|×|✕)$/.test(n(b.textContent))).length;
return {h1,crumb,seta,janela:sh.length,btnQuebra,largos,plural,ano,quebraLinha,fechar}}"""
alvo=ARGS or list(R);out={}
with sync_playwright() as pw:
  for esc in (True,):
    for nome in alvo:
      b,pg,e=ap2.abre(pw,esc);log=[]
      for k,a in R[nome]:
        if k=='aba':fotos.aba(pg,a);r=1
        elif k=='css':r=pg.evaluate("s=>{const e=document.querySelector(s);if(!e)return 0;e.click();return 1}",a);pg.wait_for_timeout(900)
        else:r=ap2.toca(pg,a)
        log.append(bool(r))
      o=pg.evaluate(JS);o['passos']=log;o['erros']=e[:2];out[nome]=o
      pg.screenshot(path='pub_%s_esc.png'%nome,full_page=True)
      print(nome,json.dumps(o,ensure_ascii=False)[:700])
      b.close()
json.dump(out,open('checa_v641.json','w'),ensure_ascii=False,indent=1)
