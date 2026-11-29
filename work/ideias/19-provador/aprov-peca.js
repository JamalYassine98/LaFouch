/* aprovados de 27–28/11 na página da peça: nome do Semp no título e nome de cor do Semp (provisórios dos produtos de teste) */
(()=>{const SEMP={AC1055:['Céleste','Rosé'],GR3340:['Bastien','Ônix'],AC1050:['Élise','Ametista'],GR3350:['Clémence','Cristal'],SL2250:['Sabine','Ouro']};
const ref=[...document.querySelectorAll('*')].map(e=>e.children.length==0&&/^(AC|GR|SL|BR)\d{4,5}$/.test(e.textContent.trim())?e.textContent.trim():null).find(Boolean);
const n=SEMP[ref];if(!n)return 'sem nome';
const h=[...document.querySelectorAll('h1,h2')].find(e=>e.offsetParent&&/LaFouch/.test(e.textContent));if(h)h.textContent=n[0];
const c=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/^COR$/i.test(e.textContent.trim())&&e.offsetParent);
if(c){const b=c.parentElement.querySelector('b');if(b)b.textContent=n[1]}
return 'ok'})()
