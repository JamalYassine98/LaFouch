# Mesa parte 3 — quanto custa cada passo das MÃOS do Argus no aparelho DELE (o LaFouch Teste v654 aberto num navegador, loja CHEIA).
import sys, time, json, statistics
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
esboco.serve('/tmp/argus_reu_hoje/www', 8891)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
QUIETO = "()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))"
T = {}
def mede(k, f):
    t = time.perf_counter(); v = f(); T.setdefault(k, []).append((time.perf_counter() - t) * 1000); return v
with sync_playwright() as pw:
    t0 = time.perf_counter()
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url or 'lafouch-teste' in r.request.url else r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8891/'
    d = loja.cenario('cheio'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    T['navegador'] = [(time.perf_counter() - t0) * 1000]
    mede('abrir o app (loja cheia)', lambda: (pg.goto(base + 'index.html#test'), pg.wait_for_function('window.__LF', timeout=60000), pg.evaluate(QUIETO)))
    TELAS = ['estoque', 'clientes', 'fx', 'caixa', 'hist', 'ajustes', 'notif', 'vendas', 'mesa', 'argus']
    for rodada in range(3):
        for v in TELAS:
            mede('ir a uma tela', lambda: (pg.evaluate("t=>window.__LF.setView(t)", v), pg.evaluate(QUIETO)))
            mede('ler a tela (texto)', lambda: pg.inner_text('#v-' + v))
            mede('foto da tela', lambda: pg.screenshot(type='jpeg', quality=70))
            mede('voltar', lambda: (pg.go_back() if False else pg.evaluate("()=>window.__nvVoltarAndroid&&window.__nvVoltarAndroid()"), pg.evaluate(QUIETO)))
    # tocar por PARTE do nome (o que as mãos da sala não sabem): o 1º botão visível cujo texto contém a palavra
    for palavra in ['Novo', 'Buscar', 'Exportar', 'Sincron', 'Câmbio']:
        pg.evaluate("t=>window.__LF.setView(t)", 'ajustes' if palavra in ('Exportar', 'Sincron', 'Buscar') else 'inicio'); pg.evaluate(QUIETO)
        mede('tocar por parte do nome', lambda: (pg.get_by_role('button').filter(has_text=palavra).first.click(timeout=3000) if pg.get_by_role('button').filter(has_text=palavra).count() else None, pg.evaluate(QUIETO)))
    b.close()
R = {k: {'vezes': len(v), 'mediana_ms': round(statistics.median(v)), 'maior_ms': round(max(v))} for k, v in T.items()}
print(json.dumps(R, ensure_ascii=False, indent=1))
json.dump(R, open('/tmp/maos/medida.json', 'w'), ensure_ascii=False, indent=1)
