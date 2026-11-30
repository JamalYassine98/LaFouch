# ARGUS · prova da Parte 10b (dono 30/11 08:30): a letra grande do simulador cresce UMA vez só (motor/js/letra.js)
#  1 peça com letra escrita nela (15 px) na letra 1,3× = 19,5 px (não 25,35) · 2 redesenhar a peça não cresce de novo
#  3 o app escreve 15 px de novo na mesma peça = 19,5 px outra vez
import os, sys, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
with sync_playwright() as pw:
    b, pg = retrato._abre_tela(pw, {'nome': 'Início', 'passos': [], 'cenario': 'normal'}, 'escuro', None, letra=1.3)
    r = pg.evaluate("""async()=>{const z=()=>new Promise(r=>setTimeout(r,300)),d=document.createElement('div');d.innerHTML='<b style="font-size:15px">t</b>';document.body.appendChild(d);
      await z();const a=d.firstChild.style.fontSize;d.innerHTML=d.innerHTML;await z();const c=d.firstChild.style.fontSize;
      d.firstChild.style.fontSize='15px';await z();return [a,c,d.firstChild.style.fontSize]}""")
    b.close()
ok('15 px na letra 1,3× = 19,5 px', r[0] == '19.5px', r[0]); ok('redesenhar não cresce de novo', r[1] == '19.5px', r[1]); ok('o app escreve 15 px de novo = 19,5 px', r[2] == '19.5px', r[2])
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
