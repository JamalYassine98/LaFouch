# ESBOCO 08/12 — A REUNIÃO NOVA, o MONTÁVEL rodando de verdade (Fila 144). HOJE (o app real, base.txt = v668) × PROPOSTA (base +
# mudanca.patch: os aprovados de antes — a reunião única, o chat único, o escritório do Argus — + os cômodos), no celular do dono
# (aparelhos.DONO, só escuro, letra 1×). As mesmas cenas do esboco_celular.jpg; nada desenhado por cima: tudo é o app.
# Simulador = só filtro; a prova de verdade é no celular do dono, na mesa (regra 18b).
#   python3 work/esbocos/reuniao-nova/fotos_montavel.py  → esboco_montavel.jpg + comparador.json (o comparador Hoje × Proposta)
import sys, os, json, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
R = casa.raiz(); D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim, retrato, compara
from playwright.sync_api import sync_playwright
import base64
OUT = '/tmp/reunova_m'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
esboco.serve(esboco._monta('/tmp/rnm_hoje', BASE), 8885); esboco.serve(esboco.prepara('reuniao-nova', BASE), 8886)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.route('**/open.er-api.com/**', lambda r: r.fulfill(status=404, body=''))   # a cotação do dia de fora: as fotos não dependem da internet
    c.route('**/lamoneda.com.py/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    return b, pg, E
def tela(pg, v): pg.evaluate("t=>window.__LF.setView(t)", v); pg.wait_for_timeout(900)
def foto(pg, n): pg.screenshot(path=OUT + '/' + n + '.png')
import js as J
def pecas(fr): fr.evaluate(J.js('base')); return fr.evaluate(retrato.COLETA)   # as peças pelo mesmo olho do Argus (motor/js)
RATO = "([n,s])=>{const e=[...document.querySelectorAll('button,[data-act]')].find(x=>x.offsetParent&&(x.innerText||'').includes(n));e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return window.__tvRato(q.left+q.width/2,q.top+q.height/2,s)}"
ORDEM = "o=>window.__tvCumpre(o)"
CHEGARAM = "n=>document.querySelectorAll('#comodos iframe').length===n&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)"
def comodo(pg, ses): return next(f for f in pg.frames if 'comodo=' + ses in f.url)
P = {}; ERR = {}
with sync_playwright() as pw:
    # ---------- HOJE (v668): a ordem da ESBOCO puxa a tela do dono ----------
    b, pg, E = abre(pw, 8885)
    tela(pg, 'estoque'); foto(pg, 'h1'); P['h1'] = pecas(pg)
    pg.evaluate("()=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000})")
    pg.evaluate("()=>window.__tvFaz.view({id:'ajustes'})"); pg.wait_for_timeout(900); pg.evaluate(RATO, ['Sincronização', 'ESBOCO']); pg.wait_for_timeout(1000)
    foto(pg, 'h2'); P['h2'] = pecas(pg); ERR['hoje'] = E; b.close()
    # ---------- PROPOSTA (o montável): cada um no seu cômodo ----------
    b, pg, E = abre(pw, 8886)
    tela(pg, 'estoque')
    pg.evaluate("s=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000,sessoes:s})", ['ARGUS', 'ESBOCO'])
    pg.wait_for_function(CHEGARAM, arg=2, timeout=30000)
    pg.evaluate(ORDEM, {'n': 1, 'faz': 'view', 'id': 'vendas', 'sessao': 'ARGUS'})
    pg.evaluate(ORDEM, {'n': 2, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    pg.evaluate(ORDEM, {'n': 3, 'faz': 'coleta', 'modo': 'retrato', 'sessao': 'ESBOCO'})
    nomes = comodo(pg, 'ESBOCO').evaluate("()=>window.__argus.tocaveis().map(e=>window.__argus.nome(e))"); 
    nome = next((n for n in nomes if 'incroniza' in n), None)
    r = pg.evaluate(ORDEM, {'n': 4, 'faz': 'toca', 'nome': nome, 'sessao': 'ESBOCO'}); print('toca no cômodo:', r)
    pg.wait_for_timeout(900); foto(pg, 'p1'); P['p1'] = pecas(pg)
    # B (dono 09/12): a ESBOCO tira a foto do SEU cômodo (ele mesmo se desenha); o senhor fica em Inventário, nada mexe na tela dele
    jpg = pg.evaluate("s=>[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo='+s)).contentWindow.__lfComodo.retrata().then(r=>r.jpg)", 'ESBOCO')
    open(OUT + '/p5.png', 'wb').write(base64.b64decode(jpg)); print('o senhor continua em', pg.evaluate("()=>window.__LF.S.view"))
    # a sala de reunião da Stella: a câmera de cada um = o cômodo dele, ao vivo
    tela(pg, 'mesa'); pg.evaluate("()=>document.querySelector('.reuGrade').scrollIntoView({block:'center'})"); pg.wait_for_timeout(1200); foto(pg, 'p2')
    # o escritório do Argus: as câmeras dos olhos (a fila) = os cômodos
    tela(pg, 'argus'); pg.wait_for_timeout(1500); foto(pg, 'p2b')
    # o chamado: só quando a ESBOCO chama (o senhor está em Peças › Inventário)
    tela(pg, 'estoque')
    pg.evaluate(ORDEM, {'n': 5, 'faz': 'chama', 'tela': 'Ajustes', 'nome': 'Sincronização', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(900)
    foto(pg, 'p3'); P['p3'] = pecas(pg)
    pg.locator('.lfTopo button').click(); pg.wait_for_timeout(1200)
    foto(pg, 'p4'); P['p4_dono'] = pecas(pg); P['p4_comodo'] = pecas(comodo(pg, 'ESBOCO'))
    ERR['proposta'] = E; b.close()
print('erros', ERR)
# ---------- o COMPARADOR Hoje × Proposta, nas telas que existem dos dois lados ----------
def lista(a, b_):
    return [{'peça': x[0], 'o que': x[1], 'hoje': x[2], 'proposta': x[3]} for x in compara.compara(a, b_)]
CMP = {'1. o senhor em Peças › Inventário (Hoje 1 × Proposta 1: depois da ordem da ESBOCO)': lista(P['h1'], P['p1']),
       '2. o chamado (Hoje 1 × Proposta 3: a mesma tela, com o aviso do topo)': lista(P['h1'], P['p3']),
       '3. Ajustes (Hoje 2, o senhor puxado × Proposta 4, a visita: o que o cômodo mostra)': lista(P['h2'], P['p4_comodo']),
       '4. a visita: o que é do dono por cima do cômodo (Proposta 4, a tela de cima)': [{'peça': p['texto'][:60], 'tipo': p['tipo']} for p in P['p4_dono'] if p['texto'].strip()]}
json.dump(CMP, open(D + '/comparador.json', 'w'), ensure_ascii=False, indent=1, default=str)
for k, v in CMP.items(): print(k, '→', len(v), 'diferenças' if not k.startswith('4') else 'peças')
# ---------- a folha (regra 11): Hoje em cima, Proposta embaixo, as mesmas cenas do esboço da ideia (montada pelo navegador) ----------
H = [('h1', '1. o senhor está em Peças'), ('h2', '2. a ESBOCO toca: o senhor é PUXADO')]
Pp = [('p1', '1. a ESBOCO trabalhou: o senhor fica'), ('p2', '2. a reunião: cada um no seu cômodo'), ('p2b', '2b. o escritório: as câmeras ao vivo'),
      ('p3', '3. só quando chamamos'), ('p4', '4. Ir › = entra; ‹ Inventário volta'), ('p5', '5. a foto que o cômodo tira de si')]
def img(n): return 'data:image/png;base64,' + base64.b64encode(open(OUT + '/' + n + '.png', 'rb').read()).decode()
def linha(rot, cor, cenas): return '<h2 style="color:%s">%s</h2><div class="l">' % (cor, rot) + ''.join('<figure><figcaption>%s</figcaption><img src="%s"></figure>' % (t, img(n)) for n, t in cenas) + '</div>'
html = ('<html><body style="margin:0;padding:24px 30px;background:#0e0b0d;color:#f0f0f0;font:700 18px DejaVu Sans,sans-serif;width:%dpx">' % (6 * 460) +
        '<style>h1{font-size:30px;margin:0 0 16px}h2{font-size:28px;margin:24px 0 8px}.l{display:flex;gap:30px}figure{margin:0;width:430px}figcaption{margin:0 0 8px}img{width:430px;display:block}</style>' +
        '<h1>REUNIÃO NOVA — o montável rodando (base v668 + os aprovados + os cômodos)</h1>' + linha('HOJE (v668)', '#aaa', H) + linha('PROPOSTA (montável)', '#f096b4', Pp) + '</body></html>')
open(OUT + '/folha.html', 'w').write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS); pg = b.new_page(viewport={'width': 6 * 460 + 60, 'height': 800})
    pg.goto('file://' + OUT + '/folha.html'); pg.wait_for_timeout(500)
    pg.screenshot(path=D + '/esboco_montavel.jpg', full_page=True, type='jpeg', quality=85); b.close()
print('esboco_montavel.jpg')
