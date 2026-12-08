# ESBOCO 08/12 — UM CHAT SÓ, EM TODO LUGAR (dono 08/12): HOJE — as fotos do app de hoje (a base do Teste).
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/chattodo'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_chattodo_hoje', BASE, None); esboco.serve(H, 8891)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8891/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg
MSG = [{'de': 'dono', 'texto': 'Esboço, olha os Ajustes'}, {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'Estou em Ajustes, senhor.'}]
with sync_playwright() as pw:
    for nome, view in (('estoque', 'estoque'), ('reuniao', 'reuniao'), ('mesa', 'mesa'), ('vendas', 'vendas')):
        b, pg = abre(pw); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=L + '/work/esbocos/reuniao/img/' + r.request.url.rsplit('/', 1)[1]))
        pg.evaluate("t=>window.__LF.setView(t)", view); pg.wait_for_timeout(900)
        if view == 'reuniao':
            pg.evaluate("o=>window.__reuEsboco(o)", {'ate': '', 'chama': ['ARGUS', 'ESBOCO'], 'quem': {}})
            pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})"); pg.wait_for_timeout(500)
            for m in MSG: pg.evaluate("m=>window.__tvMsg(m)", m)
            pg.wait_for_timeout(600)
        pg.screenshot(path=OUT + '/hoje_%s.png' % nome); print(nome, E[:2]); b.close()
