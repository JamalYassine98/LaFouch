# ESBOCO 10/12 — O ARGUS FALA NO LABORATÓRIO (banco de falas): as fotos HOJE (a base v681) × PROPOSTA (a base + mudanca.patch).
#   python3 fotos.py   → /tmp/argusfala/*.png
import sys, os
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/argusfala'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
esboco.serve(esboco._monta('/tmp/argusfala_hoje', BASE, None), 8893)
esboco.serve(esboco._monta('/tmp/argusfala_prop', BASE, D + '/mudanca.patch'), 8894)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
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
POE = """([n, som]) => { const S = window.__LF.S, h = new Date(); const em = m => { const d = new Date(h); d.setHours(14, m, 0, 0); return d.toISOString(); };
  const T = [{de:'dono', texto:'Argus, bom dia', em:em(40)}, {de:'argus', texto:'Bom dia, senhor.', em:em(40), fala:'f1'},
             {de:'dono', texto:'Argus, onde você está?', em:em(41)}, {de:'argus', texto:'Estou no computador do senhor, de pé desde as nove e quarenta.', em:em(41), fala:'f2'}];
  S.chat = T.slice(0, n); if (som === false) S.somRobos = false; window.__LF.render(); }"""
CENAS = (('hoje', 8893, 4, None, None), ('prop_preparando', 8894, 4, 'preparando', None), ('prop_falando', 8894, 4, 'falando', None),
         ('prop_pronta', 8894, 4, 'pronta', None), ('prop_sem', 8894, 4, 'sem', None), ('prop_mudo', 8894, 4, 'pronta', False),
         ('hoje_presa', 8893, 4, None, 'presa'), ('prop_presa', 8894, 4, 'falando', 'presa'))
with sync_playwright() as pw:
    for nome, porta, n, st, modo in CENAS:
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(700)
        pg.evaluate(POE, [n, False if modo is False else None]); pg.wait_for_timeout(400)
        if st: pg.evaluate("s=>window.__falaEsboco('f2', s)", st)
        if modo != 'presa': pg.evaluate("()=>document.querySelector('#chatUnico .cvHist').click()")
        pg.wait_for_timeout(700); pg.screenshot(path=OUT + '/%s.png' % nome)
        m = pg.evaluate("""()=>{const q=s=>{const e=document.querySelector('#chatUnico '+s); if(!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)];};
          const L=[...document.querySelectorAll('#chatUnico .tvLista .cvL')].pop(); const p=L&&L.querySelector('.tvB'), r=L&&L.querySelector('.cvRosto'), v=L&&L.querySelector('.cvVoz');
          const g=e=>{if(!e)return null;const x=e.getBoundingClientRect();return [Math.round(x.left),Math.round(x.top),Math.round(x.width),Math.round(x.height)]};
          return {som:q('.cvSom'), fecha:q('.tvFecha'), rosto:g(r), balao:g(p), voz:g(v), w:innerWidth, quem:p&&p.querySelector('.tvQuem').textContent}}""")
        print(nome, m, E[:2]); b.close()
