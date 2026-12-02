// ARGUS · a letra grande do celular, do jeito do Android (MUNDO FIXO, motor/mundo.py · Fase A1, aprovada 02/12 00:59). No Android a letra
// entra na hora de DESENHAR, antes de qualquer medida do app, e o valor ESCRITO continua o mesmo (a peça diz 15px; desenha 18px na 1,2×).
// Aqui: a página e o CSS chegam já crescidos de quem serve (mundo.letra_html / letra_css), e ESTE código, que entra antes de tudo, faz o
// tamanho que o código do app escreve direto na peça crescer NO MESMO INSTANTE (style.fontSize, setProperty, cssText, style="…" em
// innerHTML/insertAdjacentHTML/setAttribute, <style> posto por código) — assim o lfCabe (L4) mede sempre a letra já crescida. O valor
// crescido é escrito como calc(15px * var(--argus-letra)), com a variável no :root: o navegador desenha 18px, e quem LÊ a peça recebe 15px de volta, como no Android — por isso
// ler e escrever de novo (ou innerHTML = innerHTML) nunca cresce duas vezes. Até 01/12 crescia DEPOIS, por um vigia (erro 3 da v642).
(f)=>{if(window.__argusLetra)return 1;window.__argusLetra=f;
 const px=v=>{const m=/^\s*(-?[\d.]+)px\s*$/.exec(v||'');return m?parseFloat(m[1]):null};
 const MARCA=' * var(--argus-letra))',ja=s=>s.startsWith('calc(')&&s.endsWith(MARCA);   // já crescido por aqui: não cresce de novo (o Chrome guarda
 // calc(15px * var(--argus-letra)) como está — com um número no lugar da variável ele simplificaria para 18px e quem lê não saberia o escrito)
 const cresce=v=>{if(v==null)return v;v=String(v);const imp=/!important\s*$/i.test(v);const s=v.replace(/!important\s*$/i,'').trim();
  if(ja(s)||!/px/.test(s)||!(px(s)!=null||/^(calc|clamp|min|max)\(/.test(s)))return v;return 'calc('+s+MARCA+(imp?' !important':'')};
 const volta=v=>{const s=String(v||'').trim();return ja(s)?s.slice(5,-MARCA.length):v};   // quem lê recebe o valor escrito (como no Android)
 const decl=t=>String(t).replace(/(font-size\s*:\s*)([^;"'}]+)/gi,(m,a,b)=>a+cresce(b));
 const html=t=>String(t).replace(/(\sstyle\s*=\s*")([^"]*)(")/gi,(m,a,b,c)=>a+decl(b)+c).replace(/(\sstyle\s*=\s*')([^']*)(')/gi,(m,a,b,c)=>a+decl(b)+c);
 const D=CSSStyleDeclaration.prototype,pr=(o,k)=>Object.getOwnPropertyDescriptor(o,k);
 // o fontSize da peça (el.style.fontSize = …): no Chrome ele não é um acessor que dê para trocar; o estilo da peça passa a ser um
 // intermediário (um por peça, sempre o mesmo) que faz o tamanho crescer na hora de escrever e devolve o valor escrito na hora de ler
 const mao=new WeakMap(),PX=new Set(['fontSize','font-size']);
 for(const C of [HTMLElement,SVGElement]){const sd=pr(C.prototype,'style');if(!sd||!sd.get)continue;
  Object.defineProperty(C.prototype,'style',{...sd,get(){const real=sd.get.call(this);let m=mao.get(real);if(m)return m;
   m=new Proxy(real,{get(t,k){if(PX.has(k))return volta(t[k]);const v=Reflect.get(t,k,t);return typeof v==='function'?v.bind(t):v},
    set(t,k,v){if(PX.has(k))v=cresce(v);else if(k==='cssText')v=decl(v);t[k]=v;return true}});mao.set(real,m);return m},
   set(v){sd.set?sd.set.call(this,decl(v)):(sd.get.call(this).cssText=decl(v))}})}
 const sp=D.setProperty,gp=D.getPropertyValue;D.setProperty=function(k,v,p){return sp.call(this,k,String(k).toLowerCase()==='font-size'?cresce(v):v,p)};
 D.getPropertyValue=function(k){const v=gp.call(this,k);return String(k).toLowerCase()==='font-size'?volta(v):v};
 const E=Element.prototype,ih=pr(E,'innerHTML'),oh=pr(E,'outerHTML'),ia=E.insertAdjacentHTML,sa=E.setAttribute;
 if(ih&&ih.set)Object.defineProperty(E,'innerHTML',{...ih,set(v){ih.set.call(this,html(v))}});
 if(oh&&oh.set)Object.defineProperty(E,'outerHTML',{...oh,set(v){oh.set.call(this,html(v))}});
 E.insertAdjacentHTML=function(w,t){return ia.call(this,w,html(t))};
 E.setAttribute=function(k,v){return sa.call(this,k,String(k).toLowerCase()==='style'?decl(v):v)};
 // o <style> que o código cria e põe na página cresce na hora de entrar (uma vez cada: mover o mesmo <style> não cresce de novo)
 const vistos=new WeakSet(),st=n=>{if(n&&n.tagName==='STYLE'&&!vistos.has(n)){vistos.add(n);n.textContent=decl(n.textContent||'')}return n};
 const N=Node.prototype,ac=N.appendChild,ib=N.insertBefore;N.appendChild=function(n){return ac.call(this,st(n))};N.insertBefore=function(n,r){return ib.call(this,st(n),r)};
 const raiz=()=>{if(document.documentElement&&!document.querySelector('style[data-argus-letra]')){const e=document.createElement('style');e.setAttribute('data-argus-letra','');
  e.textContent=':root{--argus-letra:'+f+'}';(document.head||document.documentElement).prepend(e)}};document.addEventListener('DOMContentLoaded',raiz);   // página que não veio de quem serve (raro)
 return 1}
