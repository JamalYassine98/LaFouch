# ESBOCO 06/12 20:2x — PROVA DE CONCEITO do MAPA "tela → arquivos de código" (conferência inteligente, parte 1).
# Abre o app (cópia montada do ramo da APP) no simulador, liga a cobertura de JS e de CSS do Chrome (CDP) e, para cada tela, anota
# quais arquivos de src/ RODARAM e quais linhas do style.css foram USADAS só por ela. O app.js é a soma dos arquivos de src/ na ordem
# do build: cada arquivo é achado no app.js pelo próprio texto (sem depender da ordem do build).
import sys, os, json, glob
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW = sys.argv[1] if len(sys.argv) > 1 else '/tmp/argus_reu_enc/www'; SRC = os.path.join(os.path.dirname(WWW), 'src')
TELAS = sys.argv[2].split(',') if len(sys.argv) > 2 else ['inicio', 'estoque', 'ajustes', 'fx', 'clientes']
esboco.serve(WWW, 8895)
app = open(WWW + '/app.js', encoding='utf-8').read()
U2P = []   # o Chrome conta em UTF-16 (um emoji vale 2): a posição dele → a posição do texto aqui
for i, ch in enumerate(app): U2P.extend([i] * (2 if ord(ch) > 0xFFFF else 1))
U2P.append(len(app))
faixas = []
for f in sorted(glob.glob(SRC + '/**/*.js', recursive=True)):
    t = open(f, encoding='utf-8').read().strip()
    i = app.find(t[:400]) if t else -1
    if i >= 0: faixas.append((i, i + len(t), os.path.relpath(f, os.path.dirname(SRC))))
faixas.sort()
def arquivo(pos):
    for a, b, n in faixas:
        if a <= pos < b: return n
css = open(WWW + '/style.css', encoding='utf-8').read()
def linha(off): return css.count('\n', 0, off) + 1
W, H, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, H, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8895/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    cdp = c.new_cdp_session(pg)
    cdp.send('Profiler.enable'); cdp.send('Profiler.startPreciseCoverage', {'callCount': True, 'detailed': True})
    cdp.send('DOM.enable'); cdp.send('CSS.enable')
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1500)
    def roda():
        # por BLOCO: o Chrome dá faixas aninhadas (a função e, dentro, os blocos que NÃO rodaram com count 0); a mais de dentro decide.
        # Uma função que só entra e sai cedo ("não é a minha tela") conta só as linhas até o return — não a família inteira.
        r = cdp.send('Profiler.takePreciseCoverage'); vivo = set()
        for s in r['result']:
            if not s['url'].endswith('/app.js'): continue
            for fn in s['functions']:
                rs = fn['ranges']
                if not rs or rs[0]['count'] == 0: continue
                a0, b0 = U2P[rs[0]['startOffset']], U2P[rs[0]['endOffset']]; mortos = [(U2P[x['startOffset']], U2P[x['endOffset']]) for x in rs[1:] if x['count'] == 0]
                pos = a0
                while pos < b0:
                    m = next(((a, b) for a, b in mortos if a <= pos < b), None)
                    if m: pos = m[1]; continue
                    nl = app.find('\n', pos, b0); nl = b0 if nl < 0 else nl
                    vivo.add(app.rfind('\n', 0, pos) + 1); pos = nl + 1
        fs = {}
        for p in vivo:
            n = arquivo(p)
            if n: fs.setdefault(n, set()).add(p)
        return fs
    roda()   # zera: o que rodou na abertura do app vale para todas
    for t in TELAS:
        cdp.send('CSS.startRuleUsageTracking')
        pg.evaluate("t=>window.__LF.setView(t)", t); pg.wait_for_timeout(1200)
        js = roda(); u = cdp.send('CSS.stopRuleUsageTracking')['ruleUsage']
        ls = sorted({linha(x['startOffset']) for x in u if x['used']})
        out[t] = {'js': {k: sorted(v) for k, v in js.items()}, 'css': ls}
        print('%-9s %4d linhas de código em %3d arquivos · %4d regras de CSS' % (t, sum(len(v) for v in js.values()), len(js), len(ls)))
    b.close()
json.dump(out, open('/tmp/mapa_poc.json', 'w'), ensure_ascii=False)
T = list(out)
lin = {t: {(k, p) for k, v in out[t]['js'].items() for p in v} for t in T}
for i, a in enumerate(T):
    for b2 in T[i + 1:]:
        x, y = lin[a], lin[b2]; print('%s × %s: %d%% das linhas em comum' % (a, b2, 100 * len(x & y) // max(1, len(x | y))))
print('arquivos de src achados no app.js: %d' % len(faixas))
