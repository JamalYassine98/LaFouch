# ESBOCO 05/12 — Stella passo 3: fotos Hoje × Proposta do Ajustes como LaFouch Teste (o endereço lafouch-teste → a cópia local)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import sys, os
sys.path.insert(0, casa.robo('argus', 'motor')); sys.path.insert(0, casa.kit())
os.environ['ARGUS_COMMIT'] = '97d0906daf1f92f8c479fc00e7ab6d0f16ad646e'
import esboco, abrir, aparelhos, loja, sim
from playwright.sync_api import sync_playwright
H = esboco.hoje(); P = esboco.prepara('stella-passo3'); esboco.serve(H, 8871); esboco.serve(P, 8872)
def abre_teste(pw, b, porta):   # o app como "LaFouch Teste": o endereço lafouch-teste (canal.js) apontado para a cópia local
    f, c, pg = abrir.pagina(pw, aparelhos.DONO, b, escuro=True)
    pg.route('http://lafouch-teste:%d/**' % porta, lambda r: r.continue_(url=r.request.url.replace('lafouch-teste', 'localhost')))   # só este endereço → a cópia local
    d = loja.cenario('normal'); pg.goto('http://lafouch-teste:%d/version.json' % porta); g = pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.goto('http://lafouch-teste:%d/index.html#test' % porta); pg.wait_for_function('window.__LF', timeout=30000)
    abrir.anda(pg, 1200); abrir.mundo_parado(pg, guardado=g); return f, pg
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=list(sim.ARGS) + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'],
                           env=dict(os.environ, FONTCONFIG_FILE=sim.letras_conf('pc')))
    for nome, porta in (('hoje', 8871), ('proposta', 8872)):
        f, pg = abre_teste(pw, b, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(1500)
        y = pg.evaluate("()=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&/Testar com o Claude|Ligar laboratório/.test(x.textContent));if(!e)return -1;e.scrollIntoView({block:'center'});return Math.round(e.getBoundingClientRect().y)}")
        pg.wait_for_timeout(500); pg.screenshot(path='/tmp/p3f/%s_ajustes.png' % nome)
        pg.evaluate("()=>{const e=[...document.querySelectorAll('[data-act=tvTeste]')].find(x=>x.getBoundingClientRect().height>0);if(e)e.click()}"); pg.wait_for_timeout(1800)
        tit = pg.evaluate("()=>{const t=document.querySelector('.tvJn h2,.tvJn .jnT,.tvJn [class*=tit]');return t?t.textContent.trim():''}")
        pg.screenshot(path='/tmp/p3f/%s_janela.png' % nome); out[nome] = {'linha_y': y, 'titulo_janela': tit, 'erros': E}; f.close()
    b.close()
print(out)
