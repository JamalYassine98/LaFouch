# PROVA · STELLA INTELIGENTE B2 — O CICLO (pacote do dono 06/12 21:13): "vai até X" = o caminho dos retratos aprovados, passo a passo,
# conferindo cada um; nunca diz que chegou sem ter chegado. No aparelho de verdade (o app montado, as mãos do Argus).
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
for p in ('robos/argus/maos', 'robos/argus/motor', 'cerebro', 'central', '../kit'): sys.path.insert(0, os.path.join(R, p))
import esboco, loja, aparelhos, sim, maos, aparelho, caminhos, vigia
from playwright.sync_api import sync_playwright
ok_ = tot = 0
def ok(n, c):
    global ok_, tot
    tot += 1; ok_ += bool(c); print(('ok   ' if c else 'FALHA'), n, flush=True)
ok('o caminho de Despesas vem do retrato aprovado (Dinheiro → Despesas)', [t for t, _ in caminhos.plano('abre despesas')['passos']] == ['aba', 'toca'])
ok('"a aba de câmbio" acha o Câmbio', caminhos.plano('a aba de câmbio')['tela'] == 'Câmbio')
ok('"Ajustes do catálogo" ganha de "Ajustes" (o nome mais comprido)', caminhos.plano('abre ajustes do catálogo')['tela'] == 'Ajustes do catálogo')
ok('tela que não existe: sem caminho', caminhos.plano('a tela do foguete') is None)
H = [{'de': 'claude', 'sessao': 'ARGUS', 'texto': 'Entrei.'}]
ok('portão: "Argus, abre Despesas" + vai Despesas = passa', vigia.toque_pedido('Argus, abre Despesas', {'faz': 'vai', 'tela': 'Despesas'}, [], H) == {'faz': 'vai', 'tela': 'Despesas'})
ok('portão: sem ordem ("o que é Despesas?") = não vai', vigia.toque_pedido('o que é Despesas?', {'faz': 'vai', 'tela': 'Despesas'}, [], H) is None)
ok('portão: tela inventada = não vai', vigia.toque_pedido('Argus, vai no foguete', {'faz': 'vai', 'tela': 'Foguete'}, [], H) is None)
www = esboco.hoje(); esboco.serve(www, aparelho.PORTA)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % aparelho.PORTA
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=60000); pg.wait_for_timeout(1500)
    A = aparelho.Tela(); A.pg = pg; A.maos = maos.Maos(pg)   # o lugar (a base do aparelho e da tela do dono)
    r = aparelho.vai(A, 'Despesas'); ok('vai Despesas: %s' % r, r.startswith('cheguei em Despesas') and pg.evaluate('()=>__LF.S.view') != 'inicio')
    r = aparelho.vai(A, 'Câmbio'); ok('vai Câmbio (de outra tela): %s' % r, r.startswith('cheguei em Câmbio'))
    r = aparelho.vai(A, 'Ajustes'); ok('vai Ajustes (um passo só, a aba): %s' % r, r.startswith('cheguei em Ajustes'))
    r = aparelho.vai(A, 'foguete'); ok('tela desconhecida: diz que não conhece, não toca nada: %s' % r[:60], r.startswith('não conheço'))
    b.close()
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
