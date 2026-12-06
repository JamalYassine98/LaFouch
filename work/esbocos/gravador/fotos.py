# ESBOCO 06/12 — o GRAVADOR: o que o dono vê (a Central Stella com os casos do Argus e a tela do caso), Hoje × Proposta, sobre a v655 real.
import sys, os, json, time
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
OUT = '/tmp/grav_fotos'; os.makedirs(OUT, exist_ok=True)
BASE = open(os.path.dirname(os.path.abspath(__file__)) + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_grav_hoje', BASE); P = esboco.prepara('gravador', BASE)
esboco.serve(H, 8885); esboco.serve(P, 8886)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
CASOS = [
  {'id': 'c1', 'titulo': 'Venda não salvou', 'vezes': 14, 'desde': '09:10', 'ultimo': '11:42', 'grave': True,
   'aparelhos': 'No seu celular, LaFouch oficial v655.', 'onde': 'Nova venda, botão Salvar', 'caminho': 'Início › Vender › escolheu 2 peças › Salvar (3 toques antes do erro).',
   'causa': 'a venda sem cliente escolhido', 'porque': 'Em todas as 14 vezes o campo cliente estava vazio; com cliente, salvou normal. O registro completo está com a sessão que for chamada.', 'quem': 'APP'},
  {'id': 'c2', 'titulo': 'Peças travou ao rolar', 'vezes': 3, 'desde': 'ontem 18:20', 'ultimo': '10:05', 'grave': False,
   'aparelhos': 'No seu celular, LaFouch oficial v655.', 'onde': 'Peças, lista do inventário', 'caminho': 'Peças › rolando a lista (127 peças).',
   'causa': 'as fotos carregando', 'porque': 'As três travadas foram na mesma hora em que as fotos da lista carregavam.', 'quem': 'APP'},
]
def abre(pw, porta, casos, vista, caso=None):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.evaluate("c=>{__LF.S.argCasos=c}", casos)
    pg.evaluate("()=>window.__LF.setView('mesa')"); pg.wait_for_timeout(500)
    pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(700)
    if caso:
        pg.click('[data-act=argCaso][data-id=%s]' % caso); pg.wait_for_timeout(700)
        if vista == 'caso_aberto': pg.click('#v-caso details:nth-of-type(3) summary'); pg.wait_for_timeout(400)
    else:
        y = pg.evaluate("()=>{const l=[...document.querySelectorAll('#v-central .lbl')].filter(x=>/Argus/i.test(x.textContent)).pop();return l?l.getBoundingClientRect().top:0}")
        for _ in range(12): pg.mouse.move(200, 500); pg.mouse.wheel(0, max(0, y - 160) / 12); pg.wait_for_timeout(60)
        pg.wait_for_timeout(500)
    return b, pg, E
CEN = {'hoje_central': (8885, [], None), 'central': (8886, CASOS, None), 'caso': (8886, CASOS, 'c1'), 'caso_aberto': (8886, CASOS, 'c1')}
out = {}
with sync_playwright() as pw:
    for nome, (porta, casos, caso) in CEN.items():
        b, pg, E = abre(pw, porta, casos, nome, caso)
        out[nome] = {'erros': E, 'titulo': pg.evaluate("()=>document.querySelector('.view:not([hidden]) h1')&&document.querySelector('.view:not([hidden]) h1').textContent"),
                     'volta': pg.evaluate("()=>{const v=document.querySelector('.nvVs,.vs,[class*=Volta]');return v&&v.textContent}")}
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
