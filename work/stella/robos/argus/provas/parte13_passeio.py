# ARGUS · prova do PASSEIO por uma tela (porta.toque e porta.passeio, 01/01/2027): uma tela com botões sãos e botões estragados de propósito.
#  1 a dobra sã, que desliza 0,32 s, NÃO é acusada (era o erro: media-se no meio da animação) · 2 cada estrago é acusado, e só ele ·
#  3 o botão que demora 0,7 s a responder não é “nada” · 4 o botão que deixou a tela noutro estado não atrapalha o seguinte, e o app quase
#  não se abre de novo · 5 duas vezes a mesma tela dão os mesmos achados · 6 a visão é avisada de cada gesto, e o que ela vê vira
#  defeito, com o nome do gesto (uma visão de mentira: quem prova a de verdade é a parte12_visao.py)
import os, sys, json, time, types, collections
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(A, 'motor'), os.path.join(A, 'setor_app')]
import retrato, toques, sim
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append(bool(cond)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
TELA = r"""()=>{const V=document.querySelector('.view:not([hidden])')||document.body,col=V.querySelector('.cnt')||V,d=document.createElement('div');d.id='agP';
 const s=document.createElement('style');s.textContent='#agP section{margin:0}#agP button{min-height:48px;display:block}.agC{display:grid;grid-template-rows:0fr;transition:grid-template-rows .32s}.agC.a{grid-template-rows:1fr}.agC>div{overflow:hidden;min-height:0}.agC p{height:300px}';document.head.appendChild(s);
 const J=esc=>{const f=document.createElement('div'),j=document.createElement('div');f.style.cssText='position:fixed;inset:0;z-index:69';j.style.cssText='position:fixed;left:0;right:0;bottom:0;height:45vh;background:#222;z-index:70;transition:transform .2s';j.innerHTML='<h2>Argus janela</h2><p>texto</p>';
  const sai=()=>{j.style.transform='translateY(100%)';setTimeout(()=>{f.remove();j.remove();removeEventListener('keydown',k)},380)},k=e=>{if(e.key==='Escape'&&esc)sai()};addEventListener('keydown',k);f.onclick=sai;
  let y=null;j.addEventListener('pointerdown',e=>{y=e.clientY});j.addEventListener('pointermove',e=>{if(y!==null&&e.clientY-y>80){y=null;sai()}});j.style.touchAction='none';document.body.append(f,j)};
 const B=(n,f,mais='')=>{const c=document.createElement('section');c.innerHTML='<button type="button"'+(mais?' aria-expanded="false"':'')+'>'+n+'</button>'+mais;const b=c.firstChild;b.onclick=()=>f(b,c.lastChild);d.appendChild(c)},D='<div class="agC"><div><p>dentro</p></div></div>';
 const abre=(b,c,v)=>{c.classList.toggle('a',v);b.setAttribute('aria-expanded',String(v))};
 B('Argus dobra sã',(b,c)=>abre(b,c,!c.classList.contains('a')),D);
 B('Argus dobra que não fecha',(b,c)=>{c.classList.add('a');b.setAttribute('aria-expanded',b.getAttribute('aria-expanded')==='true'?'false':'true')},D);
 B('Argus dobra que trava pela metade',(b,c)=>{const t=performance.now(),p=b._t&&t-b._t<500;b._t=t;if(p){c.style.cssText='display:block;height:140px;overflow:hidden';return}c.style.cssText='';abre(b,c,!c.classList.contains('a'))},D);
 B('Argus janela sã',()=>J(true));B('Argus janela surda ao Esc',()=>J(false));
 B('Argus responde tarde',(b)=>setTimeout(()=>{const p=document.createElement('p');p.textContent='Argus resposta que demorou';b.after(p);setTimeout(()=>p.remove(),900)},700));
 B('Argus muda a tela',(b)=>{b.textContent='Argus já mudou'});B('Argus não faz nada',()=>{});
 col.prepend(d);return 1}"""
T = {'nome': 'Regras', 'passos': retrato.precos('regras') + [TELA], 'cenario': 'normal'}
import visao; MARCAS = []
class Visao:   # a de mentira: anota os gestos, e jura que o botão sem ação piscou
    def __init__(s, w, h, dpr=1, livro=None): s.V = []
    def assiste(s, pg): pass
    def marca(s, o_que, quando=None, onde=None):
        MARCAS.append(o_que)
        if 'não faz nada' in o_que: s.V.append(visao.Visto('piscou', (16, 200, 300, 48), time.time(), .03, b'', b'', b'', o_que, .1))
    def assenta(s, ate=4.0): return 0.0
    def viu(s, desde=None): return s.V
    def fecha(s): pass
sys.modules['visao'] = types.SimpleNamespace(Visao=Visao)
ESPERA = {'Argus dobra que não fecha': 'não fecha no 2º toque', 'Argus dobra que trava pela metade': 'pela metade', 'Argus janela surda ao Esc': 'não fecha com Esc', 'Argus não faz nada': 'não faz nada'}
with sync_playwright() as pw:
    nav = sim.navegador(pw); vezes = []
    for vez in range(2):
        t = toques.Tela(pw, nav, T)
        try: lig, P = toques.passeia(t, vale=lambda l: l['nome'].startswith('Argus')); faz = {l['nome']: l['faz'] for l in lig}; vezes.append(sorted(p for p in P if 'Argus' in p[0] and 'piscou' not in p[1]))
        finally: t.fecha()
    print(json.dumps(faz, ensure_ascii=False)); print('\n'.join('  · %s %s' % p for p in P))
    acusa = lambda n: [x for a, x in P if '"%s"' % n in a]
    ok('a dobra sã, que desliza 0,32 s, não é acusada', faz['Argus dobra sã'] == 'abre ali' and not acusa('Argus dobra sã'), '; '.join(acusa('Argus dobra sã')))
    for n, x in ESPERA.items(): ok('acusado: %s → %s' % (n, x), any(x in y for y in acusa(n)), '; '.join(acusa(n)))
    ok('a janela sã não é acusada', faz['Argus janela sã'].startswith('abre a janela de baixo') and not acusa('Argus janela sã'), '; '.join(acusa('Argus janela sã')))
    ok('a surda ao Esc fecha dos outros dois jeitos', len(acusa('Argus janela surda ao Esc')) == 1)
    ok('o botão que demora 0,7 s a responder não é “nada”', faz['Argus responde tarde'] == 'abre ali', faz['Argus responde tarde'])
    ok('o botão que mudou a tela não atrapalhou o seguinte, e o app abriu no máximo 3 vezes', t.abriu <= 3 and faz['Argus não faz nada'] == 'nada', '%d aberturas: %s' % (t.abriu, t.porque))
    ok('duas vezes a mesma tela, os mesmos achados', vezes[0] == vezes[1], '%d e %d' % tuple(map(len, vezes)))
    ok('a visão soube de cada gesto: o toque, o Esc, o de fora, o arrastar e o rolar', all(any(x in m for m in MARCAS) for x in ('tocar em “Argus dobra sã”', 'apertar Esc', 'tocar fora', 'arrastar para baixo', 'rolar')))
    ok('o que a visão vê vira defeito, uma vez só, com o nome do gesto', [a for a, x in P if x.startswith('piscou')] == ['ao tocar em “Argus não faz nada”'])
    nav.close()
print('RESULTADO: %d/%d' % (sum(R), len(R))); sys.exit(0 if all(R) else 1)
