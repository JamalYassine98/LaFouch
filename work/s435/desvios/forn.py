from playwright.sync_api import sync_playwright;import ap2,fotos
with sync_playwright() as pw:
  for caso in ('cheio','vazio','letra130'):
    b,pg,e=ap2.abre(pw,True)
    if caso=='vazio':
      print(pg.evaluate("()=>{const S=__LF.S;const k=Object.keys(S).filter(k=>/lote/i.test(k));k.forEach(x=>{if(Array.isArray(S[x]))S[x]=[];else if(S[x]&&typeof S[x]=='object'&&x!='lotesView')S[x]={}});return k}"))
    if caso=='letra130': pg.evaluate("()=>document.documentElement.style.fontSize='130%'")
    fotos.aba(pg,'Peças');ap2.toca(pg,'Compras');ap2.toca(pg,'Fornecedores')
    pg.screenshot(path='pub_forn_%s.png'%caso)
    print(caso,pg.evaluate("()=>{const v=document.querySelector('.view:not([hidden])');const h=v.querySelector('h1'),c=v.querySelector('.crumb');const r=x=>x&&x.getBoundingClientRect();return [h&&h.textContent,JSON.stringify(r(h)),c&&c.textContent,JSON.stringify(r(c))]}"))
    b.close()
