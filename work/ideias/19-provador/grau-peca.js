/* exemplo de tela: a página da peça de LEITURA (com Grau), montada com a MESMA marcação do site (grauSec: section.dsec.dgr · .dl · .grr · .gb) — o catálogo de teste não tem peça de leitura */
(()=>{const perto=window.__grauPerto;
const med=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/^MEDIDAS$/i.test(e.textContent.trim()));
const cor=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/^COR$/i.test(e.textContent.trim())&&e.offsetParent);
let corSec=cor;while(corSec.parentElement&&!corSec.parentElement.querySelector('.big'))corSec=corSec.parentElement;
const alvo=med.closest('section')||med.parentElement;
const g=['+1,00','+1,50','+2,00','+2,50','+3,00','+3,50'];
const s=document.createElement('section');s.className='dsec dgr';
s.innerHTML='<div class="dl"><span>Grau</span> · <b id="gn">+1,50</b></div><div class="grr" role="group" aria-label="Grau">'+g.map((x,i)=>'<button type="button" class="gb'+(i===1?' on':'')+'">'+x+'</button>').join('')+'</div>';
if(perto){cor.closest('.pgl').appendChild(s);s.style.marginTop='16px'}else alvo.before(s);s.scrollIntoView({block:'center'});return 'ok'})()
