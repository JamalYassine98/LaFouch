# ESBOCO 08/12 — A MESA NOVA, parte (a): o ponteiro preso ao LUGAR. Hoje (base 0047d68df = v668) × Proposta (a mesma base + mudanca.patch).
#   python3 work/esbocos/mesa-nova/fotos_a.py   → /tmp/mesanova/{hoje,prop}_{1ajustes,2vendas,3volta}.png
import sys, os
L = '/home/claude/lafouch'; D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
OUT = '/tmp/mesanova'; os.makedirs(OUT, exist_ok=True)
BASE = '0047d68df'
esboco.serve(esboco._monta('/tmp/mn_hoje', BASE), 8893); esboco.serve(esboco._monta('/tmp/mn_prop', BASE, D + '/mudanca.patch'), 8894)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
ALVO = 'Sincronização'   # o botão de Ajustes em que a ESBOCO está
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg
VAI = {'hoje': "n=>{const e=[...document.querySelectorAll('button,[data-act]')].find(x=>x.offsetParent&&(x.innerText||'').includes(n));e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return window.__tvRato(q.left+q.width/2,q.top+q.height/2,'ESBOCO')}",
       'prop': "n=>{const e=[...document.querySelectorAll('button,[data-act]')].find(x=>x.offsetParent&&(x.innerText||'').includes(n));e.scrollIntoView({block:'center'});return window.__tvRato(e,'ESBOCO')}"}
with sync_playwright() as pw:
    for lado, porta in (('hoje', 8893), ('prop', 8894)):
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(800)
        pg.evaluate(VAI[lado], ALVO); pg.wait_for_timeout(1200)
        pg.screenshot(path=OUT + '/%s_1ajustes.png' % lado)
        pg.evaluate("t=>window.__LF.setView(t)", 'vendas'); pg.wait_for_timeout(1000)   # o DONO foi para Vendas; a ESBOCO continua em Ajustes
        pg.screenshot(path=OUT + '/%s_2vendas.png' % lado)
        pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(1000)  # o dono voltou a Ajustes (a rolagem do topo)
        pg.screenshot(path=OUT + '/%s_3volta.png' % lado)
        print(lado, E[:3]); b.close()
